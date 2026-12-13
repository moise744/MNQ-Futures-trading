"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the opening 30-minute window's own
CLOSE LOCATION VALUE (CLV) -- where within its OWN range the window's close
sits, not how far net it moved -- predict the rest-of-day's own direction?

CLV = ((close - low) - (high - close)) / (high - low), bounded in [-1, +1].
CLV = +1 means the window closed exactly at its own high (sustained buying
pressure through to the very end of the window); CLV = -1 means it closed
at its own low (buying gave way to selling before the window even ended, an
early exhaustion/rejection signal). This is a range-POSITION measure, a
classic technical construct (the building block of the
Accumulation/Distribution Line), genuinely distinct in kind from every
already-tested opening-window predictor on this project:

- opening_direction_evidence_gathering.py (raw net opening_move, i.e.
  close-minus-open of the window) -- tested alone, found null (r=+0.04,
  p=0.20). CLV is NOT a re-parameterization of this: two days can share an
  identical net opening_move (say, both +20pt) yet have opposite CLV -- one
  that grinds up all window and closes at its own high (CLV~+1) versus one
  that spikes to +40pt then fades back down to close at +20pt, i.e. at its
  own LOW for the window (CLV~-1). CLV captures the buying/selling struggle
  WITHIN the window that a net-displacement measure cannot see at all.
