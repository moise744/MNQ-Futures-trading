"""XAU/USD track (RESEARCH_RULES.md v22.273+) -- the Doji-cluster-breakout
construction just tested on MNQ (v22.273, MARGINAL -- a moderately-
replicated continuation effect after escalation), applied fresh to
XAU/USD's own NY session. Built and parameterized entirely independently,
per Part I Sec 2/22's own cross-asset-independence requirement -- no
assumption the MNQ result transfers.

Mechanism, both tested equally: CONTINUATION (a cluster of indecision
bars reflects a genuine buyer/seller standoff; the eventual breakout
resolves it and momentum carries through) vs. REVERSAL (the breakout is
a false resolution on the cluster's own thin liquidity, reverting once
absorbed).

Construction: NY-session-only, pure OHLC. A Doji-style bar has
|close-open| / (high-low) <= 0.15. A cluster = 3 or more consecutive
such bars (same-day only). Breakout = first subsequent bar closing
beyond the cluster's own high/low. Forward return signed onto breakout
direction, 5/10/15-minute horizons.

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

DOJI_BODY_RATIO = 0.15
CLUSTER_MIN = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakout_events(ny: pd.DataFrame) -> pd.DataFrame:
    o = ny["open"].to_numpy()
    h = ny["high"].to_numpy()
    l = ny["low"].to_numpy()
    c = ny["close"].to_numpy()
    dates = ny["trade_date"].to_numpy()
    rng = h - l
    with np.errstate(divide="ignore", invalid="ignore"):
        body_ratio = np.where(rng > 0, np.abs(c - o) / rng, 1.0)
    is_doji = body_ratio <= DOJI_BODY_RATIO

    n = len(ny)
    direction = np.zeros(n, dtype=int)
    i = 0
    while i < n - 1:
        if not is_doji[i]:
            i += 1
            continue
        j = i
        day = dates[i]
        while j + 1 < n and is_doji[j + 1] and dates[j + 1] == day:
            j += 1
        cluster_len = j - i + 1
        if cluster_len >= CLUSTER_MIN:
            cluster_hi = h[i:j + 1].max()
            cluster_lo = l[i:j + 1].min()
            k = j + 1
            while k < n and dates[k] == day:
                if c[k] > cluster_hi:
                    direction[k] = 1
                    break
                if c[k] < cluster_lo:
                    direction[k] = -1
                    break
                k += 1
            i = j + 1
        else:
            i = j + 1

    ny = ny.copy()
    ny["break_dir"] = direction
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())].copy()
    marked = find_breakout_events(block)
    events = marked[marked["break_dir"] != 0].copy()
    print(f"  n Doji-cluster-breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(marked["close"])
    for h_min in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h_min) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the Doji-cluster-breakout construction on XAU/USD (MNQ v22.273, MARGINAL) -- built independently.")


if __name__ == "__main__":
    main()
