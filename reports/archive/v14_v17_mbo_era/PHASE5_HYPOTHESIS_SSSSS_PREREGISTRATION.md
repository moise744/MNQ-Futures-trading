# Phase 5 — Hypothesis SSSSS Pre-Registration: Opening 30-Minute Range Predicts Rest-of-Day Range — an
Intraday, VIX-Incremental Volatility-Persistence Signal

**Status: FROZEN before any 2024 validation-block result is seen (RESEARCH_RULES.md 0.20).** Trial 148 of the
declared 155 (8 remaining before this trial). **The dev block (2020-2023) has already been examined as
Discovery-phase evidence-gathering** (`intraday_early_range_persistence_evidence_gathering.py`,
`intraday_early_range_vix_joint_check.py`, budget-free per RESEARCH_RULES.md 0.15/0.20 — Discovery is explicitly
allowed to look at data before pre-registration) — the 2024 validation block has NOT been touched, and the
construction below is frozen exactly as it was when the dev-block evidence-gathering concluded, with no
adjustment made after seeing that dev result.

## 1. Why this is worth a trial — a genuinely new candidate that already cleared two due-diligence checks

**A single trial should be spent only on a well-motivated candidate** (RESEARCH_RULES.md 0.21) — this one clears a
materially higher bar than a typical fresh idea, having already survived two checks during Discovery:

1. **A strong raw dev-block relationship**: opening 30-minute realized range vs. the rest-of-day realized
   range, r=+0.5840, R²=0.3411, n=1021 trading days (2020-2023) — a substantially stronger univariate
   relationship than Hypothesis XXXX's own already-validated VIX-level predictor (dev R²=0.1710).
2. **Genuinely incremental over VIX, not merely restating it** — the critical honesty check this project's
   own standards require before treating any striking correlation as new information (RESEARCH_RULES.md 0.6/0.7): a
   joint regression of `rest_range ~ opening_range + vix_predicted_range` shows BOTH predictors remain highly
   significant net of each other (opening_range: coef=+1.1669, p=3.24e-64; vix_predicted_range: coef=+0.4699,
   p=1.05e-13), and the joint R² (0.3759) exceeds either univariate model alone. This is not a restatement of
   "high-VIX days are volatile everywhere" — the morning's own realized price action carries additional,
   VIX-independent information about the rest of the day.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

**Genuinely distinct from Hypothesis AAAAA** (already SUPPORTED — MNQ's own trailing FULL-DAY range predicts
the NEXT day's own full-day range, an inter-day/day-to-day volatility-clustering effect). SSSSS tests
INTRADAY, WITHIN-DAY persistence — this morning's own realized range predicting the REMAINDER of that SAME
day — a genuinely different timescale and mechanism (a fast, same-day microstructure/information-flow
question, not a slower regime-persistence one). Confirmed via full report search: no existing MNQ hypothesis
tests this specific within-day construction.

## 3. Mechanism

A morning session with an unusually large realized range reflects either (a) genuine new information actively
being priced in (a scheduled release, an overnight development still being digested) whose own resolution
process is not complete by 10:00 AM, or (b) an elevated-participation/liquidity regime for that specific day
that is likely to persist through the remaining session. Either mechanism predicts continuation of elevated
realized volatility into the rest of the day. **Predicted sign: positive.**

## 4. Construction — frozen, reusing the already-verified Discovery-phase machinery unchanged

- `opening_range[d]` = `max(high) − min(low)` for MNQ RTH bars with `09:30 ≤ ny_time < 10:00` on day `d`.
- `rest_range[d]` = `max(high) − min(low)` for MNQ RTH bars with `10:00 ≤ ny_time < 16:00` on day `d` (same
  day, no forward-looking day boundary crossed — this is a same-day, within-session relationship, not a
  forward-return test; `opening_range` is fully known and causal by 10:00 AM before `rest_range` accrues).
- Statistical tool: Pearson correlation (`scipy.stats.pearsonr`), one-tailed positive, α=0.05.
- Reuses `build_panel` from `intraday_early_range_persistence_evidence_gathering.py` verbatim (RESEARCH_RULES.md
  0.11), unchanged.

## 5. Sample period and split

Dev block: 2020-01-01 to 2023-12-31 (already examined during Discovery, n=1021/1030 days depending on the
exact day-count filter — see script). Validation block: 2024-01-01 to 2024-12-31 (genuinely untouched as of
this pre-registration). 2025 holdout remains untouched (already permanently spent on an unrelated MNQ
candidate).

## 6. Decision rule

- **Gate 1 (dev block, already examined during Discovery)**: r>0 AND p<0.05 — already known to PASS
  (r=+0.5840, p≈0.0000). Recorded here for the frozen record, not re-run blind (it was Discovery work).
- **Gate 2 (validation block, genuinely untouched)**: identical construction on 2024. **This is the decisive,
  genuinely blind gate.**
- SUPPORTED only if Gate 2 independently clears α=0.05 in the predicted direction.

**Explicitly disclosed**: this is a raw-edge, same-day descriptive/predictive relationship (RESEARCH_RULES.md 0.2) —
it says nothing yet about a specific entry/exit/position-sizing rule. If SUPPORTED, natural Stage 2 follow-ups
(not performed in this trial) include: using the opening-range reading to condition intraday position sizing
or stop width for the remainder of the session, or as an input alongside VIX in a joint volatility-forecasting
model for entry-timing decisions.

## 7. Self-test plan

Already performed during Discovery (`intraday_early_range_persistence_evidence_gathering.py`'s own self-test,
`intraday_early_range_vix_joint_check.py`'s own self-test) — both passed cleanly before any real-data result
was trusted. The validation-block run reuses this identical, already-verified machinery unchanged.

## 8. Variant-budget logging

`hypothesis_id="H_SSSSS_opening_range_intraday_persistence_mnq"`, phase 5,
`dev_2020_2023_then_validation_2024`. Trial 148 of 155.
