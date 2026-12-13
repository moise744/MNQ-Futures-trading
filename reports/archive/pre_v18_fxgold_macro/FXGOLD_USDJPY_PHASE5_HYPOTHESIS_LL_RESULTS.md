# FX & XAU/USD Track — Cross-Pair Phase 5 — Hypothesis LL Results: CPI Volatility Impact, Pooled 3-Pair Stouffer Meta-Analysis

**Pre-registered as:** `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_LL_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED** per the frozen two-gate rule — but Gate 2 (validation) passes at **p=0.0000**, the strongest
single-gate pooled result this track has produced, exceeding Hypothesis T's own p=0.0108, Hypothesis DD's own
p=0.0245, and Hypothesis JJ's own p=0.0004.

## Result

| Gate | USDJPY-GG z | EURUSD-II z | GBPUSD-HH z | Combined Z | Combined p | Pass? |
|---|---|---|---|---|---|---|
| 1 (dev, signed one-tailed) | +0.0627 | −0.5429 | +0.8860 | +0.2335 | 0.4077 | **FAIL** |
| 2 (validation) | +0.9055 | +3.5401 | +3.3528 | **+4.5005** | **0.0000** | **PASS** |

Gate 1 fails — the pooled development-block evidence is essentially indistinguishable from noise (EUR/USD's
own wrong-signed dev result materially drags down USD/JPY's and GBP/USD's own weakly-supportive dev leans).
Gate 2 passes overwhelmingly — every individual pair's own validation-block z-score is positive, and EUR/USD's
(z=+3.54) and GBP/USD's (z=+3.35) own contributions are both individually strong, driving the combined
statistic to a level this track has not seen from any prior pooled test.

Per the frozen two-gate rule, Gate 2's own strength does not rescue Gate 1's failure — overall **NOT
SUPPORTED**, disclosed exactly as specified, not reinterpreted after the fact (RESEARCH_RULES.md 0.7).

## Interpretation

**The strongest pooled validation-block signal this track has produced, and the cleanest evidence yet that
this specific effect is concentrated in the 2022-2024 window rather than being a stable, always-on
relationship.** Unlike Hypotheses T and DD (where all three pairs' own individual dev-block results at least
leaned in the predicted direction, if weakly), this family's own pooled dev-block failure is driven by a
genuine directional disagreement (EUR/USD's own dev result was wrong-signed, not merely weak) — a materially
different, more clear-cut "this doesn't hold historically but has emerged strongly and specifically recently"
shape than the DD/JJ families' own more ambiguous dev-block near-misses.

**A plausible, undecided explanation, consistent with — but not established by — this session's own already-
disclosed observations**: 2022-2024 was a period of historically aggressive, closely-watched central-bank
tightening across the Fed, ECB, and BoE simultaneously, plausibly making a single inflation print's own
discount-rate-channel implications unusually salient for FX markets broadly during exactly this window, in a
way that a calmer historical baseline (2008-2021, which includes long stretches of near-zero rates and muted
inflation) would not replicate. Not tested directly here (RESEARCH_RULES.md 0.7) — offered as a hypothesis-generating
observation, consistent with this track's own repeated finding elsewhere (the already-confirmed 2020 dollar-
momentum convergence, the various dev-fail/validation-pass patterns throughout the yield and calendar families)
that specific historical windows can carry disproportionate, concentrated signal.

## Standing caveat, restated

The same Stouffer independence-assumption caveat already disclosed for Hypotheses T/DD/JJ applies here: the
three pairs share a common CPI-release calendar and a common global dollar-strength driver, so they are not
fully independent samples — the pooled p-value should be read as suggestive of a genuine cross-pair pattern,
not as a rigorously independent combined test. Does not reopen or change USDJPY-GG's, EURUSD-II's, or
GBPUSD-HH's own individually frozen dispositions (RESEARCH_RULES.md 0.7/0.20) — new, additional cross-pair evidence,
distinct from the individual claims.

## Variant budget

`FXGOLD_CROSSPAIR_LL_cpi_pooled_stouffer`, trial_id 38, phase 5, logged to USD/JPY's own ledger per this
track's established convention (0.24 pt.8 — a single trial logged to one ledger, not a merge). **USD/JPY
variant budget: 38 of 40 used, 2 remaining.**
