# Phase 5 Pre-Registration — Hypothesis OOOOOO

**A joint (multivariate) regression combining Hypothesis XXXX's own validated predictor (VIX level) and
Hypothesis NNNNNN's own newly-validated predictor (MNQ's own overnight/Globex session realized range) —
tests whether VIX carries independent forward-volatility information for MNQ beyond what the (now
established as the single strongest) overnight-range predictor already reveals, mirroring the already-
established H_BBBBB methodology exactly, substituting the stronger predictor for the weaker one it used.**

Pre-registered 2026-08-28, before any joint-model coefficient is computed. Both individual predictors are
already independently validated (H_XXXX: VIX level → forward RTH range, SUPPORTED; H_NNNNNN: overnight
range → same-day forward RTH range, SUPPORTED) — this hypothesis is a genuinely additive question (do
both carry independent information together), not a re-test of either.

## 1. Motivation and why this is not a near-duplicate of H_BBBBB (RESEARCH_RULES.md 0.19/0.22)

H_BBBBB already tested VIX jointly with H_AAAAA's own predictor (MNQ's own **trailing (prior-day) RTH
range**) and found VIX remained significant net of it in the development block, though the relationship
attenuated toward validation (H_AAAAA's own predictor's coefficient became non-significant by the 2024
validation block, while VIX's own coefficient stayed strong — `PHASE5_HYPOTHESIS_BBBBB_RESULTS.md`, and
the follow-up `PHASE10_HYPOTHESIS_BBBBB_YEAR_BREAKDOWN.md` diagnostic traced this to a monotonic decay in
the trailing-range predictor's own coefficient already visible within the development block itself).

**This hypothesis substitutes H_NNNNNN's own overnight-range predictor for H_AAAAA's own trailing-range
predictor** — a materially stronger individual predictor (overnight range: dev r=+0.57, R²=0.323;
trailing RTH range: dev r=+0.49, R²=0.239, per H_AAAAA's own published figure) and, per H_NNNNNN's own
pre-registration, one whose year-by-year decay pattern (2020 strongest, declining but still strongly
significant through 2023) has already been separately characterized and disclosed, rather than newly
discovered here. The genuinely new question this hypothesis answers: **with the stronger of MNQ's own
two range-based predictors now established, does VIX still add anything net of it, or does overnight
range's own greater individual strength mean it now fully subsumes VIX's own contribution** — a question
H_BBBBB's own weaker trailing-range predictor could not settle either way as decisively.

## 2. Mechanism (RESEARCH_RULES.md 0.6)

Unchanged from H_XXXX and H_NNNNNN individually: VIX reflects the options market's own forward-looking,
broad-market volatility expectation; overnight range reflects MNQ's own already-realized, instrument-
specific overnight activity. Both are plausible, non-mutually-exclusive channels — a genuinely new
overnight news event could raise both simultaneously (correlated but not identical information), or one
could dominate the other. This is exactly the kind of question a joint regression, not two separate
univariate tests, is designed to answer.

## 3. Construction

Reuses `zscore` and `VIX_PATH` from `scripts/phase5_hypothesis_xxxx_vix_level_rth_range.py`, and
`build_overnight_ranges`/`build_daily_rth_range` from H_NNNNNN's own already-verified source modules
(RESEARCH_RULES.md 0.11), and the exact `run_joint_regression`/panel-construction pattern already established in
`scripts/phase5_hypothesis_bbbbb_vix_range_joint_model.py`, substituting overnight range for trailing RTH
range as the second predictor:

- **Panel**: for each day `t` with a valid VIX reading, MNQ's own overnight range for day `t` (the
  overnight session immediately preceding day `t`'s own RTH open — fully known before day `t`'s own RTH
  session begins), and MNQ's own forward RTH range on the **same day `t`** (matching H_NNNNNN's own
  same-day target, not H_BBBBB's own next-day target — since overnight range is, by construction, already
  known before day `t`'s own session starts, predicting day `t` itself, not day `t+1`, is the correct,
  non-lookahead alignment for this specific predictor, distinct from H_AAAAA's/H_BBBBB's own trailing
  predictor which necessarily looks one day back).
- Both predictors z-scored using dev-block-only mean/std (frozen, applied unchanged to validation).
- **Gate**: VIX's own coefficient must be positive and independently significant (p<0.05) net of overnight
  range, matching H_BBBBB's own exact gating convention (gating on VIX specifically, since VIX is the
  external, previously-established predictor being tested for incremental value against MNQ's own newer,
  stronger internal predictor).

## 4. Decision gates — frozen before any result is computed

**Gate 1 (dev block, 2020–2023)**: VIX's own coefficient in the joint regression must be positive and
p<0.05, net of overnight range.

**Gate 2 (validation block, 2024, genuinely blind)**: same test, applied with the dev-block-frozen
z-score parameters, on 2024's own data.

**Overall disposition**: SUPPORTED only if both gates pass. Per RESEARCH_RULES.md 0.7, no threshold or
construction will be adjusted after this pre-registration is written, regardless of outcome.

## 5. Disclosed expectation, stated honestly in advance

Given overnight range is now established as the stronger individual predictor, and given H_BBBBB's own
already-observed pattern (the weaker of two joint predictors tends to lose significance in validation
specifically, not development), a plausible, undecided expectation is that this hypothesis may show a
similar shape to H_BBBBB — VIX significant in development, potentially weaker or non-significant in
validation once competing against the now-stronger overnight-range predictor. This expectation is stated
here explicitly so that if it comes to pass, it is not read as ad hoc or newly rationalized in response to
seeing the result.

## 6. Data and script

`scripts/phase5_hypothesis_oooooo_vix_overnight_range_joint_model.py`. Trial to be logged as
`H_OOOOOO_vix_overnight_range_joint_model_mnq`. MNQ variant budget before this trial: 169 of 175 used, 6
remaining.
