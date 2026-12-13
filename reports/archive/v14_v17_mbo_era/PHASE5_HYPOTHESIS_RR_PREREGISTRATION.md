# Phase 5 — Hypothesis RR Pre-Registration: Decomposing the Monday Effect — Weekend Gap vs. Monday-Session Component

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20/0.19, this is a new,
distinct hypothesis (a conceptual decomposition, not a parameter tweak on PP/QQ) — it asks a different question
than PP/QQ did: **not** "is Monday's total return anomalous" (already tested), but **"which part of Monday's
return — the weekend Globex-reopen gap, or the Monday trading-session itself — actually carries the effect."**

## 1. Motivation and why this matters beyond statistical curiosity

Hypotheses PP (2020–2023) and QQ (2024, genuinely out-of-sample) both found Monday's total daily return
anomalously positive, directionally consistent and growing in magnitude on the independent sample, though
neither individually cleared this project's own α=0.05 bar (QQ: p=0.077, the closest near-miss in this
continuation). Before spending further budget on this thread, it is directly useful to know **where** the
effect lives, because it changes what kind of mechanism and what kind of eventual execution this could ever be:

- If the effect is concentrated in the **weekend gap component** (Friday's extended-session close to the
  Sunday-evening Globex reopen price), the named-loser story is closer to Hypothesis NN's own territory
  (overnight/weekend positioning) and, per RESEARCH_RULES.md 0.4, would require modeling execution around a thin,
  gap-crossing Sunday-evening fill — a harder, less liquid execution environment.
- If the effect is concentrated in the **Monday-session component** (the Globex reopen price through Monday's
  own session close), the named-loser story is closer to ordinary RTH institutional flow, and — directly
  relevant to RESEARCH_RULES.md 0.23's intraday-deployment requirement for the MNQ track's *final* strategy — would be a
  meaningfully more promising candidate, since it could plausibly be captured with same-day-only exposure taken
  during (or shortly after) the Monday session opens, not requiring a weekend hold.

This is diagnostic/explanatory work on an already-disclosed pattern, not a new speculative mechanism — but it is
still a new, falsifiable, pre-registered claim (which component is material), logged per 0.19.

## 2. Construction, fixed in advance

- **Data**: both the 2020–2023 development block (where PP's own observation originated — primary test) and the
  2024 validation block (already used once by QQ; reused here for a consistency check only, not a fresh formal
  significance test on genuinely unseen data — explicitly disclosed as such, not conflated with QQ's own
  out-of-sample status).
- **Trading-day construction**: identical corrected sequence to PP/QQ/NN.
- For each Monday trading day `d`:
  - `monday_open[d]` = opening price of the first minute bar of trading day `d` (the Sunday-evening Globex
    reopen, already correctly folded into "Monday" by the corrected construction).
  - `prior_close[d]` = closing price of the last minute bar of the immediately preceding trading day `d-1`
    (Friday, positionally — skips weekends/holidays correctly via the corrected sequence).
  - `monday_close[d]` = closing price of the last minute bar of trading day `d` (identical to PP's own `close`
    field).
  - `gap_component[d]` = `monday_open[d] − prior_close[d]`.
  - `session_component[d]` = `monday_close[d] − monday_open[d]`.
  - Identity check: `gap_component[d] + session_component[d]` must equal PP's own `ret[d]` for every day — a
    verification, not a separate result, run before trusting anything else.

## 3. Statistical test

- `block_bootstrap_mean` independently on `gap_component` and `session_component`, block_size=1, n_bootstrap=5000,
  seed=0, on the 2020–2023 development block (same 205 Mondays as PP).
- **Materiality floor**: 2.0 MNQ points each (session standard — each component is itself a single-day-scale
  quantity).
- **Alpha**: 0.05, one-sided positive for each (matching PP's own observed total-return direction).
- **Decision rule, fixed**: each component is independently classified SUPPORTED iff `p < 0.05` AND `mean > 2.0`.
  This hypothesis is about *which* component (if either) clears this bar, not a single combined decision — both
  results are reported, whichever pattern emerges.
- **2024 consistency check**: identical decomposition computed on 2024's 52 Mondays, reported descriptively for
  directional consistency only (already-used validation data, not claimed as a fresh confirmatory test).

## 4. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Identical to PP/QQ — a session/calendar-cadence mechanism at daily-to-intraday resolution, no new data required.

## 5. Variant budget

Trial 72 of the 75-trial MNQ budget (7 remaining before this trial; 6 after). Will be logged via `log_trial()`
regardless of outcome.
