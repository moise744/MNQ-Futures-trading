"""Holding-period robustness sweep on the MNQ multi-day extreme-move
reversal candidate (v22.128-129), per Part I Sec 11's own threshold-
artifact-risk discipline: was the originally-tested 5-day hold an
arbitrary, suboptimal choice? Reuses `mnq_multiday_extreme_move_mae_mfe.py`'s
own `run_block` with HORIZON swept across 1-5 days.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import mnq_multiday_extreme_move_mae_mfe as mae_mfe
from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes, build_signal

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_hilo = mae_mfe.build_daily_hilo(rth)
    daily_close = build_daily_closes(rth)
    signal = build_signal(daily_close)

    for h in [1, 2, 3, 4, 5]:
        mae_mfe.HORIZON = h
        print(f"\n{'#' * 90}\nHOLDING PERIOD = {h} day(s)\n{'#' * 90}")
        mae_mfe.run_block(signal, daily_hilo, DEV_START, DEV_END, f"DEVELOPMENT (hold={h}d)")
        mae_mfe.run_block(signal, daily_hilo, VAL_START, VAL_END, f"VALIDATION (hold={h}d)")


if __name__ == "__main__":
    main()
