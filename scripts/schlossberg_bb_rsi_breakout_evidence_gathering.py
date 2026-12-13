"""Discovery-phase evidence-gathering: Boris Schlossberg (BKForex/BK Asset
Management) trading approach -- owner-requested, specifically naming his
"BFF Indicator."

**Honest provenance disclosure, read before the results below**: Schlossberg's
actual named indicators (BFF, FlowTrader, Run.Trader, BK Scalp Filter/Signal
Trader) are PROPRIETARY, invite-only TradingView Pine Scripts -- verified via
direct web research (not assumed): their listing pages explicitly withhold
source code and technical specifications ("This is an invite-only script...
fully trust its author"), and no primary-source explanation of BFF's exact
dot-generation rule was found publicly. Reconstructing "BFF" from a marketing
description ("blending breakout signals with dual moving averages") would
mean testing an invented guess wearing his name -- the same epistemic trap
already explicitly avoided for Elliott Wave earlier this session. That is
NOT done here.

What IS tested: a specific, attributed, third-party technical description of
his general trading approach (EBC Financial Group's explainer article, found
via web research): "A long is triggered when price breaks above the upper
Bollinger Band with RSI confirming strength (above 50), while a bearish
breakout setup uses the lower band and RSI below 50." This is a real,
precisely statable, objectively operationalizable rule, distinct from the
proprietary BFF indicator itself -- flagged honestly as attributed-but-
unverified (a secondary source's characterization, not a literal BFF
Pine-Script decompilation), consistent with RESEARCH_RULES.md 0.12's treatment of
any rank-6 practitioner-adjacent source (not elevated to more certainty than
it has earned).

Mechanism (0.6, independently developed -- "buy strength, sell weakness" is
pattern language, not a structural loser): Bollinger Bands are volatility-
adaptive (band width scales with recent realized volatility), so a genuine
breakout beyond the band is a statistically unusual move relative to recent
conditions, not an arbitrary fixed-distance move (distinct from Hypothesis
C's fixed 30-minute opening range). The RSI>50/<50 filter requires
confirming directional momentum agrees with the breakout, screening out
breakouts already losing momentum. Named loser: participants slow to
recognize a volatility-adjusted, momentum-confirmed breakout, who provide
the continuation liquidity as the move extends.

Distinct from already-tested Hypothesis C (fixed opening-range breakout,
falsified -- this uses volatility-adaptive Bollinger Bands, not a fixed
time-window range) and Hypothesis O (RSI(80/20) FRESH-CROSSING REVERSAL,
betting AGAINST RSI extremes -- this uses RSI>50/<50 as a CONTINUATION
directional filter, the opposite interpretation of the same indicator).

Staleness gate (0.7), stated in advance: Bollinger Band breakout + RSI
confirmation is textbook, decades-old technical analysis -- one of the most
publicly taught retail setups in existence, at least as high a staleness
prior as any candidate tested this session.

Not a pre-registered hypothesis test. Standard parameters (Bollinger 20/2,
RSI 14) used as stated, not tuned. No decision rule. Not logged against the
variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.rsi import rsi
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon

BLOCK_SIZE = 30
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
N_BOOTSTRAP = 5000
BB_PERIOD = 20
BB_STD = 2.0
RSI_PERIOD = 14


class _PM:
    def __init__(self, fill_ts, results):
        self.fill_ts = fill_ts
        self.results = results


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    c = close.to_numpy()
    idx = close.index
    n = len(close)
    print(f"  {n:,} 1-minute bars")

    print(f"\nStep 1: computing Bollinger Bands ({BB_PERIOD}, {BB_STD} std, standard default "
          "parameters, not tuned) and RSI(14)...")
    sma = close.rolling(BB_PERIOD).mean()
    std = close.rolling(BB_PERIOD).std()
    upper = (sma + BB_STD * std).to_numpy()
    lower = (sma - BB_STD * std).to_numpy()
    rsi_1m = rsi(close, period=RSI_PERIOD).to_numpy()

    print("\nStep 2: detecting fresh breakout signals (crosses beyond the band this bar, was "
          "inside it last bar -- fires once, same fresh-crossing discipline as Hypotheses L/O)...")
    above_upper = c > upper
    below_lower = c < lower
    fresh_long = above_upper & ~np.r_[False, above_upper[:-1]]
    fresh_short = below_lower & ~np.r_[False, below_lower[:-1]]

    rsi_confirms_long = rsi_1m > 50
    rsi_confirms_short = rsi_1m < 50

    long_signal = fresh_long & rsi_confirms_long
    short_signal = fresh_short & rsi_confirms_short

    valid_mask = ~(np.isnan(upper) | np.isnan(lower) | np.isnan(rsi_1m))
    long_idx = np.where(long_signal & valid_mask)[0]
    short_idx = np.where(short_signal & valid_mask)[0]
    print(f"  {len(long_idx)} long signals (upper-band breakout + RSI>50), "
          f"{len(short_idx)} short signals (lower-band breakout + RSI<50)")

    print("\nStep 3: markout from the signal bar's close (entry approximation, same disclosed "
          "convention as every other Phase 5 intraday hypothesis)...")
    pool = []
    for i in long_idx:
        entry_price = float(c[i])
        results, valid = {}, True
        for label, hz in HORIZONS.items():
            j = i + hz
            if j >= n:
                valid = False
                break
            results[label] = float(c[j] - entry_price)
        if valid:
            pool.append(_PM(idx[i], results))
    for i in short_idx:
        entry_price = float(c[i])
        results, valid = {}, True
        for label, hz in HORIZONS.items():
            j = i + hz
            if j >= n:
                valid = False
                break
            results[label] = float((c[j] - entry_price) * -1)
        if valid:
            pool.append(_PM(idx[i], results))
    print(f"  {len(pool)} markouts computed (both directions combined)")

    baseline_by_horizon = {label: float(np.mean(c[hz:] - c[:-hz])) for label, hz in HORIZONS.items()}

    print("\n=== Bollinger-Band breakout + RSI directional confirmation vs. unconditional baseline ===")
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        base = baseline_by_horizon[label]
        excess = res.point_estimate - base
        sig = res.significant_at_05 and excess >= 2.0 and res.point_estimate > 0
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.4f} "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}] p={res.p_value:.3f} "
              f"baseline={base:+.4f} excess={excess:+.4f} {'SIG' if sig else ''}")

    print("\nDiscovery-phase evidence-gathering only. No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
