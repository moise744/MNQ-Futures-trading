"""Deliberate year-by-year replication exception on the MNQ expanding-
wedge breakout candidate (v22.179, MARGINAL), justified by the same
precedent as v19.21/v22.49-50: full sign consistency across all 6
pooled dev/validation cells, development significant at all 3 horizons,
and validation's own 5-minute horizon landing at a genuine near-miss
(p=0.0553) rather than a clean fade. Checked before drawing any further
conclusion, per Part I Sec 10/11's own standing discipline.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_expanding_wedge_breakout_evidence_gathering import build_signal
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth

BLOCK_SIZE = 30
HORIZON_MIN = 5
YEARS = list(range(2020, 2026))


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Detecting expanding-wedge breakout events...")
    signal = build_signal(rth)
    col = f"fwd_ret_signed_{HORIZON_MIN}m"

    print(f"\nYear-by-year replication, {HORIZON_MIN}-minute horizon:")
    print(f"{'Year':<6}{'n':>8}{'mean_signed':>16}{'p':>10}  Lean")
    for year in YEARS:
        block = signal[signal.index.year == year]
        events = block[block["breakout_dir"] != 0]
        signed = events[col].dropna().tolist()
        if len(signed) < 30:
            print(f"{year:<6}{len(signed):>8}  too few events, skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"{year:<6}{len(signed):>8}{res.point_estimate:>16.6f}{res.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
