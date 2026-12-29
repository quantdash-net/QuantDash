import pandas as pd
import pytest

from check_adjustments import check_window


def bars(values):
    dates = pd.to_datetime(["2026-10-29", "2026-10-30", "2026-11-02"]).tz_localize(
        "America/New_York"
    )
    return pd.DataFrame({"timestamp": [int(d.timestamp() * 1000) for d in dates], "close": values})


def check(other, event=True):
    raw = bars([10, 12, 11])
    check_window(raw, other, raw.tail(int(event)), "2026-10-30", "2026-11-02")


def test_adjustment_boundary_across_dst():
    check(bars([9, 10.8, 11]).iloc[::-1])


@pytest.mark.parametrize(
    "other",
    [
        bars([9, 12, 11]),  # one session early
        bars([10, 12, 11]),
        bars([9, 10.8, 11]).drop(1),
        bars([9, 10.8, float("nan")]),
        bars([9, 10.8, 11]).iloc[[0, 0, 1, 2]],
    ],
)
def test_rejects_wrong_boundary_or_bad_data(other):
    with pytest.raises(ValueError):
        check(other)


def test_missing_factor():
    with pytest.raises(ValueError, match="因子"):
        check(bars([9, 10.8, 11]), event=False)
