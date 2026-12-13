"""XAU/USD track (RESEARCH_RULES.md v22.104+) -- the weekend gap-fill construction
already tested on MNQ (v22.43, NULL for the weekend-specific subset),
never before tested on XAU/USD. Designed as a candidate for an
independent second XAU/USD-OHLC formal trial after three other
candidates were closed (NFP fade -- NULL; streak-reversal replication
-- causally inexecutable; round-number barriers -- MARGINAL, does not
clear both gates).

CAUSALITY, verified by construction: the weekend gap (Friday's own NY-
session close vs. the following Monday's own NY-session open) is fully
known and fixed the moment Monday's own session opens -- no
retrospective dependency of any kind, genuinely real-time actionable.

Mechanism, named loser (Part II Sec II.6), distinct from XAUUSD_ARLB1's
own intraday session-liquidity-sweep account: over the roughly 2.5-day
weekend, information accumulates with no continuous XAU/USD trading
to price it in gradually; the Monday reopen may either overshoot (favoring
GAP-FILL/reversion as more considered flow arrives) or reflect a
genuine, still-unfolding repricing (favoring CONTINUATION). Both tested
with equal seriousness.

Construction: NY-session-only. Gap = log(Monday's own NY-session open)
- log(Friday's own NY-session close); forward return = Monday's own
NY-session close vs. Monday's own NY-session open, signed onto the
NEGATIVE of the gap's own direction (positive = confirms gap-fill).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis. Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(ny: pd.DataFrame) -> pd.DataFrame:
    daily = ny.groupby("trade_date").agg(open=("open", "first"), close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily["dow"] = daily.index.dayofweek
    return daily.sort_index()


def build_weekend_events(daily: pd.DataFrame) -> pd.DataFrame:
    # The corpus tags a thin, single-print Sunday 17:00 ET reopen tick with its own
    # calendar date (dow==6) -- so the row immediately preceding a Monday in the
    # index is that Sunday stub, not the real preceding Friday. Look up Friday by
    # exact calendar-date arithmetic (Monday - 3 days) instead of index position.
    by_date = {d: row for d, row in daily.iterrows()}
    rows = []
    for d, row in daily.iterrows():
        if row["dow"] != 0:  # Monday only
            continue
        friday_date = d - pd.Timedelta(days=3)
        if friday_date not in by_date or by_date[friday_date]["dow"] != 4:
            continue
        gap = np.log(row["open"]) - np.log(by_date[friday_date]["close"])
        mon_ret = np.log(row["close"]) - np.log(row["open"])
        rows.append({"monday_date": d, "gap": gap, "mon_ret": mon_ret})
    return pd.DataFrame(rows).set_index("monday_date")


def run_block(events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events.index >= pd.Timestamp(start)) & (events.index <= pd.Timestamp(end))]
    block = block[block["gap"] != 0]
    signed = (block["mon_ret"] * -np.sign(block["gap"])).tolist()
    print(f"  n Mondays: {len(signed):,}")
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONFIRMS gap-fill" if res.point_estimate > 0 else "CONTRADICTS gap-fill (gap-and-go)"
    print(f"  Monday's own session return signed onto NEGATIVE of weekend gap: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily = build_daily(ny)
    events = build_weekend_events(daily)

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not yet a formal hypothesis)")
    print("=" * 78)
    print("Tests the weekend gap-fill effect on XAU/USD -- genuinely causal, mechanistically distinct")
    print("from XAUUSD_ARLB1's own intraday session-liquidity-sweep account.")


if __name__ == "__main__":
    main()
