"""XAU/USD track (RESEARCH_RULES.md v22.277+) -- the plain 20-bar SMA rejection
construction just tested on MNQ (v22.277, NULL), applied fresh to
XAU/USD's own NY session. Built and parameterized entirely independently,
per Part I Sec 2/22's own cross-asset-independence requirement -- no
assumption the MNQ null transfers.

Mechanism, both tested equally: REJECTION (a failed test of the trailing
SMA resumes the pre-existing trend -- the classical "buy the pullback"
account) vs. the comparison group where the rejection carries no
incremental information beyond selection on already-persisting trends.

Construction: NY-session-only, pure OHLC. SMA = rolling 20-bar mean of
closes, lagged by one bar. A TEST event fires when a bar's own range
contains the SMA; REJECTION = the bar's own close ends up on the same
side of the SMA as the prior bar's close. Forward return signed onto the
defended direction, 5/10/15-minute horizons.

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

SMA_WINDOW = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_rejection_events(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    close = ny["close"]
    sma = close.groupby(ny["trade_date"]).transform(
        lambda s: s.rolling(SMA_WINDOW, min_periods=SMA_WINDOW).mean().shift(1)
    )
    ny["sma"] = sma

    hi = ny["high"].to_numpy()
    lo = ny["low"].to_numpy()
    c = ny["close"].to_numpy()
    s = ny["sma"].to_numpy()
    dates = ny["trade_date"].to_numpy()

    n = len(ny)
    direction = np.zeros(n, dtype=int)
    for i in range(1, n):
        if np.isnan(s[i]) or dates[i] != dates[i - 1]:
            continue
        if not (lo[i] <= s[i] <= hi[i]):
            continue
        prior_side = np.sign(c[i - 1] - s[i])
        close_side = np.sign(c[i] - s[i])
        if prior_side == 0 or close_side == 0:
            continue
        if prior_side == close_side:
            direction[i] = int(prior_side)

    ny["event_dir"] = direction
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())].copy()
    marked = find_rejection_events(block)
    events = marked[marked["event_dir"] != 0].copy()
    print(f"  n SMA-rejection events: {len(events):,} ({(events['event_dir']==1).sum():,} bullish-defended, {(events['event_dir']==-1).sum():,} bearish-defended)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(marked["close"])
    for h_min in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h_min) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["event_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION (rejection holds)" if res.point_estimate > 0 else "REVERSAL (rejection fails)"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the SMA-rejection construction on XAU/USD (MNQ v22.277, NULL) -- built independently.")


if __name__ == "__main__":
    main()
