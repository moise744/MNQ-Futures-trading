# FX & XAU/USD Track — Cross-Pair Hypothesis DD Results: DFII10 Real Yield, Pooled 3-Pair Stouffer Meta-Analysis

**Track:** FX & XAU/USD, ledger: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_DD_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED per the frozen two-gate rule** — but Gate 2 (validation) actually PASSES on its own, a genuinely notable finding not rescued by the pre-registered rule, disclosed plainly rather than either overclaimed or buried

## Gate 1 — Development block, pooled

| Pair | p (two-sided) | n | z |
|---|---|---|---|
| USD/JPY-CC | 0.3276 | 3,338 | +0.4466 |
| EUR/USD-AA | 0.1076 | 3,344 | +1.2394 |
| GBP/USD-AA | 0.5024 | 3,325 | −0.0060 |

**Combined: Z=+0.9709, p=0.1658.**

**Gate 1 FAILS.**

## Gate 2 — Validation block, pooled (reported regardless of Gate 1 for transparency)

| Pair | p (two-sided) | n | z |
|---|---|---|---|
| USD/JPY-CC | 0.1472 | 715 | +1.0485 |
| EUR/USD-AA | 0.1136 | 715 | +1.2076 |
| GBP/USD-AA | 0.1244 | 709 | +1.1533 |

**Combined: Z=+1.9684, p=0.0245 — clears α=0.05.**

**Gate 2 PASSES on its own terms — but per the pre-registered rule, a later gate passing does not rescue an
earlier gate's failure. Overall: NOT SUPPORTED.**

## Interpretation

**A genuinely striking result, disclosed exactly as the frozen rule dictates rather than reinterpreted after
the fact (RESEARCH_RULES.md 0.7/0.20).** The three individually-underpowered validation-block near-misses (each pair's
own p between 0.11 and 0.15) combine, via Stouffer's method, to a pooled result that clears this project's own
α=0.05 significance bar — direct confirmation that the 6-of-6 directional consistency GBP/USD-AA's own results
already flagged as notable is not merely a coincidental alignment of noise: taken together, the three pairs'
own validation-block evidence for a real-yield effect is genuinely stronger than any one pair alone could show.

**This does not, however, make the hypothesis SUPPORTED.** The pre-registered decision rule requires Gate 1 to
pass before Gate 2 is decisive — exactly the same discipline this project has applied consistently throughout
(e.g., Hypotheses A, D, W all showed a validation-block pass that did not rescue a Gate 1 failure). Applying
that same discipline here, without exception, this hypothesis is **NOT SUPPORTED**.

**A plausible, disclosed but unproven reading**: this is a genuinely different failure shape from most of this
track's own dev-fail/validation-pass cases, which were usually traceable specifically to USD/JPY's own already-
confirmed 2022-2024 statistical-outlier regime (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`).
Here, the validation-block strength emerges from genuine convergence across all three pairs, not one pair's own
anomalous behavior dominating a pooled statistic — a real yield effect may plausibly have been more detectable
during the 2022-2024 aggressive-rate-hiking-cycle period specifically (when real yields themselves moved with
unusual magnitude and persistence) than during the calmer, more regime-mixed 2008-2021 development window. This
is a speculative, hypothesis-generating reading, not established by this meta-analysis alone.

**Correction, added after further reflection**: this report originally named "a fresh hypothesis using
2022-2024 as its own primary window" as the well-motivated next step to test the regime-concentration reading
directly. **On reconsideration, that specific follow-up is not actually viable and is withdrawn as stated.**
2022-2024 has already been directly examined three times in this exact family (as the validation block for
USD/JPY-CC, EUR/USD-AA, and GBP/USD-AA) — the correlations and the pooled Stouffer result on that window are
already known. Re-testing on that same window now, having already seen those numbers, would be precisely the
kind of after-the-fact re-specification RESEARCH_RULES.md 0.7 exists to prevent, not a genuinely blind test. The only
ways to test the regime-concentration reading without this problem would be (a) a materially different
predictor/window combination that has not already been examined, or (b) this track's own reserved 2025-present
holdout — a decision with its own stakes (RESEARCH_RULES.md 0.8) not to be made unilaterally as a casual follow-up.
Neither is pursued here; the regime-concentration reading in the paragraph above remains a disclosed,
speculative interpretation of an already-closed result, not a claim with a clear, immediately actionable next
test.

**Does not reopen or change any of the three underlying per-pair hypotheses' own frozen NOT SUPPORTED
dispositions** (RESEARCH_RULES.md 0.7/0.20) — this is new, additional cross-pair evidence, distinct from the individual
claims, exactly as Hypothesis T's own precedent established. The same disclosed methodological limitation
already stated in the pre-registration applies: Stouffer's method assumes independent samples, and the three
pairs share substantially overlapping calendar dates and a common USD-denominated pricing factor (per this
session's own OLS-decomposition findings) — the true effective sample size is smaller than the nominal
three-pair weighting implies, so this result should be read as suggestive, not a rigorously independent
combined test.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=30`. **USD/JPY variant budget: 30 of 40 used, 10
remaining.**
