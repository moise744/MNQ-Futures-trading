"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.173+)
-- continuing the fourth-independent-directional-edge search: a genuinely
different question about the already-built daily Point of Control (POC,
v22.47, NULL for the level-CROSSING hypothesis). This asks about the
POC's own multi-day MIGRATION TREND -- whether the "consensus fair value"
anchor has been consistently drifting in one direction over the past
several days -- as a predictor of the NEXT day's return, never asking
whether price crosses any specific level at all.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: GENUINE VALUE-SHIFT/CONTINUATION account -- a POC migrating
consistently in one direction for several consecutive days reflects a
real, gradual shift in the market's own collective view of fair value
(not a single day's noise), which should continue as the shift keeps
unfolding, with participants anchored to the OLD, stale consensus the
losing side. SNAP-BACK/MEAN-REVERSION account (equally plausible) -- a
multi-day POC drift could instead represent value getting stretched away
from a more durable equilibrium, due to snap back once the drift's own
underlying (e.g. short-term flow) exhausts itself, with late trend-
chasers of the drift the losing side.

Construction: reuses the identical coarse volume-profile POC computation
from v22.47 verbatim (`compute_daily_poc`). A 3-day-consistent migration
event = the last 3 consecutive daily POC changes are all the SAME sign
(strictly positive or strictly negative, no day flat or opposite);
target = the FOLLOWING day's own close-to-close return, signed onto the
migration's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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
from mnq_poc_crossing_evidence_gathering import compute_daily_poc

MIGRATION_STREAK = 3
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    closes = rth.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def build_migration_events(poc_by_day: pd.Series, daily_close: pd.Series) -> pd.DataFrame:
    poc = poc_by_day.copy()
    poc.index = pd.to_datetime(poc.index)
    poc = poc.sort_index()
    poc_change = poc.diff()
    sign = np.sign(poc_change)

    dates = poc.index.tolist()
    rows = []
    for i in range(MIGRATION_STREAK, len(dates)):
        window_signs = sign.iloc[i - MIGRATION_STREAK + 1: i + 1]
        if window_signs.isna().any() or (window_signs == 0).any():
            continue
        if not (window_signs == window_signs.iloc[0]).all():
            continue
        direction = window_signs.iloc[0]
        event_date = dates[i]
        # target: the FOLLOWING trading day's own close-to-close return
        close_dates = daily_close.index
        pos = close_dates.searchsorted(event_date)
        if pos + 1 >= len(close_dates):
            continue
        if close_dates[pos] != event_date:
            continue
        entry_close = daily_close.iloc[pos]
        exit_close = daily_close.iloc[pos + 1]
        fwd_ret = np.log(exit_close / entry_close)
        rows.append({"date": event_date, "direction": direction, "fwd_ret": fwd_ret,
                     "signed_ret": fwd_ret * direction})
    return pd.DataFrame(rows).set_index("date")


def run_block(events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = events[(events.index >= pd.Timestamp(start)) & (events.index <= pd.Timestamp(end))]
    print(f"  n {MIGRATION_STREAK}-day-consistent POC migration events: {len(sub):,}")
    if len(sub) < 30:
        print("  too few events, skipping")
        return
    res = block_bootstrap_mean(sub["signed_ret"].tolist(), block_size=5, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (genuine value shift)" if res.point_estimate > 0 else "SNAP-BACK (mean reversion)"
    print(f"  next-day return signed onto migration direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    print("Computing daily Point of Control (coarse volume-profile approximation)...")
    poc_by_day = compute_daily_poc(rth)
    daily_close = build_daily_closes(rth)

    events = build_migration_events(poc_by_day, daily_close)
    print(f"Total {MIGRATION_STREAK}-day-consistent migration events (2020-2025): {len(events):,}")

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Multi-day POC migration TREND (not a level crossing) -- genuinely distinct question from the")
    print("already-tested POC-crossing screen (v22.47, NULL). Continuation and snap-back pre-registered")
    print("as equally plausible outcomes.")


if __name__ == "__main__":
    main()
