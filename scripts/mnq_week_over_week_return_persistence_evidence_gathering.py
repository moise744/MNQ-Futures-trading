"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.241+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): a genuinely fresh WEEKLY-timeframe
RETURN-persistence construction never tested in this program. Distinct
from every prior weekly-level construction: Monday-range breakout (v22.
127, a LEVEL break, not a return), day-of-week (v19.12, tests Monday's
OWN return, not the prior full week's), turn-of-month (v19.29), Friday
close-unwind (v22.71/111, tests Mon-Thu cumulative trend predicting only
Friday's own final hour, not the FOLLOWING week), the weekend-gap family
(v22.43/46, the Friday-to-Monday GAP, not a full week's own return).
This is the direct weekly-timeframe analogue of the already-tested
daily-streak-continuation screen (v22.137, NULL) and the classic
"weekly momentum/reversal" question in equity-index literature -- never
asked at this specific (full ISO week) granularity on MNQ before.

Mechanism, named loser (Part II Sec II.6): CONTINUATION (a full week's
own realized direction reflects a genuine, still-unfolding institutional
positioning shift that persists into the following week -- the classic
weekly-momentum account) vs. REVERSAL (a full week's own move reflects
a temporary imbalance that mean-reverts once the following week's own
flow normalizes). Both tested with equal seriousness -- no directional
assumption made in advance.

Construction: RTH-only, pure OHLC. Each ISO calendar week's own full
-session return (first RTH bar's own open of the week's first trading
day, through the last RTH bar's own close of the week's last trading
day -- skipping any week with no RTH data, e.g. a holiday-only week);
target = the immediately FOLLOWING week's own full-session return,
signed onto the current week's own direction. A multi-day holding
period should mechanically produce larger, more cost-resistant raw
point moves than most intraday constructions tested in this program,
at the cost of much lower trade frequency (once per week).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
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


def build_weekly_returns(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    idx_ny = rth.index.tz_convert("America/New_York")
    rth["iso_year"] = idx_ny.isocalendar().year.to_numpy()
    rth["iso_week"] = idx_ny.isocalendar().week.to_numpy()
    rth["week_key"] = list(zip(rth["iso_year"], rth["iso_week"]))

    weekly = rth.groupby("week_key").agg(
        week_open=("open", "first"), week_close=("close", "last"),
        week_start=("open", lambda s: s.index[0]),
    )
    weekly = weekly.sort_values("week_start")
    weekly["week_ret"] = np.log(weekly["week_close"] / weekly["week_open"])
    return weekly


def run_block(weekly: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    weekly = weekly.copy()
    weekly["prior_ret"] = weekly["week_ret"].shift(1)
    weekly["fwd_ret"] = weekly["week_ret"]  # this week's own return, given last week's
    block = weekly[(weekly["week_start"] >= pd.Timestamp(start).tz_localize("America/New_York")) &
                    (weekly["week_start"] <= pd.Timestamp(end).tz_localize("America/New_York"))].dropna(
        subset=["prior_ret", "fwd_ret"])
    print(f"  n weeks: {len(block):,}")

    signed = (block["fwd_ret"] * np.sign(block["prior_ret"])).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "continuation" if res.point_estimate > 0 else "reversal"
    print(f"  n={len(signed):>3} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    weekly = build_weekly_returns(rth)
    print(f"Total weeks in panel: {len(weekly):,}")

    run_block(weekly, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(weekly, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether a full ISO week's own realized return predicts the FOLLOWING week's own")
    print("return -- the weekly-timeframe analogue of the already-tested daily-streak screen.")


if __name__ == "__main__":
    main()
