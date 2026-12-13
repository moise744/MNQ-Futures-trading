# Phase 5 Pre-Registration — Hypothesis QQQQQQ

**A 3-way joint (multivariate) regression combining VIX level (H_XXXX), MNQ's own overnight/Globex range
(H_NNNNNN), and MNQ's own overnight/Globex volume (H_PPPPPP) — tests whether all three predictors carry
genuinely independent forward-volatility information together, completing this project's own volatility-
forecasting research question before it is set aside.**

Pre-registered 2026-08-28, before any 3-way coefficient is examined on the validation block. All three
individual predictors, and two of the three possible pairwise combinations (VIX+overnight-range in
H_OOOOOO; overnight-range+overnight-volume checked during H_PPPPPP's own Discovery pass), are already
independently validated or checked. This hypothesis is the natural completion — does the third
combination (all three together) hold, or does adding the third predictor destabilize the model via
collinearity.

## 1. Motivation and why this is not a near-duplicate of H_OOOOOO (RESEARCH_RULES.md 0.19/0.22)

H_OOOOOO already tested VIX + overnight range (2-way) and found both significant in every year. This
hypothesis adds the third already-validated predictor, overnight volume (H_PPPPPP), to the same model.
Genuinely distinct question: with three plausibly correlated but individually-validated predictors now
combined, does each retain independent explanatory power, or does the model become unstable (e.g., one
predictor's own coefficient losing significance, or an implausible sign flip) once collinearity has three
pairwise sources rather than one. **Checked directly before pre-registering**: pairwise correlations among
the three predictors are moderate (overnight_range vs. overnight_volume r=0.665, overnight_range vs. VIX
r=0.569, overnight_volume vs. VIX r=0.317 — notably lower, meaning volume and VIX are the most
independent pair) — a Discovery-phase 3-way OLS regression found all three predictors independently
significant (p<0.001 each), with R²=0.408 exceeding H_OOOOOO's own best 2-way R² (0.346).

## 2. Mechanism (RESEARCH_RULES.md 0.6)

Unchanged from the three individual hypotheses: VIX reflects broad-market forward-looking implied
volatility; overnight range reflects MNQ's own already-realized overnight price movement; overnight
volume reflects genuine overnight participation/engagement intensity, distinct from range alone (a thin
market can show a wide range on light volume; a heavy-volume night can show a tighter range if flow is
balanced). All three are plausible, non-mutually-exclusive, partially-independent channels.

## 3. Construction

Mirrors H_OOOOOO's own exact methodology, extended to three predictors: VIX close, MNQ's own overnight
range, and MNQ's own overnight volume, each z-scored using dev-block-only mean/std (frozen, applied
unchanged to validation), regressed jointly against the SAME day's own forward RTH range (same-day
alignment, since all three predictors are fully known before day t's own RTH session opens).

**Gate**: since this hypothesis's own specific question is whether ALL THREE predictors remain
independently useful together (not merely whether one named predictor, e.g. VIX, survives), the gate
requires ALL THREE coefficients to be positive and independently significant (p<0.05) in the same model —
a stricter, disclosed bar than any of the three prior individual/pairwise hypotheses used.

## 4. Decision gates — frozen before any result is computed

**Gate 1 (dev block, 2020–2023)**: all three of VIX's, overnight-range's, and overnight-volume's own
coefficients must be positive and p<0.05, simultaneously, in the 3-way joint regression.

**Gate 2 (validation block, 2024, genuinely blind)**: the identical requirement, applied with the dev-
block-frozen z-score parameters, on 2024's own data.

**Overall disposition**: SUPPORTED only if both gates pass in full (all three predictors, both blocks).
Per RESEARCH_RULES.md 0.7, no threshold or construction will be adjusted after this pre-registration is written,
regardless of outcome — if even one of the three predictors fails to clear the bar in either block, this
hypothesis is NOT SUPPORTED as a whole, even though the other two may individually remain valid per their
own already-closed hypotheses.

## 5. Disclosed context, stated honestly in advance

This is explicitly the LAST planned trial in this project's own overnight-session/volatility-forecasting
research thread before it is set aside (per this project's own disclosed conclusion that further Stage 2
sizing-engineering attempts using this family have shown diminishing returns, RESEARCH_RULES.md 0.21) — not chosen
merely to fill remaining budget, but because it is the one natural, well-motivated question this specific
family leaves genuinely open: do all three of its own strongest predictors survive together, or does one
give way to the others once combined.

## 6. Data and script

`scripts/phase5_hypothesis_qqqqqq_vix_overnight_range_volume_joint_model.py`, reusing all three
predictors' own already-verified construction helpers unchanged (RESEARCH_RULES.md 0.11). Trial to be logged as
`H_QQQQQQ_vix_overnight_range_volume_joint_model_mnq`. MNQ variant budget before this trial: 171 of 175
used, 4 remaining.
