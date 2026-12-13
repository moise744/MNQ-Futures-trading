"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.278+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh single-bar candle geometry: a "two-sided rejection" bar
-- a bar with a substantial wick on BOTH ends (the body sits near the
middle of its own range), reflecting a bar that tested both directions
within itself and was rejected both times. Distinct from the single-
sided rejection candle (v19.3, NULL, requires ONE long wick and a small
body, not two), the Doji cluster (v22.273/274, requires a small body but
makes no requirement about wick SIZE or symmetry, and is a multi-bar
cluster condition, not a single-bar one), and the conviction bar
(v22.259/267, requires a LARGE range and a close NEAR an extreme -- the
opposite geometry, no two-sided wick at all).

Mechanism, named loser (Part II Sec II.6): a two-sided rejection bar
reflects a moment where BOTH the buy-side and sell-side liquidity
pools were tested and defended within a single bar -- whichever side
eventually gives way (the first subsequent breakout of the bar's own
high or low) plausibly does so because that side's own resting liquidity
was already partially consumed by the bar's own two-sided test, favoring
CONTINUATION once broken. The REVERSAL account -- the eventual breakout
is itself a fakeout on the same bar's own already-exhausted, thin
liquidity, and reverts -- is tested with equal seriousness.

Construction: RTH-only, pure OHLC. A two-sided rejection bar has both
upper_wick_ratio = (high-max(open,close))/(high-low) >= 0.30 AND
lower_wick_ratio = (min(open,close)-low)/(high-low) >= 0.30 (both wicks
substantial, body compressed toward the middle). The breakout event is
the first subsequent bar (same day) closing beyond that bar's own high
or low; forward return from the breakout bar's own close, signed onto
breakout direction, 5/10/15-minute horizons.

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

WICK_RATIO_MIN = 0.30
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakout_events(rth: pd.DataFrame) -> pd.DataFrame:
    o = rth["open"].to_numpy()
    h = rth["high"].to_numpy()
    l = rth["low"].to_numpy()
    c = rth["close"].to_numpy()
    dates = rth.index.date
    rng = h - l
    body_hi = np.maximum(o, c)
    body_lo = np.minimum(o, c)
    with np.errstate(divide="ignore", invalid="ignore"):
        upper_wick = np.where(rng > 0, (h - body_hi) / rng, 0.0)
        lower_wick = np.where(rng > 0, (body_lo - l) / rng, 0.0)
    is_two_sided = (upper_wick >= WICK_RATIO_MIN) & (lower_wick >= WICK_RATIO_MIN)

    n = len(rth)
    direction = np.zeros(n, dtype=int)
    for i in range(n - 1):
        if not is_two_sided[i]:
            continue
        day = dates[i]
        bar_hi, bar_lo = h[i], l[i]
        k = i + 1
        while k < n and dates[k] == day:
            if c[k] > bar_hi:
                direction[k] = 1
                break
            if c[k] < bar_lo:
                direction[k] = -1
                break
            k += 1

    rth = rth.copy()
    rth["break_dir"] = direction
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    marked = find_breakout_events(block)
    events = marked[marked["break_dir"] != 0].copy()
    print(f"  n two-sided-rejection-breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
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
    print("Tests a single-bar two-sided-rejection geometry's own breakout -- genuinely distinct from")
    print("the one-sided rejection candle, the Doji cluster, and the conviction bar.")


if __name__ == "__main__":
    main()
