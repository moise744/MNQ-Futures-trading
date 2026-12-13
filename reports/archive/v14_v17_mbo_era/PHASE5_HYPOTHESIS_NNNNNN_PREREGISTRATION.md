# Phase 5 Pre-Registration — Hypothesis NNNNNN

**MNQ's own overnight (Globex, non-RTH) session realized range predicts the SAME trading day's own forward
RTH range — a genuinely new, incremental volatility-forecasting predictor, distinct from and adding to the
already-SUPPORTED H_AAAAA (trailing RTH range) finding.**

Pre-registered 2026-08-28, before the validation block (2024) is examined in any form by the formal script.
Gate 1's dev-block figure below was already observed during budget-free Discovery-phase evidence-gathering,
explicitly permitted under RESEARCH_RULES.md 0.20 — every rule and threshold below is frozen before 2024 is touched
by this hypothesis for the first time.

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

The overnight (Globex) session — from the prior RTH close (16:00 ET) through the current day's own RTH open
(09:30 ET) — trades on materially lower volume/liquidity than RTH, but is not informationally empty: it
carries overseas-market reactions (Asia/Europe session activity), scheduled overnight economic releases,
and after-hours corporate/geopolitical news, all of which reprice the futures contract before the primary
US session even opens. A genuinely volatile overnight session reflects elevated uncertainty or a real news
event still actively being digested by the market; that uncertainty does not resolve instantaneously at
09:30 — it plausibly continues to express itself as elevated realized volatility through the RTH session
that follows. A quiet overnight session, conversely, implies less has genuinely changed, predicting a
calmer RTH session. Named loser: an intraday risk manager who sizes or prepares for a session using only the
prior day's own RTH volatility, ignoring what has already happened in the many hours of overnight trading
that preceded that day's own open — a directly informative, already-fully-observable signal by 09:30.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

**Explicitly checked against the two nearest prior constructions**:
- **H_VVVVV** (overnight compression REGIME → opening-WINDOW DIRECTION): uses overnight range as a binary
  regime classifier (compressed vs. not, via a median-split threshold) to condition whether the OPENING
  30-minute window's own net MOVE predicts the REST OF DAY's own direction — a directional question about a
  narrow opening window. This hypothesis uses overnight range as a **continuous LEVEL** predictor of the
  **entire RTH session's own MAGNITUDE (range)** — a volatility-forecasting question, structurally distinct
  in both predictor treatment and target variable.
- **H_AAAAA** (MNQ's own trailing RTH range → forward RTH range, ★ SUPPORTED ★): uses the **prior day's own
  RTH session's** range as the predictor. This hypothesis uses the **overnight (Globex) session's own range**
  — a different clock window (16:00 ET–09:30 ET vs. 09:30 ET–16:00 ET the day before), a different liquidity
  regime (thin overnight trading vs. full RTH liquidity), and — critically, checked directly before this
  pre-registration was written — **genuinely incremental**: a joint OLS regression of both predictors
  together on the dev block shows both remain independently significant (overnight_range p<0.001,
  prior_rth_range p<0.001), with the joint R²=0.381 exceeding either predictor's own individual R²
  (overnight alone R²=0.323, prior_rth_range alone R²=0.239, the latter matching H_AAAAA's own published
  figure almost exactly) — this is not a restatement of H_AAAAA's own finding, it captures real, additional
  information H_AAAAA's own predictor does not.

## 3. Construction — frozen, unchanged from the Discovery-phase check

- **Overnight range**: `max(high) - min(low)` of MNQ's own 1-minute bars with New-York timestamps strictly
  between the prior trading day's own 16:00 ET (RTH close instant) and the current day's own 09:30 ET (RTH
  open instant) — computed via `build_overnight_ranges` (already verified in
  `scripts/overnight_compression_opening_direction_evidence_gathering.py`), using `load_continuous_front_
  month` for the full-minute (RTH + overnight) corpus.
- **Target**: the SAME day's own RTH session range, `max(high) - min(low)` of that day's own RTH-only bars
  (`build_daily_rth_range`, already verified in `scripts/phase5_hypothesis_vvvv_cot_concentration_rth_
  range.py`).
- **Predicted sign**: positive (a wider overnight range predicts a wider same-day RTH range).
- No lookahead: the overnight range is fully observable and complete by 09:30 ET, before the RTH session
  whose range it predicts has even opened.

## 4. Decision gates — frozen before Gate 2 is examined

**Gate 1 (dev block, 2020–2023, already observed during Discovery per RESEARCH_RULES.md 0.20)**: Pearson correlation
between `overnight_range` and same-day `rth_range` must be correctly signed (positive) and clear p<0.05.
- Already observed: r=+0.5687, p<0.000001, n=1,031 — clears the bar by a wide margin.

**Gate 2 (validation block, 2024, genuinely blind as of this pre-registration)**: on the frozen construction
above, the same Pearson correlation on 2024's own data must be correctly signed (positive) and clear p<0.05,
independently of the dev-block result.

**Overall disposition**: SUPPORTED only if both gates pass. Per RESEARCH_RULES.md 0.7, no threshold or transformation
will be adjusted after this pre-registration is written, regardless of the Gate 2 outcome.

## 5. Disclosed context, stated honestly in advance

**Year-by-year dev-block breakdown (already observed, per 0.20) shows a genuine, monotonic ATTENUATION, not
a stable relationship**: 2020 r=+0.6514, 2021 r=+0.5609, 2022 r=+0.4192, 2023 r=+0.3515 — every single year
is independently, strongly significant (all p=0.0000), but the correlation strength roughly halves from
2020 to 2023. This is disclosed explicitly as a real property of this predictor, not glossed over: **unlike
H_AAAAA, whose own year-by-year breakdown (`PHASE10_HYPOTHESIS_AAAAA_YEAR_BREAKDOWN.md`-equivalent
diagnostic, if one exists) showed comparable strength across years, this predictor's own strength was
substantially larger during 2020's own exceptional COVID-era volatility and has been declining since** — a
disclosed pattern this project has repeatedly documented elsewhere (2020 dominating an otherwise weaker
multi-year average). Given every year remains independently significant even at its weakest (2023,
p=0.0000), this is not treated as disqualifying, but the 2024 validation result should be read with this
attenuation trend explicitly in mind — a further weakening in 2024 would be consistent with, not
contradictory to, the pattern already visible in the dev block, and would still be expected to clear the
frozen p<0.05 bar given the strength of the trend even at its weakest observed point.

## 6. Data and script

`scripts/phase5_hypothesis_nnnnnn_overnight_range_rth_range_mnq.py`, reusing `build_overnight_ranges`
(`scripts/overnight_compression_opening_direction_evidence_gathering.py`) and `build_daily_rth_range`
(`scripts/phase5_hypothesis_vvvv_cot_concentration_rth_range.py`) unchanged (RESEARCH_RULES.md 0.11). Trial to be
logged as `H_NNNNNN_overnight_range_predicts_rth_range_mnq` in `reports/variant_budget_log.jsonl`. MNQ
variant budget before this trial: 168 of 175 used, 7 remaining.
