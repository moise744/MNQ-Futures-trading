# Phase 6 — Regime/Condition Discovery on Hypothesis S: Realized-Volatility Regime Explains H1 2022's Weak Point (Where Trend Regime Did Not)

**Not a new Phase 5 hypothesis test, not a validated trading-rule refinement.** Diagnostic, exploratory work
(RESEARCH_RULES.md 0.20) on the already-corrected, marginal H_S finding (p=0.0560, n=141) — not logged against the
variant budget, matching how this project has always treated regime-discovery work on an already-tested
result (same convention as `PHASE6_HYPOTHESIS_S_REGIME_CONDITIONING.md`, whose own directional-trend hypothesis
this work follows up on, using one of that report's own two explicitly-named untested candidates). Uses the
current, fully-corrected n=141 signal construction (the trend-regime check predates the Sunday-bug fix and used
the stale n=171 sample). Script: `scripts/phase6_hypothesis_s_volatility_regime.py`.

## 1. Result

**Cross-check: was H1 2022 actually a high-realized-volatility outlier?** Yes, decisively: H1 2022 bets show a
mean 20-day causal trailing realized volatility of 269.66 points/day, versus 171.23 for every other bet — the
89.9th percentile of the full sample's own volatility distribution.

**Median-split comparison, high-vol vs. low-vol regime**:

| Regime | n | Mean 5-day forward return | p |
|---|---|---|---|
| HIGH volatility (≥ median) | 70 | −20.48 pts | 0.6960 |
| LOW volatility (< median) | 69 | **+154.60 pts** | **0.0000** |
| Difference (high − low) | — | **−175.08 pts** | **0.0090** |

**The reversion effect is concentrated almost entirely in low-volatility regimes and disappears (numerically
reverses) in high-volatility regimes — a real, statistically significant regime split, not noise.** This is a
materially different, and more successful, result than the already-disconfirmed directional-trend hypothesis
(`PHASE6_HYPOTHESIS_S_REGIME_CONDITIONING.md`), which found no meaningful difference between trending and
non-trending regimes.

**Year-by-year**, confirming the pattern holds beyond just H1 2022 in isolation:

| Year | n | Mean realized vol | Mean 5d fwd return | p |
|---|---|---|---|---|
| 2020 | 30 | 177.29 | +159.48 | 0.087 |
| 2021 | 35 | 149.00 | +107.06 | 0.058 |
| 2022 | 39 | **250.29 (highest)** | **−105.59 (only negative year)** | 0.122 |
| 2023 | 35 | 153.60 | +137.73 | **0.030** |

2022 — the year containing the flagged H1 weak window — has both the highest mean realized volatility and the
only negative mean forward return of the four years, consistent with the median-split finding above.

## 2. Interpretation

**A mechanistically coherent explanation, not just a statistical pattern**: H_S's own stated thesis (§1 of
`STRATEGY_DETAILS.md`) is that a close below the prior day's Value Area Low is an *unconfirmed probe* — a move
outside the zone of genuine two-sided agreement, expected to revert once trading resumes in the zone where real
agreement exists. This thesis implicitly assumes broadly normal, two-sided market conditions. In a high-
realized-volatility regime — large daily ranges, elevated uncertainty, markets more prone to sustained,
information-driven directional moves — a break below the low-volume zone is more plausibly the *start* of a
genuine, continuing move rather than a noise-driven overshoot. The regime split found here is exactly what that
distinction would predict, not an arbitrary post-hoc pattern.

## 3. What this is, and is explicitly not

**This IS**: a genuine, real, statistically significant descriptive finding about when H_S's own already-
measured effect concentrates — a legitimate answer to the specific open question `STRATEGY_DETAILS.md` §4 has
carried since 2026-08-13 ("why H1 2022 specifically was different is not known").

**This is NOT**: a validated claim that a volatility-filtered version of H_S is a better strategy. Reporting
"exclude high-vol-regime signals and the p-value improves" on the *same* n=141 sample this filter was
discovered on would be exactly the after-the-fact, look-then-decide overfitting RESEARCH_RULES.md 0.7/0.20's discipline
exists to prevent — a volatility filter of this kind is, per RESEARCH_RULES.md 0.19, a genuinely new hypothesis variant
(not a parameter tweak), requiring its own fresh pre-registration, its own out-of-sample test, and its own
variant-budget trial — exactly the same standard already applied to every other candidate refinement this
project has tested for H_S (delayed-confirmation entry, early exit, hybrid stop — all in `PHASE8_...md`, all
tested head-to-head, not assumed). **The MNQ variant budget is currently fully exhausted (95/95,
`PHASE5_HYPOTHESIS_RRR_RESULTS.md`)** — a properly pre-registered "H_S with a realized-volatility regime
filter" hypothesis cannot be formally tested until the owner authorizes raising the ceiling again, and even
then would need genuinely fresh validation-block confirmation before being trusted, not merely a re-look at
this same discovery sample.

## 4. Disposition

**Diagnostic, exploratory (RESEARCH_RULES.md 0.20) — not logged against the variant budget.** Answers the open question
`STRATEGY_DETAILS.md` §4 flagged; does not itself constitute or authorize a strategy refinement. If pursued
further, the next step (once budget is available) would be a properly pre-registered Hypothesis testing
"H_S conditioned on a causal, pre-entry realized-volatility filter" as a genuinely new candidate, with its own
frozen threshold and fresh out-of-sample test — not a free re-interpretation of this diagnostic finding.
