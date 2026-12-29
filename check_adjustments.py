"""Read-only regression check for the two US ex-date windows in issue #12."""

from __future__ import annotations

import os

import pandas as pd
from quantdash import QuantDash

from quickstart import explain_error

ZONE = "America/New_York"
# symbol, start inclusive, last session before the event, expected ex-date, end exclusive
WINDOWS = [
    ("SHV.US", "2026-10-27", "2026-10-30", "2026-11-02", "2026-11-06"),
    ("JEPI.US", "2026-11-24", "2026-11-30", "2026-12-01", "2026-12-05"),
]


def days(frame):
    return (
        pd.to_datetime(frame.timestamp, unit="ms", utc=True)
        .dt.tz_convert(ZONE)
        .dt.strftime("%Y-%m-%d")
    )


def closes(frame):
    values = pd.to_numeric(frame.close, errors="coerce").set_axis(days(frame)).sort_index()
    if (
        values.empty
        or values.index.has_duplicates
        or values.index.hasnans
        or not ((values > 0) & (values < float("inf"))).all()
    ):
        raise ValueError("日线缺失、交易日重复或收盘价无效")
    return values


def check_window(raw, adjusted, factors, previous, expected):
    base, other = closes(raw), closes(adjusted)
    if not base.index.equals(other.index) or list(base.loc[previous:expected].index) != [
        previous,
        expected,
    ]:
        raise ValueError("日期未对齐或缺少除息日、前一交易日")
    if expected not in days(factors).values:
        raise ValueError("因子接口缺少预期除息日")
    ratio = other / base
    changes = ratio.index[ratio.pct_change().abs() > 1e-5].tolist()
    if changes != [expected]:
        raise ValueError(f"预期变化日 {expected}，检测到 {changes}")


def main():
    key = os.getenv("QUANTDASH_API_KEY", "").strip()
    if not key:
        print("请设置 QUANTDASH_API_KEY")
        return 1
    failed = False
    with QuantDash(api_key=key, timeout=15, max_retries=0) as qd:
        for symbol, start, previous, expected, end in WINDOWS:
            params = dict(
                period="1d",
                count=20,
                to_dataframe=True,
                start_time=int(pd.Timestamp(start, tz=ZONE).timestamp() * 1000),
                end_time=int(pd.Timestamp(end, tz=ZONE).timestamp() * 1000) - 1,
            )
            try:
                factors = qd.klines.ex_factors(symbol, to_dataframe=True)
                raw = qd.klines.get(symbol, adjust="none", **params)
                for mode in ("forward", "backward"):
                    adjusted = qd.klines.get(symbol, adjust=mode, **params)
                    try:
                        check_window(raw, adjusted, factors, previous, expected)
                    except ValueError as exc:
                        print(symbol, mode, str(exc))
                        failed = True
                    else:
                        print(symbol, mode, expected, "通过")
            except Exception as exc:
                print(symbol, "未完成检查。", explain_error(exc))
                failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
