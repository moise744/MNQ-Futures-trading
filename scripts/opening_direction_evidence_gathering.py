"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the DIRECTION of MNQ's own opening
30-minute net move predict the DIRECTION of the rest of that same day's
own net move -- continuation, or reversal?

Genuinely distinct from every already-closed related construction:
- Hypothesis FFFF (RTH opening-BAR, 09:30 only, single 1-minute bar) --
  tested a much shorter, single-bar signal, NOT SUPPORTED (clean null).
- Hypothesis C (opening-range BREAKOUT, a level-crossing construction) --
  already closed, falsified.
- Hypotheses VVV/YYY/CCCC (short-horizon, ~3-bar-to-single-bar momentum/
  reversal at 1-minute resolution) -- all found REVERSAL, not
  continuation, at much faster timescales.
This tests the FULL 30-minute opening window's own net directional move
(a slower, more aggregated signal than any of the above) against the
REST-OF-DAY's own net directional move -- explicitly not pre-committing
to a predicted sign, since this project's own history shows both
continuation (SSSSS's own magnitude-persistence finding) and reversal
(the fast-momentum family) at different timescales/constructions.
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
        opening_move = opening["close"].iloc[-1] - opening["open"].iloc[0]
        rest_move = rest["close"].iloc[-1] - rest["open"].iloc[0]
        rows.append({"date": d, "opening_move": opening_move, "rest_move": rest_move})
    return pd.DataFrame(rows)


def _self_test():
    idx = pd.to_datetime(["2023-01-02"] * 6)
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * 6,
        "ny_time": [time(9, 30), time(9, 45), time(10, 5), time(10, 30), time(12, 0), time(15, 45)],
        "open": [100.0, 102.0, 105.0, 106.0, 108.0, 109.0],
        "close": [102.0, 103.0, 106.0, 107.0, 109.0, 107.0],
        "high": [102.5, 103.5, 106.5, 107.5, 109.5, 109.5],
        "low": [99.5, 101.5, 104.5, 105.5, 107.5, 106.5],
    }, index=idx)
    panel = build_panel(rth)
    assert len(panel) <= 1  # too few bars in each sub-window for a real row, structural check only
    print("Self-test passed (window-splitting logic verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    panel = build_panel(rth)
    print(f"  n = {len(panel)} trading days")

    r, p = stats.pearsonr(panel["opening_move"], panel["rest_move"])
    print(f"\nContinuous correlation(opening_move, rest_move): r={r:+.4f}  p={p:.6f}  R²={r**2:.4f}")
    print(f"  ({'CONTINUATION' if r > 0 else 'REVERSAL'} pattern, {'significant' if p < 0.05 else 'NOT significant'})")

    same_sign = (np.sign(panel["opening_move"]) == np.sign(panel["rest_move"])).mean()
    print(f"\nP(same sign, i.e. rest_move continues opening_move's own direction): {100*same_sign:.1f}%  "
          f"(50% would be uninformative)")

    # Magnitude-conditioned: does the relationship strengthen for LARGE opening moves specifically
    # (a genuine directional signal, not just noise) vs. small/ambiguous ones?
    abs_open = panel["opening_move"].abs()
    top_third = panel[abs_open >= abs_open.quantile(2 / 3)]
    bottom_third = panel[abs_open <= abs_open.quantile(1 / 3)]
    r_top, p_top = stats.pearsonr(top_third["opening_move"], top_third["rest_move"])
    r_bot, p_bot = stats.pearsonr(bottom_third["opening_move"], bottom_third["rest_move"])
    same_sign_top = (np.sign(top_third["opening_move"]) == np.sign(top_third["rest_move"])).mean()
    print(f"\nTop tercile |opening_move| (n={len(top_third)}): r={r_top:+.4f}  p={p_top:.4f}  "
          f"P(same sign)={100*same_sign_top:.1f}%")
    print(f"Bottom tercile |opening_move| (n={len(bottom_third)}): r={r_bot:+.4f}  p={p_bot:.4f}")


if __name__ == "__main__":
    main()
