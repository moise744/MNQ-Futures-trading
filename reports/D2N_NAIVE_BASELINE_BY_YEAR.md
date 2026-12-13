# D2N versus its naive baselines, by year (full 2020-2025 OHLCV history)

**2026-09-26** · `scripts/d2n_naive_baseline_by_year.py` (per-year load, as the full-history D2N script). Lesson imported from the FX macro program: every lead must beat its naive baseline. 1,416 next-day RTH sessions (entry = 10:00 minute close, exit = RTH close, gross points per contract).

| Group (defined by the PRIOR day) | n | mean pts | hit |
|---|---|---|---|
| **D2N** (close < prior VAL and CLV > 1/3) | 157 | **+38.6** | 62% |
| BELOW-lowCLV (below VAL, CLV <= 1/3: what D2N excludes) | 303 | +8.6 | 55% |
| OTHER (not below VAL) | 956 | -6.1 | 54% |
| ALL sessions (unconditional intraday drift) | 1,416 | +2.0 | - |

D2N minus ALL **+36.6 pts (p .001)**; minus BELOW-lowCLV **+30.0 (p .038)** (so the CLV filter carries information beyond 'below VAL'); minus OTHER +44.8 (p .001). D2N net of 1.5pt: **+37.1 pts (p .002)**.

By year (D2N mean; excess over that year's all-session mean): 2020 +63.5 (+60.9), 2021 +30.9 (+27.5), 2022 +20.0 (+23.5), **2023 -16.0 (-25.3)**, 2024 +61.9 (+64.7), 2025 +63.8 (+60.7). Five of six years beat the baseline; the exception is 2023 (n=21).

**Reading and caveats.** D2N is not the market's unconditional drift, not merely 'any breakdown day', and not a one-year effect. But (1) the rule was chosen from a post-hoc 2x2 decomposition of this same 2020-2025 sample, so these in-sample p-values are flattered; only the 2026 out-of-sample record (n=13, +78pt; v22.456) is genuinely fresh; (2) 2023 shows the rule can lose for a year; (3) n per year is 21-31. Classification unchanged: **PROMISING/EXPLORATORY** (now with a naive-baseline test passed). Not logged against any variant budget.

## Addendum: D2N logic on a held-out instrument and 50 years (S&P 500 daily OHLC proxy) - INCONCLUSIVE
`scripts/d2n_proxy_spx_longhistory.py`. Proxy declared before running: VAL ~ prior-day low + 0.30 x range (0.20/0.40 neighbours), weak breakdown = close below it with CLV > 1/3, target = next-day open-to-close (a stand-in for 10:00-to-close), S&P 500 cash index 1970-2026 (14,286 days; the only long OHLC series on disk; Yahoo and Stooq were blocked). Result: **no effect in any era** - D2N-proxy minus all-days: 1970-89 +0.3bp, 1990-2007 -0.9bp, 2008-19 -13.1bp (p .06), 2020-26 +1.2bp; the excluded below-low/low-CLV group is as good or better in later eras. Neighbour fractions agree. **Positive control fails:** the proxy does not reproduce a D2N-like excess even in 2020-2026, where MNQ's rule was discovered, so the coarse daily proxy cannot carry the mechanism (true VAL needs the intraday volume profile, and the 10:00 entry differs from the open). Conclusion: **inconclusive, neither support nor refutation**; it does show that any D2N-type edge is not visible in simple daily-OHLC form on the S&P 500 and may depend on MNQ-specific microstructure or on the intraday value-area construction (or be sample-specific). D2N's classification is unchanged. Not logged against any variant budget.

## Addendum: D2N economics and sizing (Stage 2/3 view, full n=170 net trade log 2020-2026 YTD)
Per contract: 26.9 trades/yr, **+$2,164/yr**, win 62.4%, worst trade -$829.50, p99 loss -$567, p95 loss -$402, max trade-level drawdown -$2,496, 30 of 72 active months losing. Return on the implied account under the project's 1%-risk convention: sized to the worst observed loss $82,950 -> **2.6%/yr**; to the p99 loss $56,720 -> 3.8%/yr; to the p95 loss $40,235 -> 5.4%/yr (max DD 3-6% of account). At a fixed small account with 1 contract: $25k -> $2,164/yr (8.7%) but the worst trade is 3.3% of the account; $50k -> 4.3%; $100k -> 2.2%. **Same shape as MNQ_CAA1: a real, cost-robust, low-drawdown edge whose absolute return per contract is small; return scales only by adding contracts (linearly with account and risk), not by improving the rule.** D2N has no stop; a fixed-point stop hurt at every level tested (v22.468), so risk is bounded only by session length and sizing. Not a sizing recommendation (Stage 3 is the owner's call). Not logged against any variant budget.
