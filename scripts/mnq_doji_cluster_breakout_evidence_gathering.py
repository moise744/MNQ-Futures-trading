"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.272+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh candle-based construction: a cluster of consecutive
"Doji"-style indecision bars (a small body relative to the bar's own
total range, WITHOUT the one-sided-wick requirement of a rejection
candle) followed by a breakout. Distinct from: the rejection candle
(v19.3, NULL, requires a LARGE one-sided wick specifically, wick ratio
>=0.6, body ratio <=0.3 -- a Doji has no such one-sidedness requirement,
it can have small wicks on both sides); range compression (v19.4,
MARGINAL, a rolling-percentile RANGE threshold, not a per-bar candle-
body-shape condition); NR7 (v22.83/84, NULL, narrowest-of-7 RANGE, not
body shape); the inside day (v22.268/269, NULL, containment, not body
shape). A cluster of small-bodied bars reflects sustained indecision at
the single-bar level, a genuinely different microstructure signature
than a merely narrow RANGE (a bar can have a wide range with a small
body if it round-trips within the bar) or a contained daily range.

Mechanism, named loser (Part II Sec II.6): CONTINUATION account -- a
cluster of indecision bars reflects a genuine standoff between buyers
and sellers; the eventual breakout resolves that standoff in favor of
whichever side wins, and momentum should carry through. REVERSAL
account -- the breakout is a false resolution on the cluster's own thin,
indecisive liquidity, and reverts once that initial push is absorbed.
Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. A Doji-style bar has |close-open| /
(high-low) <= DOJI_BODY_RATIO (a small body relative to its own range).
A cluster = CLUSTER_MIN or more CONSECUTIVE such bars. The breakout event
is the first subsequent bar closing beyond the cluster's own high/low
(computed over the cluster's own bars only, fully causal at the moment
the cluster completes); forward return from the breakout bar's own
close, signed onto breakout direction, 5/10/15-minute horizons.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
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

DOJI_BODY_RATIO = 0.15
CLUSTER_MIN = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakout_events(rth: pd.DataFrame) -> pd.DataFrame:
    """Fully causal, single forward pass over the RTH sequence within each
    trading day (no cross-day cluster carryover)."""
    o = rth["open"].to_numpy()
    h = rth["high"].to_numpy()
    l = rth["low"].to_numpy()
    c = rth["close"].to_numpy()
    dates = rth.index.date
    rng = h - l
    with np.errstate(divide="ignore", invalid="ignore"):
        body_ratio = np.where(rng > 0, np.abs(c - o) / rng, 1.0)
    is_doji = body_ratio <= DOJI_BODY_RATIO

    n = len(rth)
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

    rth = rth.copy()
    rth["break_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests a Doji-style indecision-cluster breakout -- genuinely distinct from rejection")
    print("candles (one-sided wick), range compression, NR7, and inside-day constructions.")


if __name__ == "__main__":
    main()
