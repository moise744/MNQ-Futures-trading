"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.65+) --
a genuinely fresh, literature-grounded candidate never tested in this
program: the "Pre-FOMC Announcement Drift" (Lucca & Moench, "The Pre-FOMC
Announcement Drift," Journal of Finance, 2015) -- the well-documented
finding that US equity index returns are abnormally positive in the ~24
hours preceding a SCHEDULED FOMC rate decision, largely independent of
the decision's own content.

Adaptation disclosed: the original paper's own window spans roughly 2pm
ET the day before the decision to 2pm ET on the decision day itself
(the FOMC's own standard 2:00pm ET announcement time) -- since 14:00 ET
falls within MNQ's own RTH session (09:30-16:00 ET) on BOTH the prior
trading day and the decision day, this window is fully constructible
from RTH-only 1-minute bars with no overnight/Globex data required, a
genuinely faithful (not merely approximate) replication of the published
window for this specific instrument.

FOMC scheduled-decision dates (2020-2025) compiled from the public
Federal Reserve meeting calendar (https://www.federalreserve.gov/
monetarypolicy/fomccalendars.htm) -- the two 2020 UNSCHEDULED emergency
rate cuts (March 3, March 15) are explicitly EXCLUDED, since the
pre-FOMC-drift mechanism is specifically about anticipation of a known,
SCHEDULED event, not a genuine surprise action.

Mechanism, named loser (Part II Sec II.6): Lucca & Moench's own account --
informed traders (and market makers pricing informational risk)
demand a return premium for holding risk into a known, scheduled
source of resolvable uncertainty; uninformed/liquidity traders who do
not systematically position ahead of FOMC are the structurally likely
losing counterparty, symmetric to how they lose to any well-documented
risk premium. Per the staleness gate (Part II Sec II.7): this is now a
DECADE-OLD, heavily-cited academic finding (2015) on an index whose own
options/futures markets are amongst the most heavily monitored in the
world -- a real prior expectation of decay/arbitrage exists, disclosed
here before any result is seen, though the effect has also been reported
to persist in some post-publication samples, so both outcomes are
genuinely informative.

Construction: RTH-only, pure OHLC. For each scheduled FOMC decision day,
drift return = log(close at 14:00 ET on decision day) - log(close at
14:00 ET on the immediately preceding RTH trading day). Compared against
a matched control population built the identical way from every
non-FOMC trading day (RTH close at 14:00 vs. the immediately preceding
trading day's own 14:00 close).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from datetime import date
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

# Scheduled FOMC rate-decision dates, 2020-2025 (2nd day of each 2-day meeting,
# 2:00pm ET announcement). Compiled from the public Fed meeting calendar.
# The two 2020 UNSCHEDULED emergency cuts (Mar 3, Mar 15) are excluded.
FOMC_DATES = [
    # 2020
    "2020-01-29", "2020-04-29", "2020-06-10", "2020-07-29",
    "2020-09-16", "2020-11-05", "2020-12-16",
    # 2021
    "2021-01-27", "2021-03-17", "2021-04-28", "2021-06-16",
    "2021-07-28", "2021-09-22", "2021-11-03", "2021-12-15",
    # 2022
    "2022-01-26", "2022-03-16", "2022-05-04", "2022-06-15",
    "2022-07-27", "2022-09-21", "2022-11-02", "2022-12-14",
    # 2023
    "2023-02-01", "2023-03-22", "2023-05-03", "2023-06-14",
    "2023-07-26", "2023-09-20", "2023-11-01", "2023-12-13",
    # 2024
    "2024-01-31", "2024-03-20", "2024-05-01", "2024-06-12",
    "2024-07-31", "2024-09-18", "2024-11-07", "2024-12-18",
    # 2025
    "2025-01-29", "2025-03-19", "2025-05-07", "2025-06-18",
    "2025-07-30", "2025-09-17",
]
FOMC_DATES = pd.to_datetime(FOMC_DATES).normalize()


def build_daily_14h_close(rth: pd.DataFrame) -> pd.Series:
    """Return the last RTH bar's own close at or before 14:00 ET, per trading day."""
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    win = rth[rth.index.time <= pd.Timestamp("14:00").time()]
    closes = win.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def build_drift_series(closes_14h: pd.Series) -> pd.Series:
    dates = closes_14h.index.tolist()
    prior = {d: dates[i - 1] for i, d in enumerate(dates) if i > 0}
    rows = {}
    for d, prev_d in prior.items():
        rows[d] = np.log(closes_14h[d]) - np.log(closes_14h[prev_d])
    return pd.Series(rows).sort_index()


def run_block(drift: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = drift[(drift.index >= pd.Timestamp(start)) & (drift.index <= pd.Timestamp(end))]
    fomc_mask = block.index.isin(FOMC_DATES)
    fomc = block[fomc_mask]
    non_fomc = block[~fomc_mask]

    print(f"  n FOMC decision days: {len(fomc)}, n non-FOMC days: {len(non_fomc)}")
    for name, series in [("FOMC decision-day drift", fomc), ("Non-FOMC control", non_fomc)]:
        res = block_bootstrap_mean(series.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(series):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

    diff = block_bootstrap_difference(fomc.tolist(), non_fomc.tolist(), block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    print(f"  Difference (FOMC - control): {diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    closes_14h = build_daily_14h_close(rth)
    drift = build_drift_series(closes_14h)

    run_block(drift, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(drift, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nSupplementary: per-year sign check (FOMC-day mean drift vs. non-FOMC control mean)")
    print("=" * 78)
    for year in range(2020, 2026):
        yr = drift[drift.index.year == year]
        fomc_mask = yr.index.isin(FOMC_DATES)
        fomc_mean = yr[fomc_mask].mean()
        control_mean = yr[~fomc_mask].mean()
        n = fomc_mask.sum()
        lean = "FOMC>control" if fomc_mean > control_mean else "FOMC<control"
        print(f"  {year}: n_fomc={n}, fomc_mean={fomc_mean:+.6f}, control_mean={control_mean:+.6f} [{lean}]")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Replicates Lucca & Moench (2015) 'Pre-FOMC Announcement Drift' on MNQ's own RTH data, using the")
    print("14:00 ET announcement-time window directly (no overnight data needed). Staleness-gate expectation")
    print("disclosed up front: a decade-old, heavily-cited finding on a heavily-monitored index.")


if __name__ == "__main__":
    main()