- H_UUUUU (opening_move conditioned on the window's own relative VOLUME) --
  a volume-confirmation filter on the same net-move predictor, not a
  different predictor.
- H_SSSSS/H_TTTTT (opening RANGE magnitude, unsigned, predicting rest-of-day
  RANGE magnitude) -- a volatility-forecasting construction, not directional
  at all.

Mechanism (0.6): a window that closes near its own high, even after some
intra-window chop, reflects genuine, sustained buying pressure that
survived the window's own two-sided price discovery -- more likely to
continue. A window that closes near its own low after having been higher
(low CLV on an up day, or even on a flat/negative day) reflects rejection
and exhaustion already setting in -- a warning sign for continuation
regardless of the window's own net displacement. Named loser: participants
extrapolating a window's own net move without checking whether the buying
pressure that produced it was still intact at the moment the window ended.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
OPENING_END = time(10, 0)
RTH_END = time(16, 0)


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        opening = day_bars[day_bars["ny_time"] < OPENING_END]
        rest = day_bars[day_bars["ny_time"] >= OPENING_END]
        if len(opening) < 15 or len(rest) < 60:
            continue
        o_high = opening["high"].max()
        o_low = opening["low"].min()
        o_close = opening["close"].iloc[-1]
        o_open = opening["open"].iloc[0]
        rng = o_high - o_low
        if rng <= 0:
            continue
        clv = ((o_close - o_low) - (o_high - o_close)) / rng
        opening_move = o_close - o_open
        rest_move = rest["close"].iloc[-1] - rest["open"].iloc[0]
        rows.append({"date": d, "opening_clv": clv, "opening_move": opening_move,
                      "rest_move": rest_move})
    return pd.DataFrame(rows)


def _self_test():
    # Two synthetic days with an IDENTICAL net opening_move (+2.0) but
    # opposite CLV -- confirms CLV genuinely differs from the already-tested
    # net-move predictor, not merely a rescaling of it.
    times_a = [time(9, 30 + i) for i in range(20)]  # grinds up all window -> closes at high
    times_b = [time(9, 30 + i) for i in range(20)]  # spikes then fades -> closes at low
    opens_a = list(np.linspace(100.0, 101.8, 20))
    closes_a = list(np.linspace(100.2, 102.0, 20))
    highs_a = [max(o, c) + 0.1 for o, c in zip(opens_a, closes_a)]
    lows_a = [min(o, c) - 0.1 for o, c in zip(opens_a, closes_a)]

    opens_b = [100.0] + list(np.linspace(100.2, 110.0, 9)) + list(np.linspace(109.5, 102.2, 10))
    closes_b = list(np.linspace(100.2, 110.0, 9)) + list(np.linspace(109.5, 102.2, 10)) + [102.0]
    highs_b = [max(o, c) + 5.0 for o, c in zip(opens_b, closes_b)]
    highs_b[9] = 115.0  # a genuine spike well above the window's own eventual close
    lows_b = [min(o, c) - 0.1 for o, c in zip(opens_b, closes_b)]

    # index length must match row count
    n_a = 20 + 60
    n_b = 20 + 60
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * n_a + [date(2023, 1, 3)] * n_b,
        "ny_time": times_a + [time(10, 5)] * 60 + times_b + [time(10, 5)] * 60,
        "open": opens_a + [102.0] * 60 + opens_b + [102.0] * 60,
        "close": closes_a + [103.0] * 60 + closes_b + [101.0] * 60,
        "high": highs_a + [103.5] * 60 + highs_b + [103.0] * 60,
        "low": lows_a + [101.5] * 60 + lows_b + [100.5] * 60,
        "volume": [100] * (n_a + n_b),
    })
    rth.index = pd.to_datetime(rth["trading_date"].astype(str))
    rth.index.name = None

    panel = build_panel(rth)
    assert len(panel) == 2, panel
    day_a = panel[panel["date"] == date(2023, 1, 2)].iloc[0]
    day_b = panel[panel["date"] == date(2023, 1, 3)].iloc[0]

    # Day A: ground steadily up, closed essentially at its own window high -> CLV near +1
    assert day_a["opening_clv"] > 0.5, day_a["opening_clv"]
    # Day B: spiked well above 102, then faded back down to close near its own window low -> CLV near -1
    assert day_b["opening_clv"] < -0.5, day_b["opening_clv"]
    # Both days' own net opening_move are close in sign/magnitude (both positive, both modest)
    # -- confirming CLV carries information the net-move measure alone does not.
    assert day_a["opening_move"] > 0 and day_b["opening_move"] > 0

    print("Self-test passed (CLV construction verified structurally, confirmed distinct from net move).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    panel = build_panel(rth)
    panel = panel.sort_values("date").reset_index(drop=True)
    print(f"  n = {len(panel)} trading days")

    print(f"\n{'='*90}\nUnconditioned: opening_clv -> rest_move\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["opening_clv"], panel["rest_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nExtreme CLV subsets (top/bottom decile -- the clearest buy/sell-pressure days)\n{'='*90}")
    hi = panel[panel["opening_clv"] >= panel["opening_clv"].quantile(0.9)]
    lo = panel[panel["opening_clv"] <= panel["opening_clv"].quantile(0.1)]
    r_hi, p_hi = stats.pearsonr(hi["opening_clv"], hi["rest_move"])
    r_lo, p_lo = stats.pearsonr(lo["opening_clv"], lo["rest_move"])
    print(f"  Top decile CLV (n={len(hi)}): mean rest_move={hi['rest_move'].mean():+.4f}pt  "
          f"r={r_hi:+.4f} p={p_hi:.4f}")
    print(f"  Bottom decile CLV (n={len(lo)}): mean rest_move={lo['rest_move'].mean():+.4f}pt  "
          f"r={r_lo:+.4f} p={p_lo:.4f}")

    print(f"\n{'='*90}\nCross-check vs. net opening_move (confirm CLV isn't just a rescaled net-move signal)\n{'='*90}")
    r_move, p_move = stats.pearsonr(panel["opening_move"], panel["rest_move"])
    r_clv_move, _ = stats.pearsonr(panel["opening_clv"], panel["opening_move"])
    print(f"  (reference) opening_move -> rest_move: r={r_move:+.4f} p={p_move:.4f}")
    print(f"  opening_clv vs. opening_move (own correlation): r={r_clv_move:+.4f}")


if __name__ == "__main__":
    main()
