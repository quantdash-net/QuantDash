"""QuantDash API quick-start example.

Official platform: https://quantdash.net
Documentation: https://docs.quantdash.net
"""

from __future__ import annotations

import argparse
import os

import pandas as pd
from quantdash import QuantDash

KLINE_COLUMNS = ["trade_date", "open", "high", "low", "close", "volume"]
QUOTE_COLUMNS = ["symbol", "last_price", "ext.change_pct", "volume"]


def preview(frame: pd.DataFrame, columns: list[str], *, rows: int = 5) -> pd.DataFrame:
    """Return a validated, compact preview for terminal output."""
    missing = [column for column in columns if column not in frame.columns]
    if missing:
        raise ValueError(f"响应缺少预期字段：{', '.join(missing)}")
    return frame.loc[:, columns].tail(rows)


def explain_error(exc: Exception) -> str:
    return {
        401: "请检查 Key 是否有效，或在控制台重新创建。",
        403: "当前账户缺少接口或市场权限，请核对套餐范围。",
        429: "请求过于频繁，请等待后再试。",
    }.get(getattr(exc, "status_code", None), "请检查网络、响应字段和接口文档。")


def main(*, all_market: bool = False) -> int:
    """Run the single-symbol example, optionally followed by a pool query."""
    api_key = os.getenv("QUANTDASH_API_KEY", "").strip()
    if not api_key:
        print("请设置 QUANTDASH_API_KEY，或先体验模拟行情：")
        print("https://quantdash-marketlab.pages.dev/?template=api&utm_source=github")
        return 1

    try:
        with QuantDash(api_key=api_key) as qd:
            bars = qd.klines.get(
                "600519.SH", period="1d", count=5, adjust="none", to_dataframe=True
            )
            if bars is None or bars.empty:
                print("未返回日线，请核对市场权限和交易日期。")
                return 1
            table = preview(bars, KLINE_COLUMNS)
            print(f"600519.SH · 不复权日线 · {len(table)} 条")
            print(table.to_string(index=False))
            if all_market:
                try:
                    quotes = qd.quotes.get(universes="CN_Stock", to_dataframe=True)
                    if quotes is None or quotes.empty:
                        print("单股日线已成功，全市场快照未返回数据。")
                        return 1
                    sample = preview(quotes.head(5), QUOTE_COLUMNS)
                    print(f"A 股全市场快照 · {len(quotes)} 只标的")
                    print(sample.to_string(index=False))
                except Exception as exc:
                    print("单股日线已成功，全市场快照失败。", explain_error(exc))
                    if getattr(exc, "status_code", None) == 403:
                        print("仅查单股请去掉 --all-market。按池权限见 https://quantdash.net/pricing/")
                    return 1
    except Exception as exc:
        print("日线示例未完成。", explain_error(exc))
        return 1
    print("示例运行成功。")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="查询单只 A 股的最近 5 根日线")
    parser.add_argument("--all-market", action="store_true", help="另查全 A 股快照，需按池权限")
    raise SystemExit(main(all_market=parser.parse_args().all_market))
