"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.63+) --
a genuinely fresh, well-documented calendar effect never tested in this
program: the "Santa Claus Rally" -- the last 5 trading days of December
plus the first 2 trading days of January (the classic Yale Hirsch
definition), a decades-old equity seasonality distinct from the already-
tested turn-of-month effect (v19.29, MARGINAL, which is about ordinary
month boundaries generally, not the year-end specifically).

Mechanism, named loser (Part II Sec II.6), reasonable hypotheses cited in
the literature, not independently derived here: reduced institutional
participation and lighter, more retail/seasonal-flow-driven trading
during the holiday period; completion of tax-loss selling by mid-
December, removing a source of downward pressure; and a general
"holiday cheer" sentiment effect. Per the staleness gate (Part II Sec
II.7), this is one of the most widely-cited calendar anomalies in all of
finance -- a strong prior expectation of a null or non-replicating result
applies, stated here before any result is seen.

Construction: RTH-only, pure OHLC. The Santa Claus Rally window = the
last 5 RTH trading days of each December plus the first 2 RTH trading
days of the following January (computed directly from the trading
calendar, no external data needed). Full-session (open-to-close) return
per trading day within the window, tested against zero and against a
matched non-window comparison population.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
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

BLOCK_SIZE = 5  # daily-level series
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(open=("open", "first"), close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily["full_day_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    return daily.sort_index()


def flag_santa_window(daily: pd.DataFrame) -> pd.Series:
    is_santa = pd.Series(False, index=daily.index)
    for year in sorted(set(daily.index.year)):
        dec_days = daily[(daily.index.year == year) & (daily.index.month == 12)].index
        jan_days = daily[(daily.index.year == year + 1) & (daily.index.month == 1)].index
        if len(dec_days) >= 5:
            is_santa.loc[dec_days[-5:]] = True
        if len(jan_days) >= 2:
            is_santa.loc[jan_days[:2]] = True
    return is_santa


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    santa = block[block["is_santa"]]
    non_santa = block[~block["is_santa"]]

    for name, sub in [("Santa Claus Rally window", santa), ("Rest of year", non_santa)]:
        rets = sub["full_day_ret"].dropna()
        res = block_bootstrap_mean(rets.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(rets):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)
    daily["is_santa"] = flag_santa_window(daily)
    print(f"Total Santa Claus Rally days flagged: {daily['is_santa'].sum():,} "
          f"(expected ~7/year x 6 years = ~42, edge years at corpus boundary may differ)")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("The classic 'Santa Claus Rally' (last 5 Dec + first 2 Jan trading days) -- one of the most")
    print("widely-cited calendar anomalies in finance. Staleness-gate expectation disclosed up front:")
    print("a null or non-replicating result would not be surprising.")


if __name__ == "__main__":
    main()
