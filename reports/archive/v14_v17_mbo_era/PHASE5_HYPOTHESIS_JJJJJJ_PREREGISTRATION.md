# Phase 5 Pre-Registration — Hypothesis JJJJJJ

**Late-session trend confirmation: does MNQ's own morning trend (09:30 RTH open → 14:00 ET) predict the direction of the LAST HOUR of the session (15:00 → 16:00 ET close)?**

Pre-registered 2026-08-27, before Gate 3 (validation) is examined. Gate 1 and Gate 2's dev-block figures below were already observed during budget-free Discovery-phase evidence-gathering (`scripts/late_session_trend_confirmation_evidence_gathering.py`), which is explicitly permitted under RESEARCH_RULES.md 0.20 ("Discovery is allowed to evolve... no profitability claim may be made from Discovery-phase work") — every rule, threshold, and decision criterion below is frozen **before** the validation block (2024) is touched by this hypothesis for the first time.

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

Index funds, ETFs, and other benchmark-tracking flow disproportionately execute in the final trading hour — a well-documented, named phenomenon (market-on-close order imbalances), directly sourced from the Kathy Lien Research Foundation corpus (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`, a named NYSE floor veteran's own observations on MOC order-imbalance data) — RESEARCH_RULES.md 0.25's own explicit inspiration-only mandate: this is an original, independently-specified construction, not a reimplementation of anything named in that corpus. The proposed mechanism: this late-session flow tends to be directionally aligned with the day's own already-established trend (funds rebalancing toward, not against, a day's realized move) rather than random, predicting late-session **continuation** of the morning trend, not reversal.

**Named loser**: a trader who assumes the market is "due for a pullback" late in an already-trending day and fades the established move into the close, fighting mechanical rebalancing flow that tends to run the other way.

## 2. Novelty check (RESEARCH_RULES.md 0.22 — confirmed genuinely new)

Checked directly against `reports/PHASE5_HYPOTHESIS_*.md` via keyword search (`last.hour|market.on.close|last_hour|15:00.{0,10}16:00`) — the only match, Hypothesis AA, is a single-constituent NVIDIA-earnings concentration-risk-window construction (confirmed by direct read of its own preregistration), with no relationship to a morning-trend/last-hour-of-session construction. Also genuinely distinct from every other MNQ hypothesis touching the trading day's own trend structure:
- **H_FFFF** (RTH opening-*bar* reversal) tests the single first 1-minute bar's own fade, a materially noisier measure.
- **H_QQQQ** ("Golden Hour" persistence) tests the 10:15–11:15 ET window, first-5-min vs. remaining-55-min, an entirely different clock window.
- **H_RRRR/H_SSSS** (multi-timeframe trend-context reversion) test a 60-minute trend filter's interaction with 1-minute counter-trend moves — a materially shorter execution horizon, and a reversion (not confirmation) prediction.
- **H_C** (the already-closed opening-range breakout) tests a breakout through the opening range's own boundary, not a full-morning-to-close relationship.
- The opening "rug pull" reversal candidate (Discovery-phase only, this same session, NOT escalated — see `scripts/opening_rug_pull_reversal_evidence_gathering.py`) tests the 09:30–09:45 → 09:45–10:00 window, a materially different (and much shorter) pair of windows, predicting reversal rather than confirmation.

No prior MNQ hypothesis has tested the morning-trend → last-hour-of-session relationship. Confirmed genuinely new.

## 3. Construction — frozen, unchanged from the Discovery-phase script

- **Predictor**: `morning_move = close(14:00 ET) − open(09:30 ET)`.
- **Target**: `last_hour_move = session_close − close(15:00 ET)`.
- Both measured strictly sequentially, no lookahead — `morning_move` is fully realized and known before `last_hour_move` begins.
- RTH-only, 09:30–16:00 ET, using `build_rth_bars` (already-verified project infrastructure).
- A trading day is included only if all three checkpoint bars (09:30 open, 14:00 close, 15:00 close) and a final session-close bar are present.
- Predicted sign: **positive** (confirmation — a positive morning move predicts a positive last-hour move, and vice versa).

## 4. Decision gates — frozen before Gate 3 is examined

**Gate 1 (dev block, 2020–2023, already observed during Discovery per RESEARCH_RULES.md 0.20)**: Pearson correlation between `morning_move` and `last_hour_move` must be correctly signed (positive) and clear p<0.05.
- Already observed: r=+0.0856, p=0.0068, n=998. **PASSES.**

**Gate 2 (dev block, economic materiality)**: restricting to the top tercile of `|morning_move|` (the subset where the morning trend is strongest and the confirmation mechanism should be most active), the mean of the trend-aligned last-hour move (`sign(morning_move) × last_hour_move`) must clear this project's own standard 2.0-point materiality floor and be independently significant (one-sample t-test, p<0.05) in the predicted (positive/aligned) direction. This mirrors the magnitude-conditioning convention already used for the (rejected) opening rug-pull candidate and the WWW/XXX family.

**Gate 3 (validation block, 2024, genuinely blind as of this pre-registration)**: on the frozen construction above (no threshold or parameter re-derived from validation data), the Pearson correlation between `morning_move` and `last_hour_move` must be correctly signed (positive) AND clear p<0.05, independently of the dev-block result.

**Overall disposition**: SUPPORTED only if all three gates pass. Per RESEARCH_RULES.md 0.7, no threshold, window boundary, or checkpoint time will be adjusted after this pre-registration is written, regardless of the Gate 2/Gate 3 outcome.

## 5. Disclosed risk, stated honestly in advance

The Discovery-phase year-by-year breakdown (already observed, per 0.20) shows real inconsistency across the dev block: 2020 (r=−0.0105, p=0.8687) and 2021 (r=−0.0313, p=0.6212) show essentially no relationship, while 2022 (r=+0.1883, p=0.0028) and 2023 (r=+0.1234, p=0.0523) show a real, strengthening, correctly-signed pattern. No year is wrong-signed (unlike the rejected rug-pull candidate, whose 2022 result actively reversed sign), but this is a genuine split, not a uniformly-distributed effect — disclosed here explicitly rather than after the fact. This pattern is broadly consistent with an intuitive, non-manufactured story (passive/index-tracking AUM and its own late-session rebalancing footprint has grown substantially over this exact window), but that explanation is offered as color, not as evidence, and does not change the frozen gates above in any way.

## 6. Data and script

`scripts/phase5_hypothesis_jjjjjj_late_session_trend_confirmation_mnq.py`, reusing `build_panel()` unchanged from the Discovery-phase script (`scripts/late_session_trend_confirmation_evidence_gathering.py`), which already carries a passing synthetic self-test. Trial to be logged as `H_JJJJJJ_late_session_trend_confirmation_mnq` in `reports/variant_budget_log.jsonl`.
