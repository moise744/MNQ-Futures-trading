"""Scope-generalization test of MNQ_STREAK_MONOTONIC_BODY_REVERSAL
(RESEARCH_RULES.md v22.76-77-80-81) -- does the same monotonic-body streak-
reversal mechanism, just found decisively on RTH and independently
replicated on XAU/USD, also hold during MNQ's own OVERNIGHT (Globex)
session? A genuine scope question, not a rescue -- the RTH result
already passed cleanly on its own. Per RESEARCH_RULES.md Sec 2's own hard
no-overnight-exposure requirement for FINAL deployment, this is
Discovery-phase mechanism-scope research only (overnight information as
context is always allowed, Sec 19) -- not itself a proposal to hold
positions overnight.

Reuses the identical streak/shape-detection logic verbatim; only the
session filter changes (overnight/Globex bars instead of RTH).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_streak_acceleration_deceleration_evidence_gathering import build_streak_events

RTH_START, RTH_END = "09:30", "16:00"
HORIZON_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_overnight(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = ~((idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time()))
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out.sort_index()


def run_block(overnight: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = overnight[(overnight.index >= pd.Timestamp(start, tz=overnight.index.tz)) & (overnight.index <= pd.Timestamp(end, tz=overnight.index.tz))]
    marked = build_streak_events(block)
    events = marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]
    print(f"  n monotonic-body streak events: {len(events):,}")

    log_close = np.log(marked["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    sub_fwd = fwd.reindex(events.index).dropna()
    e = events.loc[sub_fwd.index]
    signed = sub_fwd * e["streak_dir"]
    res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"  horizon={HORIZON_MIN}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    overnight = to_overnight(full)

    run_block(overnight, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(overnight, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nScope-generalization test (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Does the monotonic-body streak-reversal mechanism hold during MNQ's own overnight/Globex")
    print("session? Discovery-phase mechanism-scope research only -- not a final-deployment proposal")
    print("(RESEARCH_RULES.md Sec 2's own hard no-overnight-exposure requirement is unaffected).")


if __name__ == "__main__":
    main()
