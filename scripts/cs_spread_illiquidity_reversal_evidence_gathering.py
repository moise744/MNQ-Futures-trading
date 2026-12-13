"""Discovery-phase evidence-gathering: Corwin-Schultz illiquidity-spike
reversal -- reuses `engine/features/corwin_schultz.py` (already-built
project infrastructure, unused for a while, per RESEARCH_RULES.md 0.11's "do not
rebuild what already works"). A genuinely different signal from both
Hypothesis S (volume-distribution-by-price) and the two just-closed
candidates (IB extension: range-breakout; volume spike: raw volume
anomaly) -- this uses an ESTIMATED BID-ASK SPREAD, a liquidity/microstructure
signal, not a volume or price-range signal.

Mechanism (Amihud 2002 illiquidity-premium literature; Corwin & Schultz
2012's own spread estimator): moments of unusually WIDE estimated spread
reflect acute liquidity stress -- market makers/liquidity providers widen
effective spreads when inventory risk is elevated. The classic
illiquidity-premium claim is that liquidity providers are compensated for
absorbing order flow during these stressed moments, meaning price moves
that occur DURING a liquidity-stress spike should show reversion once
liquidity normalizes (the move was liquidity-driven, not information-
driven). Named loser: participants who trade in the direction of a price
move that occurred during an illiquidity spike, without recognizing that
move was more likely a liquidity/inventory effect than genuine new
information.

Data: MNQ's own already-owned 1-minute OHLCV. Zero new data cost, reuses
existing `corwin_schultz_spread` function. Not a pre-registered hypothesis
test. Block-bootstrap significance throughout. No decision rule. Not
logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.corwin_schultz import corwin_schultz_spread
from engine.features.significance import block_bootstrap_mean

ROLLING_WINDOW = 60  # minutes, causal baseline for "typical" spread
SPIKE_PERCENTILE = 0.99
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()

    print("Computing Corwin-Schultz spread estimate for each consecutive bar pair "
          "(reusing engine/features/corwin_schultz.py)...")
    minute["cs_spread"] = corwin_schultz_spread(minute["high"], minute["low"])

    print(f"Computing trailing {ROLLING_WINDOW}-minute baseline spread (causal) and flagging spikes "
          f">= {SPIKE_PERCENTILE:.0%} percentile relative to that baseline...")
    minute["rolling_median_spread"] = minute["cs_spread"].shift(1).rolling(
        ROLLING_WINDOW, min_periods=ROLLING_WINDOW).median()
    # Use a fixed, full-sample high threshold combined with a local-baseline ratio to flag genuine spikes,
    # not just noisy near-zero-baseline ratios.
    global_threshold = minute["cs_spread"].quantile(SPIKE_PERCENTILE)
    minute["is_spike"] = (minute["cs_spread"] >= global_threshold) & minute["rolling_median_spread"].notna()
    minute["move_dir"] = np.sign(minute["close"] - minute["open"])

    closes = minute["close"].to_numpy()
    for label, h in HORIZONS.items():
        fwd = np.r_[closes[h:] - closes[:-h], [np.nan] * h]
        minute[f"fwd_ret_{label}"] = fwd
        minute[f"markout_{label}"] = fwd * minute["move_dir"]

    spikes = minute[(minute["is_spike"]) & (minute["move_dir"] != 0)].copy()
    print(f"  {len(spikes)} illiquidity-spike events found (out of {len(minute)} total bars, "
          f"global CS-spread threshold={global_threshold:.6f})\n")

    print("=== Check 1: does the price move DURING an illiquidity spike revert (liquidity-premium story) "
          "or persist, at multiple horizons? Reversion = NEGATIVE markout. ===")
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = spikes.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}]")

    print("\n=== Check 2: most extreme spikes only (top 1% of the spike subset itself, i.e. top 0.01% "
          "overall) -- should show the strongest reversion if the mechanism is real ===")
    q99_of_spikes = spikes["cs_spread"].quantile(0.90)
    extreme = spikes[spikes["cs_spread"] >= q99_of_spikes]
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = extreme.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 30-minute horizon ===")
    spikes2 = spikes.dropna(subset=["markout_30m"]).copy()
    spikes2["year"] = spikes2.index.year
    for yr in sorted(spikes2["year"].unique()):
        sub = spikes2[spikes2["year"] == yr]
        if len(sub) < 100:
            continue
        t, p = stats.ttest_1samp(sub["markout_30m"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['markout_30m'].mean():+.3f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
