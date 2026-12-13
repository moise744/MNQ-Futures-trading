"""Immediate year-by-year replication check on the HIGH-VOL-DOWN cell of
the asymmetric-volatility-regime screen (v22.202+): development was a
near-miss (p=0.0833, reversal-leaning) and validation cleared
significance with the SAME sign (p=0.0413) -- exactly the dev
-insignificant/validation-significant same-sign asymmetry Part I Sec 10
flags as suspicious. Checked immediately, before any conclusion.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_asymmetric_volday_continuation_evidence_gathering import build_daily_panel
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BLOCK_SIZE = 5
YEARS = list(range(2020, 2026))


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    panel = build_daily_panel(rth)

    print(f"\nYear-by-year replication, HIGH-VOL-DOWN cell only (tercile computed within each year):")
    print(f"{'Year':<6}{'n':>6}{'mean_signed':>16}{'p':>10}  Lean")
    for year in YEARS:
        block = panel[panel.index.year == year]
        if len(block) < 60:
            print(f"{year:<6}{len(block):>6}  too few days, skipping")
            continue
        threshold_hi = block["yesterday_vol"].quantile(2 / 3)
        high_down = block[(block["yesterday_vol"] >= threshold_hi) & (block["yesterday_dir"] < 0)]
        if len(high_down) < 20:
            print(f"{year:<6}{len(high_down):>6}  too few events, skipping")
            continue
        signed = high_down["today_ret_signed_onto_yesterday"].tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"{year:<6}{len(signed):>6}{res.point_estimate:>16.6f}{res.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
