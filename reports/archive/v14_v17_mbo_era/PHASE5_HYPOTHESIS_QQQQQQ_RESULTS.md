# Phase 5 Results — Hypothesis QQQQQQ (3-way joint VIX + overnight-range + overnight-volume model)

**Disposition: NOT SUPPORTED — Gate 1 (development block) PASSES cleanly with all three predictors
independently significant, but Gate 2 (validation) FAILS: overnight range's own coefficient collapses to
essentially exactly zero once both VIX and overnight volume are already in the model, a genuinely
informative negative result, not a wasted trial.**

## Result table

| Gate | VIX coef | VIX p | Overnight-range coef | Range p | Overnight-volume coef | Volume p | R² | n |
|---|---|---|---|---|---|---|---|---|
| 1 (dev 2020-2023) | +25.5654 | 0.0000 | +26.1594 | 0.0000 | +39.2992 | 0.0000 | 0.4080 | 1,017 |
| 2 (validation 2024, blind) | +118.9825 | 0.0000 | **−0.7589** | **0.9420** | +37.3754 | 0.0017 | 0.3838 | 259 |

**Overall: NOT SUPPORTED** (all-three-coefficients requirement fails at Gate 2 — overnight range's own
coefficient is both wrong-signed and completely non-significant in validation).

## Interpretation

**Gate 1 confirms all three predictors carry genuinely independent information together on the
development block** — the 3-way model's own R² (0.408) exceeds even H_OOOOOO's own already-strong 2-way
R² (0.346), and every coefficient is positive and decisively significant (p=0.0000 for all three).

**Gate 2 reveals something genuinely new, not previously visible in either 2-way model checked
separately**: once VIX AND overnight volume are BOTH already in the model, overnight range's own
independent contribution vanishes entirely in the validation block (coef=−0.7589, p=0.9420 — not merely
weaker, essentially exactly zero and wrong-signed). This did **not** happen in H_OOOOOO's own 2-way model
(VIX + overnight range alone), where overnight range stayed comfortably significant in validation
(p=0.0002). The most parsimonious explanation, offered as a plausible interpretation rather than an
established fact: overnight range and overnight volume are meaningfully correlated (r=0.665, per
H_PPPPPP's own pre-registration), and in the validation period specifically, whatever explanatory power
overnight range contributed in the 2-way model may be substantially explained by its own correlation with
overnight volume — once volume is directly present in the model, range's own marginal contribution (net
of both VIX and volume) disappears. **This does not mean overnight range is a spurious predictor** — its
own already-closed H_NNNNNN and H_OOOOOO dispositions are entirely unaffected (RESEARCH_RULES.md 0.7/0.20, this
trial does not reopen either) — it means that, once a genuinely stronger, less-collinear volume predictor
is also available, range's own incremental value specifically in the presence of both other predictors is
not confirmed on this validation sample.

**VIX and overnight volume, by contrast, both remain robustly significant in both blocks throughout the
3-way model** — the pair least correlated with each other (r=0.317, per this hypothesis's own pre-
registration) appears to be the most stable combination this project's entire volatility-forecasting
research thread has produced.

## What this completes

This was explicitly the planned final trial in this project's own overnight-session/volatility-
forecasting research thread (stated in advance in the pre-registration) — not because the underlying
predictors are doubted, but because further Stage 2 engineering attempts using this family have already
shown diminishing returns (RESEARCH_RULES.md 0.21). The honest, complete picture this thread now leaves: VIX,
overnight range, and overnight volume are each individually strong, validated raw-edge predictors of
MNQ's own forward RTH range (H_XXXX, H_NNNNNN, H_PPPPPP, respectively); VIX+overnight-range (H_OOOOOO) and
range+volume (checked at Discovery for H_PPPPPP) both hold up as genuinely incremental 2-way pairs; but
the full 3-way combination reveals that VIX+volume, not VIX+range or all three together, may be this
project's own most robust joint construction — a natural, distinct future candidate (a VIX+overnight-
volume-only 2-way model, explicitly never yet tested on its own) is named here, not pursued in this same
trial.

## What does not change

Neither H_XXXX's, H_NNNNNN's, H_OOOOOO's, nor H_PPPPPP's own frozen dispositions are affected — this is a
new, additive 3-way question, not a reopening of any of them (RESEARCH_RULES.md 0.7/0.22).

## MNQ variant budget

Logged as trial `H_QQQQQQ_vix_overnight_range_volume_joint_model_mnq` (trial_id 177) in
`reports/variant_budget_log.jsonl`. **MNQ variant budget: 172 of 175 used, 3 remaining.**
