"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.299+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, classical oscillator never before tested in this
program: the Stochastic Oscillator (Lane, 1950s) -- alongside RSI
(v22.298, NULL) and MACD (v22.299, NULL) one of the most widely-taught
technical indicators in existence, yet structurally distinct from both:
RSI is built from the ratio of average GAINS to average LOSSES over a
trailing window; the Stochastic Oscillator instead measures where the
CURRENT CLOSE sits within the trailing HIGH-LOW RANGE (a genuinely
different construction, using range position rather than gain/loss
averaging), and MACD is a convergence/divergence measure between two
trend-following averages, not a bounded range-position oscillator at
all.

Mechanism, named loser (Part II Sec II.6), staleness gate disclosed up
front: REVERSAL account (the textbook prediction -- %K crossing into
overbought/oversold territory reflects an overextended move relative to
its own recent range, due for a pullback) vs. CONTINUATION account (a
genuine range-position extreme reflects real, still-unfolding directional
pressure). Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. %K(14) = (close - lowest_low(14)) /
(highest_high(14) - lowest_low(14)) * 100, computed causally per-day (no
cross-day contamination, strictly prior-bars-inclusive-of-current-bar
window, matching the standard definition). Event = the first bar where
%K crosses from the neutral zone into overbought (>=80, having been <80
the prior bar) or oversold (<=20, having been >20 the prior bar)
territory. Forward return signed onto the REVERSAL prediction, 5/10/15
-minute horizons.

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

STOCH_WINDOW = 14
OVERBOUGHT, OVERSOLD = 80.0, 20.0
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_stoch_k(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date

    def per_day(g: pd.DataFrame) -> pd.Series:
        hh = g["high"].rolling(STOCH_WINDOW, min_periods=STOCH_WINDOW).max()
        ll = g["low"].rolling(STOCH_WINDOW, min_periods=STOCH_WINDOW).min()
        rng = (hh - ll).replace(0, np.nan)
        return (g["close"] - ll) / rng * 100

    tmp = rth[["high", "low", "close", "trade_date"]]
    k = tmp.groupby("trade_date", group_keys=False).apply(per_day)
    return k


def find_events(rth: pd.DataFrame, k: pd.Series) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    k_prior = k.groupby(rth["trade_date"]).shift(1)

    event_dir = np.zeros(len(rth), dtype=int)
    ob_cross = (k >= OVERBOUGHT) & (k_prior < OVERBOUGHT)
    os_cross = (k <= OVERSOLD) & (k_prior > OVERSOLD)
    event_dir[ob_cross.fillna(False).to_numpy(dtype=bool)] = -1
    event_dir[os_cross.fillna(False).to_numpy(dtype=bool)] = 1

    rth["event_dir"] = event_dir
    return rth


def run_block(rth_full: pd.DataFrame, k: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    block_k = k.reindex(block.index)
    marked = find_events(block, block_k)
    events = marked[marked["event_dir"] != 0].copy()
    print(f"  n Stochastic-extreme events: {len(events):,} ({(events['event_dir']==1).sum():,} oversold, {(events['event_dir']==-1).sum():,} overbought)")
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
        lean = "REVERSAL (fade works)" if res.point_estimate > 0 else "CONTINUATION (fade fails)"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    k = compute_stoch_k(rth)

    run_block(rth, k, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, k, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the Stochastic Oscillator %K(14) overbought/oversold reversal -- genuinely distinct")
    print("from RSI (v22.298, NULL) and MACD (v22.299, NULL), a range-position rather than gain/loss measure.")


if __name__ == "__main__":
    main()
