"""Discovery-phase evidence-gathering: Amihud (2002) illiquidity premium --
a genuinely distinct microstructure quantity from the already-tested (and
falsified, after a lookahead-bug correction) Corwin-Schultz spread. CS-
spread estimates bid-ask spread from consecutive bars' high-low ranges;
Amihud illiquidity estimates PRICE IMPACT PER UNIT OF DOLLAR VOLUME
(|return| / dollar volume) -- a different, and arguably more directly
Kyle's-lambda-like, microstructure measure. One of the single most-cited
liquidity papers in finance (Amihud 2002, Journal of Financial Markets).
Surfaced from evaluating a 2025 ML paper on market-trough prediction
(EXTERNAL_ACADEMIC_EVALUATION_MARKET_TROUGH_ML_2025.md), where Amihud
illiquidity trend volatility was one of very few features computable
without options data -- tested here in ITS OWN, clean, standalone
construction (not an attempt to replicate that paper's full ensemble).

Mechanism (Amihud's own): elevated illiquidity (large price moves
achieved on comparatively little volume) reflects a market where prices
are more sensitive to order flow -- a liquidity-risk premium should
compensate participants willing to trade through it. Named loser:
participants who trade size in an illiquid regime without demanding
compensation for the elevated price-impact risk; liquidity providers who
step in during genuinely elevated illiquidity are the counterparty
earning that premium.

Data: MNQ's own already-owned 1-minute OHLCV, resampled daily. Zero new
data cost. Built causally from the start -- learned directly from the
CS-spread lookahead-bug catch earlier this session (verify what each
feature's own index actually depends on before treating it as a live
signal). Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the
variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, block_bootstrap_correlation

HORIZONS = {"1d": 1, "5d": 5, "20d": 20}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023), resampling to daily...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last", "volume": "sum"}).dropna()

    daily["ret_pct"] = daily["close"].pct_change().abs()
    # Amihud illiquidity: |daily return| / total volume that day (a standard, unscaled proxy -- dollar
    # volume would need a price*volume product, but volume alone is a defensible, simpler variant here
    # since MNQ's own point value is constant, so volume tracks dollar volume proportionally).
    daily["amihud"] = (daily["ret_pct"] / daily["volume"]) * 1e9  # scaled for readability
    # CAUSAL: only yesterday's already-fully-observed illiquidity is used to condition today's forward return.
    daily["amihud_causal"] = daily["amihud"].shift(1)
    daily = daily.dropna(subset=["amihud_causal"])
    print(f"  {len(daily)} days with a valid, causal Amihud illiquidity measure\n")
    print(f"Amihud illiquidity distribution:\n{daily['amihud_causal'].describe().round(4).to_string()}")

    closes = daily["close"].to_numpy()
    for label, h in HORIZONS.items():
        daily[f"fwd_ret_{label}"] = np.r_[closes[h:] - closes[:-h], [np.nan] * h]

    print("\n=== Check 1: does elevated illiquidity predict a subsequent illiquidity-premium "
          "(positive forward return, compensation for trading through it)? ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = daily.dropna(subset=[col, "amihud_causal"])
        res = block_bootstrap_correlation(sub["amihud_causal"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: extreme illiquidity days only (top decile) -- should show the STRONGEST "
          "premium if the mechanism is real ===")
    q90 = daily["amihud_causal"].quantile(0.90)
    extreme = daily[daily["amihud_causal"] >= q90].dropna(subset=["fwd_ret_5d"])
    res_extreme = block_bootstrap_mean(extreme["fwd_ret_5d"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    baseline = daily.dropna(subset=["fwd_ret_5d"])["fwd_ret_5d"].mean()
    print(f"  n={len(extreme)}, mean fwd 5d ret={res_extreme.point_estimate:+.2f} (baseline={baseline:+.2f}), "
          f"p={res_extreme.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 5d horizon ===")
    daily2 = daily.dropna(subset=["fwd_ret_5d", "amihud_causal"]).copy()
    daily2["year"] = daily2.index.year
    for yr in sorted(daily2["year"].unique()):
        sub = daily2[daily2["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["amihud_causal"], sub["fwd_ret_5d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
