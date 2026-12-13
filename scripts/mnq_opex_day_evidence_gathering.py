"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.60+) --
a genuinely fresh, well-documented real phenomenon never tested in this
program: monthly equity/index OPTIONS EXPIRATION (OPEX) -- the third
Friday of each month, when standard monthly equity and index options
expire. Distinct from every calendar candidate already tested (FOMC,
CPI, NFP, turn-of-month, day-of-week) -- this is specifically about
options-driven dealer hedging flow, not a macro data release or a
calendar-boundary effect. Quarterly OPEX (March/June/September/December,
"quadruple witching," when index futures and options both expire
simultaneously) is tested as a more extreme, disclosed subset.

Mechanism, named loser (Part II Sec II.6): as large options positions
approach expiration, dealers holding offsetting hedges must unwind them
(buying or selling the underlying to close out gamma exposure that is
about to disappear) -- a PINNING account holds this hedging flow tends to
concentrate price near strikes with the most open interest, dampening
volatility and creating a magnet-like, low-net-directional-drift session
(a MAGNITUDE-flavored prediction: LESS net movement, not itself a
direction). An UNWIND/VOLATILITY account holds the opposite: the
unwinding of large hedges, concentrated into a specific short window
(often the close), can itself create a directional volatility burst as
dealer flow is no longer offsetting -- a DIRECTIONAL prediction, tested
here specifically on the session's own last-30-minute return.

Construction: OPEX dates computed directly from the calendar (the third
Friday of each month, 2020-2025) -- no external data needed. Two tests,
both against a matched non-OPEX-day comparison population: (1) full RTH
session return (open to close) -- absolute magnitude compared, per the
pinning account's own magnitude prediction; (2) last-30-minute return
(15:30-16:00 ET) -- signed, testing for a directional unwind burst into
the close.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import calendar
import sys
from datetime import date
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
QUARTERLY_MONTHS = {3, 6, 9, 12}


def third_friday(year: int, month: int) -> date:
    cal = calendar.Calendar()
    fridays = [d for d in cal.itermonthdates(year, month) if d.month == month and d.weekday() == 4]
    return fridays[2]


def build_opex_dates(start_year: int, end_year: int) -> tuple[set, set]:
    monthly, quarterly = set(), set()
    for y in range(start_year, end_year + 1):
        for m in range(1, 13):
            d = third_friday(y, m)
            monthly.add(d)
            if m in QUARTERLY_MONTHS:
                quarterly.add(d)
    return monthly, quarterly


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(open=("open", "first"), close=("close", "last"))
    last30 = rth.between_time("15:30", "16:00")
    last30_ret = np.log(last30.groupby(last30.index.date)["close"].last()) - np.log(last30.groupby(last30.index.date)["open"].first())
    daily["last30_ret"] = last30_ret
    daily["full_day_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    return daily


def run_block(daily: pd.DataFrame, opex_dates: set, quarterly_dates: set, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())]
    is_opex = pd.Series(block.index, index=block.index).isin(opex_dates)
    is_quarterly = pd.Series(block.index, index=block.index).isin(quarterly_dates)

    for group_name, mask in [("Monthly OPEX days", is_opex), ("Quarterly OPEX (witching) days", is_quarterly), ("Non-OPEX days", ~is_opex)]:
        sub = block[mask]
        print(f"\n  --- {group_name} (n={len(sub):,}) ---")
        if len(sub) < 15:
            print("    too few days, skipping")
            continue
        abs_full = sub["full_day_ret"].dropna().abs()
        res_mag = block_bootstrap_mean(abs_full.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        print(f"    |full-day return| (magnitude, PINNING predicts SMALLER): mean={res_mag.point_estimate:.6f}")

        last30 = sub["last30_ret"].dropna()
        res_last30 = block_bootstrap_mean(last30.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res_last30.p_value < 0.05 else "not significant"
        print(f"    last-30-min return (directional, UNWIND predicts a burst): n={len(last30):,}, "
              f"mean={res_last30.point_estimate:+.6f}, p={res_last30.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)

    print("Computing OPEX dates (third Friday of each month, 2020-2025)...")
    opex_dates, quarterly_dates = build_opex_dates(2020, 2025)
    print(f"  {len(opex_dates)} monthly OPEX dates, {len(quarterly_dates)} of which are quarterly (witching)")

    run_block(daily, opex_dates, quarterly_dates, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, opex_dates, quarterly_dates, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests monthly options expiration (OPEX) and quarterly witching days -- a well-documented real")
    print("phenomenon never tested in this program. Pinning (magnitude) and unwind (direction, last 30min)")
    print("both tested, neither assumed.")


if __name__ == "__main__":
    main()
