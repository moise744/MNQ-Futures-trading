"""XAU/USD track (RESEARCH_RULES.md v22.174+) -- a genuinely fresh cross-
instrument test of the just-tested MNQ POC multi-day migration trend
screen (v22.174, MARGINAL): does XAU/USD's own daily volume-weighted
"fair value" anchor (Point of Control, POC), migrating consistently for
several days, predict the next day's return? Built fresh, independently
-- no assumption the MNQ result transfers (Part I Sec 2/22). Neither the
POC level-crossing question (MNQ's own v22.47, NULL) nor the migration-
trend question has ever been tested on XAU/USD before this screen.

Data-scope disclosure (Part I Sec 3): XAU/USD's own volume is Dukascopy's
own broker-specific tick-derived measure, not a consolidated market-wide
tape -- this finding, if any, must be labeled OHLC+volume(broker-specific)
throughout, never treated as equivalent to a true market-wide volume
profile.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: GENUINE VALUE-SHIFT/CONTINUATION vs. SNAP-BACK/MEAN
-REVERSION -- identical framing to the MNQ screen, restated for XAU/USD's
own daily NY-session structure.

Construction: NY-session daily bars (`build_ny_session`, already-
established convention); coarse volume-profile POC per day (typical
price binned into $0.50 buckets -- chosen fresh for gold's own price
scale, not copied from MNQ's $5-point convention, since gold trades at a
much smaller absolute price level); 3-day-consistent migration event
(identical definition to the MNQ screen); target = the following day's
own close-to-close return, signed onto migration direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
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

BIN_SIZE_DOLLARS = 0.50
MIGRATION_STREAK = 3
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_daily_poc(ny: pd.DataFrame) -> pd.Series:
    typical_price = (ny["high"] + ny["low"] + ny["close"]) / 3.0
    bucket = (typical_price / BIN_SIZE_DOLLARS).round() * BIN_SIZE_DOLLARS
    df = pd.DataFrame({"trade_date": ny["trade_date"], "bucket": bucket, "volume": ny["volume"]})
    vol_by_bucket = df.groupby(["trade_date", "bucket"])["volume"].sum()
    poc = vol_by_bucket.groupby(level=0).idxmax().apply(lambda t: t[1])
    poc.index = pd.to_datetime(poc.index)
    return poc.sort_index()


def build_daily_closes(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def build_migration_events(poc_by_day: pd.Series, daily_close: pd.Series) -> pd.DataFrame:
    poc_change = poc_by_day.diff()
    sign = np.sign(poc_change)
    dates = poc_by_day.index.tolist()

    rows = []
    for i in range(MIGRATION_STREAK, len(dates)):
        window_signs = sign.iloc[i - MIGRATION_STREAK + 1: i + 1]
        if window_signs.isna().any() or (window_signs == 0).any():
            continue
        if not (window_signs == window_signs.iloc[0]).all():
            continue
        direction = window_signs.iloc[0]
        event_date = dates[i]
        close_dates = daily_close.index
        pos = close_dates.searchsorted(event_date)
        if pos + 1 >= len(close_dates):
            continue
        if close_dates[pos] != event_date:
            continue
        entry_close = daily_close.iloc[pos]
        exit_close = daily_close.iloc[pos + 1]
        fwd_ret = np.log(exit_close / entry_close)
        rows.append({"date": event_date, "direction": direction, "signed_ret": fwd_ret * direction})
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
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Computing daily Point of Control (coarse volume-profile approximation, $0.50 bins)...")
    poc_by_day = compute_daily_poc(ny)
    daily_close = build_daily_closes(ny)

    events = build_migration_events(poc_by_day, daily_close)
    print(f"Total {MIGRATION_STREAK}-day-consistent migration events (2020-2025): {len(events):,}")

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+volume(broker-specific) -- cross-instrument test of MNQ's own v22.174 finding, built fresh,")
    print("not assumed to transfer.")


if __name__ == "__main__":
    main()
