"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.154+) --
continuing the fourth-independent-edge search: the classical "pre-holiday
effect" (Lakonishok & Smidt 1988's own broader calendar-anomaly work,
already cited in this program's own turn-of-month screen, v19.29, but
never tested as its own dedicated screen) -- US equities have
historically shown abnormally strong returns on the trading day
immediately preceding an exchange holiday. Genuinely distinct from every
already-tested calendar construction (day-of-week, turn-of-month,
Santa Claus rally, OPEX, FOMC/CPI/NFP) -- none of those isolate the
pre-holiday trading day specifically.

Holiday-day detection is derived PURELY from the trading-date sequence
itself (no external holiday calendar or new dependency needed): a
trading day's own "ordinary" gap to the next trading day is 1 calendar
day (Mon-Thu) or 3 (Friday, spanning an ordinary weekend). Any day whose
own ACTUAL gap to the next trading day exceeds this ordinary gap is
flagged as a pre-holiday day (a midweek holiday adds 1+ extra days to a
weekday gap; a Friday or Monday holiday adds 1+ extra days to the
weekend gap). This is a purely mechanical, causal-at-EOD definition (a
trader would need the next session's own calendar to know a holiday is
coming -- which every real trader does, via a published exchange
calendar, so this is not lookahead into unknown information, merely a
convenient way to reconstruct known-in-advance holiday dates from the
data itself without a separate calendar file).

Mechanism, named loser (Part II Sec II.6): the classical account --
thin, complacent pre-holiday trading (retail/discretionary participants
already mentally "checked out," institutional desks reducing risk
before an illiquid closure) produces a mild but persistent upward bias,
with short-side hedgers/sellers who wait until after the holiday the
losing side. A NULL/no-effect account (thoroughly arbitraged, staleness
gate) is the strong prior expectation disclosed up front, since this is
a well-documented, decades-old finding.

Construction: RTH-only, pure OHLC, daily bars. Full-session return
compared between pre-holiday days and all other (ordinary) days.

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
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BLOCK_SIZE = 15
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(open=("open", "first"), close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["ret"] = np.log(daily["close"]) - np.log(daily["open"])

    dates = daily.index
    gap_days = (dates[1:] - dates[:-1]).days
    ordinary_gap = np.where(dates[:-1].dayofweek == 4, 3, 1)  # Friday -> 3, else 1
    is_pre_holiday = np.zeros(len(daily), dtype=bool)
    is_pre_holiday[:-1] = gap_days > ordinary_gap
    daily["is_pre_holiday"] = is_pre_holiday
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    pre = block.loc[block["is_pre_holiday"], "ret"].dropna()
    ordinary = block.loc[~block["is_pre_holiday"], "ret"].dropna()
    print(f"  n pre-holiday days: {len(pre)}, n ordinary days: {len(ordinary)}")
    print(f"  pre-holiday mean={pre.mean():+.6f}, ordinary mean={ordinary.mean():+.6f}")

    res = block_bootstrap_difference(pre.tolist(), ordinary.tolist(), block_size_a=1, block_size_b=BLOCK_SIZE,
                                      n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  difference (pre-holiday - ordinary): {res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)
    print(f"Total pre-holiday days flagged: {daily['is_pre_holiday'].sum():,} / {len(daily):,} trading days")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the classical pre-holiday effect (Lakonishok & Smidt 1988) -- staleness-gate")
    print("expectation disclosed up front for this decades-old, well-documented calendar anomaly.")


if __name__ == "__main__":
    main()
