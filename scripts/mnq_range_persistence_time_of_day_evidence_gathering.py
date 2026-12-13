"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.470+)
-- Phase 6 of the v22.408 standing research-strategy revision (Part I Sec.25):
explicit time-dependency testing, applied for the first time to an already-
VALIDATED magnitude classifier rather than the CLV directional lead (which
already had its own Phase-6 test, v22.414, NULL for Friday-concentration).

Question: does the already-established 30-minute realized-range PERSISTENCE
classifier (v22.166/167, PROMISING/EXPLORATORY for magnitude, decisive two-
gate pass + 6/6-year replication on both MNQ and XAU/USD) hold evenly across
the RTH session, or does its own informativeness concentrate at a specific
time of day (open/midday/close) -- per Part I Sec.25's own explicit
instruction that "genuine liquidity and participant composition differ
meaningfully across the trading day, and a state variable's own
informativeness may itself be time-conditional."

Not a rescue of anything -- the base classifier is already PROMISING/
EXPLORATORY on its own unconditioned evidence; this asks a genuinely new
question about WHERE within the session that already-established effect is
strongest, purely descriptive/diagnostic, Question A (magnitude) only,
Part I Sec.6 -- no directional claim.

Construction: reuses build_signal() from the original range-persistence
screen VERBATIM (Part II Sec.II.8 reuse discipline) -- non-overlapping
30-minute RTH blocks, causal range z-score, bottom-decile compression event,
forward same-day block's own range as target. Adds only a time-of-day
bucket label (OPENING/MIDDAY/CLOSING, based on block index within day) and
splits the already-computed compression-vs-other block-bootstrap difference
test by that bucket.

Budget-free Discovery-phase diagnostic (RESEARCH_RULES.md Part II Sec.II.12) -- NOT
a new hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used).
Same dev 2020-2022 / validation 2023-2025 split as the parent screen.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_range_persistence_short_horizon_evidence_gathering import (
    build_signal, WINDOW_MIN, EXTREME_DECILE, DEV_START, DEV_END, VAL_START, VAL_END,
)

BLOCKS_PER_DAY = 390 // WINDOW_MIN  # 13
# Split 13 same-day blocks into three roughly-equal time-of-day buckets.
OPEN_BLOCKS = {1, 2, 3, 4}
CLOSE_BLOCKS = {10, 11, 12, 13}
# everything else (5-9) = MIDDAY


def add_time_bucket(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    bars["block_idx"] = bars.groupby("trade_date").cumcount() + 1

    def bucket(i):
        if i in OPEN_BLOCKS:
            return "OPENING"
        if i in CLOSE_BLOCKS:
            return "CLOSING"
        return "MIDDAY"

    bars["tod_bucket"] = bars["block_idx"].apply(bucket)
    return bars


def self_test():
    """Verify block_idx numbering and bucket assignment on a hand-built synthetic day."""
    idx = pd.date_range("2024-01-02 09:30", periods=13, freq="30min", tz="America/New_York")
    df = pd.DataFrame({"trade_date": [idx[0].date()] * 13}, index=idx)
    df["block_idx"] = df.groupby("trade_date").cumcount() + 1
    assert list(df["block_idx"]) == list(range(1, 14)), df["block_idx"].tolist()

    def bucket(i):
        if i in OPEN_BLOCKS:
            return "OPENING"
        if i in CLOSE_BLOCKS:
            return "CLOSING"
        return "MIDDAY"

    labels = [bucket(i) for i in df["block_idx"]]
    assert labels == ["OPENING"] * 4 + ["MIDDAY"] * 5 + ["CLOSING"] * 4, labels
    print("Self-test passed: block numbering and time-of-day bucketing correct.")


def run_block_by_tod(bars: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 95}\n{label}\n{'=' * 95}")
    block = bars[(bars.index >= pd.Timestamp(start, tz="America/New_York")) &
                 (bars.index <= pd.Timestamp(end, tz="America/New_York"))]
    valid = block.dropna(subset=["range_z", "fwd_range"])
    # Threshold computed on the FULL block (matching the parent screen's own convention --
    # not re-derived per bucket, which would be a different, non-comparable construction).
    threshold = valid["range_z"].quantile(EXTREME_DECILE)

    for bucket_name in ["OPENING", "MIDDAY", "CLOSING"]:
        sub = valid[valid["tod_bucket"] == bucket_name]
        compressed = sub.loc[sub["range_z"] <= threshold, "fwd_range"]
        others = sub.loc[sub["range_z"] > threshold, "fwd_range"]
        if len(compressed) < 20 or len(others) < 20:
            print(f"  {bucket_name:<10} n_compressed={len(compressed):>5}  TOO FEW EVENTS, skipped")
            continue
        res = block_bootstrap_difference(
            compressed.tolist(), others.tolist(), block_size_a=5, block_size_b=5,
            n_bootstrap=3000, seed=0,
        )
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "PERSISTENCE" if res.point_estimate < 0 else "REVERSION"
        rel_pct = (compressed.mean() / others.mean() - 1) * 100 if others.mean() else float("nan")
        print(f"  {bucket_name:<10} n_c={len(compressed):>5} n_o={len(others):>6}  "
              f"mean|compressed={compressed.mean():.4f}  mean|other={others.mean():.4f}  "
              f"diff={res.point_estimate:+.4f} ({rel_pct:+.1f}%)  p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    self_test()

    print("\nLoading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    bars = build_signal(rth)
    bars = add_time_bucket(bars)

    print(f"\nBlock-count distribution across buckets (sanity check, should be stable day to day):")
    print(bars.groupby("tod_bucket")["block_idx"].count())

    run_block_by_tod(bars, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block_by_tod(bars, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 95}\nDiscovery-phase diagnostic conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 95)
    print("Question A (magnitude) only -- makes no directional claim (Part I Sec 6).")
    print("Tests whether the already-established range-persistence effect's own strength is time-of-day dependent.")


if __name__ == "__main__":
    main()
