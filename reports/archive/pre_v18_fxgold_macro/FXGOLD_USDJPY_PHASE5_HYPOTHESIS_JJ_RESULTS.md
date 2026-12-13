# FX & XAU/USD Track — Cross-Pair Phase 5 — Hypothesis JJ Results: RSAFS Retail Sales, Pooled 3-Pair Stouffer Meta-Analysis

**Track:** FX & XAU/USD, cross-pair, logged against USD/JPY's own ledger. **Phase:** 5. Tested exactly as
pre-registered in `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_JJ_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED per the frozen two-gate rule — Gate 1 (dev, pooled) FAILS decisively; Gate 2 (validation, pooled) PASSES decisively, the strongest single validation-block pooled result this track has produced**

## Gate 1 — Development block, pooled

Using each input's own properly signed one-tailed p-value (§1 of the pre-registration — not the T/DD shortcut,
since two of the three dev-block inputs were wrong-signed):

| Pair | p (two-sided) | Correctly signed? | p (one-tailed, signed) | z | weight (√n) |
|---|---|---|---|---|---|
| USDJPY-II | 0.6308 | Yes | 0.3154 | +0.4806 | 12.9228 |
| EURUSD-EE | 0.2966 | **No** | 0.8517 | −1.0438 | 12.9228 |
| GBPUSD-FF | 0.0975 | **No** | 0.9513 | −1.6571 | 12.9228 |

**Z_combined = −1.2819, p_combined = 0.9001.**

**Gate 1 FAILS decisively** — the pooled development-block evidence points, if anything, in the *wrong*
direction overall, consistent with two of the three pairs' own individual dev-block results being wrong-signed.

## Gate 2 — Validation block, pooled

| Pair | p (two-sided) | Correctly signed? | p (one-tailed, signed) | z | weight (√n) |
|---|---|---|---|---|---|
| USDJPY-II | 0.1299 | Yes | 0.0649 | +1.5145 | 5.9161 |
| EURUSD-EE | 0.0121 | Yes | 0.0060 | +2.5092 | 5.9161 |
| GBPUSD-FF | 0.0736 | Yes | 0.0368 | +1.7891 | 5.9161 |

**Z_combined = +3.3560, p_combined = 0.0004.**

**Gate 2 PASSES decisively on its own terms** — the strongest single-gate pooled result this track has
produced, materially stronger than either of this track's own prior pooled-meta-analysis precedents (Hypothesis
T's own validation pass, p=0.0108; Hypothesis DD's own validation pass, p=0.0245).

**Per the frozen two-gate rule, Gate 2's own strength does not rescue Gate 1's own decisive failure — overall:
NOT SUPPORTED**, disclosed exactly as specified, not softened or reinterpreted despite how strong this
individual gate result is (RESEARCH_RULES.md 0.7, matching the exact discipline already applied to Hypotheses T and DD).

## Interpretation

**The combined validation-block evidence across all three major USD pairs is genuinely the strongest cross-pair
signal this track has found to date** — every individual pair's own validation correlation was correctly
signed, one independently significant on its own (EUR/USD, p=0.0121), and the pooled combination clears
p<0.001. This is a materially more consistent and more decisive pattern than either the FOMC decision-vs-
minutes family (Hypothesis T) or the DFII10 real-yield family (Hypothesis DD) produced at the pooled level.

**But the development-block picture is the opposite of encouraging** — two of the three pairs were actively
wrong-signed there, and the pooled Gate 1 result (p=0.9001) is about as decisive a rejection as this track's
own two-gate framework can produce. Read together, the honest interpretation is that whatever relationship
RSAFS's own retail-sales growth has with these three pairs' own forward returns is **not stable across the
full 2008-2021 development period** — it may be a genuinely real but regime-specific (2022-2024-concentrated)
relationship, or it may be an artifact of the 2022-2024 window's own already-independently-confirmed
statistical anomalousness (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`) coincidentally
producing a consistent-looking pattern across three correlated USD pairs during one unusual multi-year window.
Both explanations remain live and undecided by this hypothesis alone.

**Not chased into a further hypothesis this round** (RESEARCH_RULES.md 0.7) — a genuinely fresh, independently pre-
registered test using a longer or different development window, or the still-reserved 2025-present holdout
(not to be spent casually), are both named as legitimate but not-yet-pursued future candidates. This hypothesis
does not reopen or change any of USDJPY-II's, EURUSD-EE's, or GBPUSD-FF's own individually frozen dispositions
(RESEARCH_RULES.md 0.7/0.20) — new, additional cross-pair evidence, distinct from each individual claim.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py` (per the T/DD convention — a single trial logged to one
ledger, never pooled per RESEARCH_RULES.md 0.24 pt.8), `trial_id=35`. **USD/JPY variant budget: 35 of 40 used, 5
remaining.**
