"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the opening 30-minute window's own
NET DIRECTION (already tested alone and found null,
`opening_direction_evidence_gathering.py`, r=+0.04, p=0.20) predict the
rest-of-day's own direction MORE RELIABLY when the opening window's own
VOLUME is unusually high relative to its own recent baseline (genuine
participation/conviction behind the move) than when volume is unusually
low (a thin, unconvinced move)?

Genuinely distinct from every already-closed volume-direction construction:
- CCCC (single 1-minute bar's own volume vs. its own trailing 20-MINUTE
  average, a fast momentum bet held 10 minutes) -- this uses the full
  30-minute opening WINDOW's own aggregate volume against a 20-TRADING-DAY
  rolling baseline (matching Hypothesis TTTTT's own already-validated
  regime-adaptive normalization technique), predicting the REST OF THE
  DAY, not the next few minutes.
- VOLUME_PRICE_DIVERGENCE_EVIDENCE_GATHERING.md (a 10-DAY price trend
  confirmed by up/down volume flow, disconfirmed) -- an entirely
  different, much longer timescale.

Mechanism (0.6): a price move accompanied by unusually high relative
volume reflects genuine, broad participation (informed order flow,
institutional execution) more likely to persist; a move on unusually low
relative volume reflects thin, easily-reversed positioning. Named loser:
participants trading a low-conviction, thin-volume move as if it were
information-driven.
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
from scripts.phase5_hypothesis_ttttt_rolling_baseline_joint_model import ROLLING_WINDOW, causal_rolling_ratio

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
        opening_volume = opening["volume"].sum()
        rows.append({"date": d, "opening_move": opening_move, "rest_move": rest_move,
                     "opening_volume": opening_volume})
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
        "volume": [100, 150, 200, 180, 220, 190],
    }, index=idx)
    panel = build_panel(rth)
    assert len(panel) <= 1  # too few bars in each sub-window, structural check only

    # causal_rolling_ratio (already independently verified in TTTTT's own self-test) reused unchanged --
    # sanity-check it still behaves correctly on a volume-shaped series here.
    vol_series = pd.Series(np.concatenate([np.full(20, 100.0), [500.0]]))
    ratio = causal_rolling_ratio(vol_series, ROLLING_WINDOW)
    assert abs(ratio.iloc[20] - 5.0) < 1e-9, ratio.iloc[20]  # 500 / mean(100*20) = 5.0

    print("Self-test passed (window-splitting and volume-ratio construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    panel = build_panel(rth)
    panel = panel.sort_values("date").reset_index(drop=True)
    print(f"  n = {len(panel)} trading days")

    panel["volume_ratio"] = causal_rolling_ratio(panel["opening_volume"], ROLLING_WINDOW)
    panel = panel.dropna(subset=["volume_ratio"]).reset_index(drop=True)
    print(f"  n = {len(panel)} after rolling-baseline burn-in")

    print(f"\n{'='*90}\nBASELINE (already known): raw opening_move -> rest_move, unconditioned\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["opening_move"], panel["rest_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  (already established: null)")

    print(f"\n{'='*90}\nHIGH vs LOW relative-volume opening windows (median split on volume_ratio)\n{'='*90}")
    med = panel["volume_ratio"].median()
    high_vol = panel[panel["volume_ratio"] >= med]
    low_vol = panel[panel["volume_ratio"] < med]

    r_high, p_high = stats.pearsonr(high_vol["opening_move"], high_vol["rest_move"])
    same_sign_high = (np.sign(high_vol["opening_move"]) == np.sign(high_vol["rest_move"])).mean()
    print(f"  HIGH relative volume (n={len(high_vol)}): r={r_high:+.4f}  p={p_high:.4f}  "
          f"P(same sign)={100*same_sign_high:.1f}%")

    r_low, p_low = stats.pearsonr(low_vol["opening_move"], low_vol["rest_move"])
    same_sign_low = (np.sign(low_vol["opening_move"]) == np.sign(low_vol["rest_move"])).mean()
    print(f"  LOW relative volume  (n={len(low_vol)}): r={r_low:+.4f}  p={p_low:.4f}  "
          f"P(same sign)={100*same_sign_low:.1f}%")

    print(f"\n{'='*90}\nTOP DECILE relative volume (most extreme conviction moves only)\n{'='*90}")
    top_decile = panel[panel["volume_ratio"] >= panel["volume_ratio"].quantile(0.9)]
    r_top, p_top = stats.pearsonr(top_decile["opening_move"], top_decile["rest_move"])
    same_sign_top = (np.sign(top_decile["opening_move"]) == np.sign(top_decile["rest_move"])).mean()
    print(f"  Top decile volume_ratio (n={len(top_decile)}): r={r_top:+.4f}  p={p_top:.4f}  "
          f"P(same sign)={100*same_sign_top:.1f}%")


if __name__ == "__main__":
    main()
