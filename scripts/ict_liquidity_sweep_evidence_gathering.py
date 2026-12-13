"""Discovery-phase evidence-gathering: ICT "Liquidity Sweep" concept (broad,
modern framing), part of the owner-requested ICT deep-dive.

This is DISTINCT from `PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog entry 16
(already examined, and rejected by a former NYSE floor market maker: the
claim that a market maker can see an individual retail trader's specific
resting stop order and deliberately targets it). The modern ICT framing
tested here is structural/statistical, not about individual-order
visibility: price breaking beyond a recent swing high/low sweeps the pool
of resting orders (stops, breakout entries) that structurally accumulate
there, providing the liquidity a large order needs to fill into -- then
reverses once that pool is consumed. No claim about who can "see" any
specific order; the mechanism is about where liquidity concentrates, not
who is hunting it. Verified via primary-source web research before
operationalizing (RESEARCH_RULES.md 0.15).

Claim: a bar that (a) makes a new N-bar extreme (sweeping the liquidity
resting beyond the prior swing high/low) but (b) closes back inside the
prior range (rejecting the breakout) signals a reversal.

Mechanism (RESEARCH_RULES.md 0.6 -- independently developed, source gives
"engineered move to grab liquidity" as pattern language, not a structural
loser): resting stop and breakout orders cluster just beyond recent swing
extremes (a structural fact about how retail/algorithmic order placement
works, not a claim about intent). A large participant needing to fill a
big order may deliberately or incidentally trade through that level to
access the resulting liquidity pool: once consumed, the order-flow
imbalance that pushed price there is exhausted, and if the large
participant's own directional interest is opposite to the breakout, price
reverses. Named loser: breakout traders who enter ON the break of the
swing extreme, providing the exact liquidity a large opposite-direction
order needs to fill against, then get run over as that order's own
pressure reverses price.

Mechanism-timeframe check (0.16): liquidity provision/consumption,
seconds to minutes -- 1-minute OHLCV, full 2020-2023 development block,
no MBO needed (this is a price-structure claim, not queue-position).

Staleness gate (0.7): a very widely discussed retail concept; high prior.
Genuinely distinct from catalog entry 16's already-rejected narrower claim
and from closed Hypotheses G (undifferentiated CUSUM shock-reversal) and O
(RSI(80/20) fresh-crossing reversal) -- this signal is defined by breaking
a specific PRICE LEVEL (a recent swing extreme) and then closing back
inside it, not by a statistical return-magnitude threshold or an RSI
extreme (RESEARCH_RULES.md 0.22: not a re-litigation of either).

Not a pre-registered hypothesis test. Two lookback widths (N=10, N=20 bars)
tested together as a stated-in-advance robustness set. No decision rule.
Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon

BLOCK_SIZE = 30
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
N_BOOTSTRAP = 5000
LOOKBACKS = [10, 20]


class _PM:
    def __init__(self, fill_ts, results):
        self.fill_ts = fill_ts
        self.results = results


def run_for_lookback(n_bars: int, o, h, l, c, idx, n):
    # Rolling N-bar high/low, EXCLUDING the current bar (must be knowable
    # before this bar prints, no lookahead): shift(1) equivalent via
    # manual rolling window over [i-n_bars, i-1].
    roll_high = pd.Series(h).rolling(n_bars).max().shift(1).to_numpy()
    roll_low = pd.Series(l).rolling(n_bars).min().shift(1).to_numpy()

    bearish_sweep = (h > roll_high) & (c < roll_high)  # new high made, then rejected -> short
    bullish_sweep = (l < roll_low) & (c > roll_low)    # new low made, then rejected -> long

    n_bear, n_bull = int(np.nansum(bearish_sweep)), int(np.nansum(bullish_sweep))
    print(f"    N={n_bars}: {n_bear} bearish sweeps, {n_bull} bullish sweeps detected")

    close_arr = c
    pool = []
    for i in np.where(bearish_sweep)[0]:
        entry_price = float(close_arr[i])
        results, valid = {}, True
        for label, hz in HORIZONS.items():
            j = i + hz
            if j >= n:
                valid = False
                break
            results[label] = float((close_arr[j] - entry_price) * -1)
        if valid:
            pool.append(_PM(idx[i], results))
    for i in np.where(bullish_sweep)[0]:
        entry_price = float(close_arr[i])
        results, valid = {}, True
        for label, hz in HORIZONS.items():
            j = i + hz
            if j >= n:
                valid = False
                break
            results[label] = float((close_arr[j] - entry_price) * 1)
        if valid:
            pool.append(_PM(idx[i], results))

    baseline_by_horizon = {label: float(np.mean(close_arr[hz:] - close_arr[:-hz])) for label, hz in HORIZONS.items()}
    print(f"    {len(pool)} markouts computed (both directions combined)")
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        base = baseline_by_horizon[label]
        excess = res.point_estimate - base
        sig = res.significant_at_05 and excess >= 2.0 and res.point_estimate > 0
        print(f"      {label}: n={res.n_observations} mean={res.point_estimate:+.4f} "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}] p={res.p_value:.3f} "
              f"baseline={base:+.4f} excess={excess:+.4f} {'SIG' if sig else ''}")


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    o, h, l, c = df["open"].to_numpy(), df["high"].to_numpy(), df["low"].to_numpy(), df["close"].to_numpy()
    idx = df.index
    n = len(df)
    print(f"  {n:,} 1-minute bars")

    print("\n=== Liquidity Sweep (swing-extreme break + close-back-inside) reversal check ===")
    for n_bars in LOOKBACKS:
        run_for_lookback(n_bars, o, h, l, c, idx, n)

    print("\nDiscovery-phase evidence-gathering only. No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
