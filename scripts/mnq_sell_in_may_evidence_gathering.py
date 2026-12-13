"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.97+) --
a genuinely fresh calendar-seasonality construction never tested in this
program: "Sell in May and Go Away" -- the well-documented claim that US
equity returns are systematically stronger November-April ("winter")
than May-October ("summer"). Distinct from the already-tested turn-of-
month (month BOUNDARIES) and day-of-week (weekdays) screens -- this
tests CALENDAR-MONTH-GROUP seasonality specifically.

Mechanism, named loser (Part II Sec II.6): the classic account --
reduced institutional trading activity and thinner summer liquidity
(many desks reduce risk/staffing over the northern-hemisphere summer)
produces weaker genuine price discovery and lower realized returns
May-October, with winter's own fuller participation producing stronger
returns November-April. Per the staleness gate (Part II Sec II.7): this
is one of the most widely-cited calendar anomalies in all of finance,
decades old and heavily publicized -- a strong prior expectation of a
null or non-replicating result applies, disclosed here before any
result is seen.

Construction: RTH-only, pure OHLC. Full-session (open-to-close) daily
return; WINTER group = November-April (inclusive), SUMMER group = May-
October (inclusive); block-bootstrap difference test (winter - summer).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
WINTER_MONTHS = {11, 12, 1, 2, 3, 4}


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(open=("open", "first"), close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily["full_day_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    daily["is_winter"] = daily.index.month.isin(WINTER_MONTHS)
    return daily.sort_index()


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    winter = block[block["is_winter"]]["full_day_ret"].dropna()
    summer = block[~block["is_winter"]]["full_day_ret"].dropna()

    for name, sub in [("WINTER (Nov-Apr)", winter), ("SUMMER (May-Oct)", summer)]:
        res = block_bootstrap_mean(sub.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(sub):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

    diff = block_bootstrap_difference(winter.tolist(), summer.tolist(), block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    print(f"  Difference (winter - summer): {diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests 'Sell in May' -- one of finance's most widely-cited calendar anomalies. Staleness-gate")
    print("expectation disclosed up front: a null or non-replicating result would not be surprising.")


if __name__ == "__main__":
    main()
