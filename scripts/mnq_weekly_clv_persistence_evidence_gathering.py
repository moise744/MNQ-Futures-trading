"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.254+)

Track B (owner-directed, standing "continue and never stop until you find
something / keep running, don't wait for me" fully autonomous instruction,
2026-09-09): a weekly-granularity analogue of the already-tested daily
close-location-value (CLV) construction (v22.234, NULL on both MNQ and
XAU/USD, closed on economic-magnitude grounds) -- genuinely distinct
question, never tested at this timeframe: where did the WEEK close within
its own week's own range, and does that predict the FOLLOWING week's own
direction? Distinct from every other already-tested weekly construction
(Monday-range breakout, v22.127 NULL; week-over-week RETURN persistence,
v22.242 NULL; Friday close-unwind, v22.71/111 NULL) -- none of these use
the week's own CLOSE POSITION WITHIN ITS OWN RANGE, a fundamentally
different piece of information from the week's own net return alone (two
weeks can have an identical net return while closing at opposite ends of
their own respective ranges).

Mechanism, named loser (Part II Sec II.6): a week closing near its own
HIGH (strong CLV) reflects sustained buying pressure into the close, with
no immediate reversal pressure yet visible -- plausibly predicting
CONTINUATION into the following week (buyers still in control at the
week's own final print). A week closing near its own high after failing
to hold those levels intra-week could equally reflect exhaustion, favoring
REVERSAL. Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. Weekly CLV = (week's own close -
week's own low) / (week's own high - week's own low), computed from the
same Monday-through-Friday RTH aggregation already used for the week
-over-week return screen (v22.242); top/bottom decile CLV defines an
extreme-close-position week; target = the FOLLOWING week's own full RTH
-session return, signed onto the CLV's own direction (high CLV = bullish
signal, tested for continuation).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run: dev 2020-2022, validation 2023
-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
EXTREME_DECILE = 0.10


def build_weekly_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    idx_ny = rth.index.tz_convert("America/New_York")
    rth["iso_year"] = idx_ny.isocalendar().year.to_numpy()
    rth["iso_week"] = idx_ny.isocalendar().week.to_numpy()
    rth["week_key"] = list(zip(rth["iso_year"], rth["iso_week"]))

    weekly = rth.groupby("week_key").agg(
        week_open=("open", "first"), week_close=("close", "last"),
        week_high=("high", "max"), week_low=("low", "min"),
        week_start=("open", lambda s: s.index[0]),
    )
    weekly = weekly.sort_values("week_start")
    weekly["week_ret"] = np.log(weekly["week_close"] / weekly["week_open"])
    week_range = (weekly["week_high"] - weekly["week_low"]).replace(0, np.nan)
    weekly["week_clv"] = (weekly["week_close"] - weekly["week_low"]) / week_range - 0.5  # centered: +0.5=closed at high, -0.5=at low
    return weekly


def run_block(weekly: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    weekly = weekly.copy()
    weekly["next_week_ret"] = weekly["week_ret"].shift(-1)
    block = weekly[(weekly["week_start"] >= pd.Timestamp(start).tz_localize("America/New_York")) &
                    (weekly["week_start"] <= pd.Timestamp(end).tz_localize("America/New_York"))].dropna(
        subset=["week_clv", "next_week_ret"])
    lo = block["week_clv"].quantile(EXTREME_DECILE)
    hi = block["week_clv"].quantile(1 - EXTREME_DECILE)
    extreme = block[(block["week_clv"] <= lo) | (block["week_clv"] >= hi)]
    print(f"  n weeks total: {len(block):,}, extreme-CLV weeks: {len(extreme):,}")

    signed = (extreme["next_week_ret"] * np.sign(extreme["week_clv"])).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"  n={len(signed):>3} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    weekly = build_weekly_panel(rth)
    print(f"Total weeks in panel: {len(weekly):,}")

    run_block(weekly, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(weekly, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether a week's own close-location-value (position within its own range) predicts")
    print("the FOLLOWING week's own direction -- distinct from the already-tested weekly RETURN")
    print("persistence (v22.242, NULL) and Monday-range breakout (v22.127, NULL).")


if __name__ == "__main__":
    main()
