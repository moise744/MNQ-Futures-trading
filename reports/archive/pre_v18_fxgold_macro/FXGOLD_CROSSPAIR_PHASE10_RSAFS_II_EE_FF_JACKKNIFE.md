# FX & XAU/USD Track — Cross-Pair Phase 10 — RSAFS Family (II/EE/FF) Leave-One-Out Jackknife Diagnostic

**Track:** FX & XAU/USD, scope: **cross-pair (USD/JPY, EUR/USD, GBP/USD)**. **Phase:** 10 (budget-free
diagnostic — NOT logged against the variant budget).

## Motivation

USD/JPY Hypothesis II, EUR/USD Hypothesis EE, and GBP/USD Hypothesis FF (pooled as Cross-Pair Hypothesis JJ,
Gate 2 p=0.0004 — this track's own third-strongest pooled result) all found correctly-signed validation-block
(2022-2024) correlations between RSAFS retail-sales growth and forward monthly returns, one independently
significant (EUR/USD) and two genuine near-misses (USD/JPY, GBP/USD). Extending the same leave-one-month-out
(LOO) jackknife method just applied to the CFNAI family (`FXGOLD_CROSSPAIR_PHASE10_CFNAI_JJ_KK_MM_JACKKNIFE.md`),
this diagnostic checks whether RSAFS's own pooled finding is similarly robust to single-month removal, or
driven by a handful of outlier observations — a genuinely different test than the CFNAI check, since RSAFS's
own three individual results showed more cross-pair heterogeneity (a genuine significance gradient, not a
tight three-way cluster) to begin with.

## Method

`scripts/phase10_fxgold_rsafs_ii_ee_ff_jackknife.py`. For each pair, the identical RSAFS-growth-vs-forward-
return construction already used in Hypotheses II/EE/FF, recomputed 35 times per pair (once per excluded
month) on the validation block.

## Result

| Pair | n | Full r | Full p | LOO r range | LOO r std | Sign-stable across all folds? |
|---|---|---|---|---|---|---|
| USD/JPY-II | 35 | +0.2610 | 0.1299 | [+0.1945, +0.3355] | 0.0262 | **35/35** |
| EUR/USD-EE | 35 | −0.4194 | 0.0121 | [−0.5170, −0.3608] | 0.0251 | **35/35** |
| GBP/USD-FF | 35 | −0.3062 | 0.0736 | [−0.4130, −0.2462] | 0.0273 | **35/35** |

## Interpretation — RSAFS's own pooled finding is also robust, not an outlier-driven artifact

**Every pair stays correctly signed across all 35 leave-one-out folds**, exactly matching the robustness
profile already found for the CFNAI family. The LOO ranges are tight relative to each pair's own full-sample
effect size, and no single excluded month comes close to flipping any pair's own sign. This is a genuinely
informative cross-check given RSAFS's own three individual results were less tightly clustered than CFNAI's
(a real significance gradient from EUR/USD's own clear pass to USD/JPY's own weaker near-miss, rather than a
near-identical three-way convergence) — the jackknife confirms that even the *weaker* individual results
(USD/JPY, GBP/USD) are not merely a fluke of one or two unusual months, they reflect a genuinely stable
(within-sample) correlation across the full 35-month window, for all three pairs.

**Two families now checked with this method, two robust results.** Combined with the CFNAI family's own
identical 35/35 robustness across all three pairs, this suggests that when this track's own dev-fail/
validation-pass pattern appears, the validation-block signal itself tends to be a genuinely stable feature of
that specific window (not a one-or-two-month artifact) — even though the *development*-block failure remains
the reason neither family is judged regime-general. This is a meaningfully different, and more specific,
conclusion than simply restating "2022-2024 was an unusual macro window" — it says the observed relationship
within that window is not itself fragile.

## What this does not change

Does not reopen or change USDJPY-II's, EURUSD-EE's, GBPUSD-FF's, or Cross-Pair Hypothesis JJ's own frozen
dispositions (RESEARCH_RULES.md 0.7/0.20) — a diagnostic characterizes an already-closed result, it does not reopen it.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic.
