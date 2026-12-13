# Phase 5 — Hypothesis WWWWW Results: Prior-Day Close-vs-Own-VWAP Predicting Next-Day Direction

**Result: NOT SUPPORTED — a strong, well-powered dev-block mean-reversion signal reversed sign on genuinely
blind validation data.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_WWWWW_PREREGISTRATION.md`; no threshold, window, or definition was adjusted after
seeing the validation-block result. Full script:
`scripts/phase5_hypothesis_wwwww_prior_day_vwap_close_direction_mnq.py`.

## 1. What was tested

Whether the prior trading day's own RTH close, relative to that same day's own RTH-only volume-weighted
average price, predicts the NEXT trading day's own RTH net move — a mean-reversion claim (a Discovery-phase
honest reversal of the original, continuation-framed hypothesis; see the pre-registration's own §1).

## 2. Result

| Gate | n | r | p (r<0 required) |
|---|---|---|---|
| **Gate 1 (dev, already examined during Discovery)** | 1,030 | **−0.0897** | **0.0039** — PASS |
| **Gate 2 (validation, genuinely blind)** | 258 | **+0.0818** | 0.1904 — FAIL |

**Gate 1 passed cleanly, as already known** — a genuinely strong result by this project's own standards
(n=1,030, p=0.0039), and shown in the pre-registration's own §2 to dominate the raw AR(1) daily-return
autocorrelation baseline in a joint regression (this project's own first check of whether this construction was
merely a disguised version of a simpler, already-implicit "yesterday went up, expect reversion" pattern — it
was not).

**Gate 2 is decisively wrong-signed, not merely weaker.** The correlation did not just lose significance —
it flipped sign entirely (r=+0.0818, positive, the opposite of the predicted mean-reversion direction), on a
well-powered validation sample (n=258, close to a full year of trading days).

## 3. Interpretation

**Overall NOT SUPPORTED per the frozen two-gate rule.** This is the second construction this session (after
Hypothesis VVVVV, a weaker dev-block near-miss that also reversed sign on validation) to show this specific
failure shape — a real, statistically strong 2020-2023 pattern that does not merely fail to replicate but
actively points the opposite direction in 2024. Two honest, undecided readings, neither established by this
single test:

- The dev-block relationship, though statistically strong and shown to dominate a simpler AR(1) baseline, may
  still reflect a regime-specific artifact of the 2020-2023 window specifically (a period this project's own
  prior diagnostics have repeatedly found to contain unusual volatility structure, most concentrated in 2020's
  own COVID-crash year) rather than a stable, cross-regime property of MNQ's own market microstructure.
- The underlying exhaustion/mean-reversion mechanism may be real but genuinely time-varying — operative in
  some macro/volatility regimes and not others — in a way a simple full-sample correlation across four dev
  years and one validation year cannot distinguish from an outright reversal.

**A recurring pattern worth naming, not yet resolved**: this is now two of the last two formally pre-registered
directional hypotheses this session (VVVVV, WWWWW) to show a strong-in-dev/reversed-on-validation shape, both
distinct constructions with no shared predictor. This is disclosed as an open observation for a future session,
not chased further in this same round (RESEARCH_RULES.md 0.7) — a dedicated diagnostic characterizing whether 2024
itself is a genuinely different directional regime from 2020-2023 (distinct from this project's own prior
volatility-regime diagnostics, which characterized magnitude, not direction) would be a legitimate, budget-free
future Phase 10 candidate, not performed here.

## 4. Variant budget

1 trial logged (`H_WWWWW_prior_day_vwap_close_direction_mnq`, phase 5,
`dev_2020_2023_then_validation_2024`). **Cumulative count: 152/155.**
