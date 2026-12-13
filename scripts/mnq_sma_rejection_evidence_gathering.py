"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.276+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh construction using one of the most widely-taught
classical technical indicators never yet tested as its own dedicated
screen anywhere in this program's entire revision history: a SIMPLE
MOVING AVERAGE (SMA) used as a dynamic support/resistance REJECTION
level. Distinct from every prior level-based screen (all of which used
either a fixed prior-session extreme/point, a swing point, or a
volume-weighted level like VWAP/POC/Value-Area -- none used a plain
trailing SMA of closes, the single most commonly cited "dynamic support/
resistance" tool in retail technical-analysis practice).

Mechanism, named loser (Part II Sec II.6), staleness gate disclosed up
front (Part II Sec II.7) -- one of the most widely-known indicators in
existence: REJECTION account -- a trend "tests" its own trailing SMA
(price dips to it, or pokes through intrabar) and, if the test fails to
close through, the SMA acts as genuine dynamic support/resistance and
the pre-existing trend resumes (a classical "buy the pullback to the
moving average" account). BREAKTHROUGH account (the natural comparison
group, not assumed inferior) -- a genuine close-through of the SMA marks
a real trend change, and the rejection cases that DO hold are simply
selection on already-persisting trends, carrying no incremental
information themselves.

Construction: RTH-only, pure OHLC. SMA = rolling 20-bar mean of closes,
lagged by one bar (so bar i's own close never contaminates the SMA level
tested against it). A TEST event fires when bar i's own [low, high] range
contains the SMA level. REJECTION = bar i's own close ends up on the SAME
side of the SMA as bar i-1's own close (the test failed to break
through); direction = the side being defended (sign of close[i-1] minus
SMA). Forward return from bar i's own close, signed onto that defended
direction, 5/10/15-minute horizons.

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

SMA_WINDOW = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_rejection_events(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    close = rth["close"]
    sma = close.groupby(rth["trade_date"]).transform(
        lambda s: s.rolling(SMA_WINDOW, min_periods=SMA_WINDOW).mean().shift(1)
    )
    rth["sma"] = sma

    hi = rth["high"].to_numpy()
    lo = rth["low"].to_numpy()
    c = rth["close"].to_numpy()
    s = rth["sma"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    n = len(rth)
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
            direction[i] = int(prior_side)  # REJECTION -- defended side holds

    rth["event_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests a plain 20-bar SMA as a dynamic rejection level -- never before tested in this program.")


if __name__ == "__main__":
    main()
