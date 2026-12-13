"""XAU/USD track (RESEARCH_RULES.md v22.275+) -- the volume-accelerating-
momentum-burst construction just tested on MNQ (v22.275, MARGINAL -- a
real, well-powered dev effect that fades in validation), applied fresh
to XAU/USD's own NY session. Built and parameterized entirely
independently, per Part I Sec 2/22's own cross-asset-independence
requirement -- no assumption the MNQ result transfers. Labeled
`OHLC+volume(broker-specific)` per Part I Sec 3 -- XAU/USD's own
Dukascopy tick-count volume, disclosed as broker-specific, never treated
as equivalent to a consolidated-tape measure.

Mechanism, both tested equally: CONTINUATION (rising volume alongside a
persisting move reflects a genuine, still-building participation surge)
vs. EXHAUSTION (an accelerating volume burst reflects a climactic,
late-stage rush that consumes available counterparty liquidity and
reverses).

Construction: NY-session-only, OHLC+volume(broker-specific). Event fires
at bar i (same trading day only) when sign(close-open) matches at bars
i, i-1, i-2 (all nonzero, same sign) AND volume[i] > volume[i-1] >
volume[i-2] -- fully causal by construction (fires at the first
qualifying bar, never requiring later confirmation, the same discipline
already verified for v22.118).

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

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_events(ny: pd.DataFrame) -> pd.DataFrame:
    o = ny["open"].to_numpy()
    c = ny["close"].to_numpy()
    v = ny["volume"].to_numpy()
    dates = ny["trade_date"].to_numpy()
    direction = np.sign(c - o)

    n = len(ny)
    event_dir = np.zeros(n, dtype=int)
    for i in range(2, n):
        if dates[i] != dates[i - 1] or dates[i] != dates[i - 2]:
            continue
        d0, d1, d2 = direction[i], direction[i - 1], direction[i - 2]
        if d0 == 0 or d0 != d1 or d1 != d2:
            continue
        if v[i] > v[i - 1] > v[i - 2]:
            event_dir[i] = int(d0)

    ny = ny.copy()
    ny["event_dir"] = event_dir
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())].copy()
    marked = find_events(block)
    events = marked[marked["event_dir"] != 0].copy()
    print(f"  n volume-accelerating-burst events: {len(events):,} ({(events['event_dir']==1).sum():,} up, {(events['event_dir']==-1).sum():,} down)")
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
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/EXHAUSTION"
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
    print("Tests the volume-accelerating-burst construction on XAU/USD (MNQ v22.275, MARGINAL) -- built independently.")


if __name__ == "__main__":
    main()
