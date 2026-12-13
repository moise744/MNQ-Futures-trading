# Phase 5 — Hypothesis NNNNN Pre-Registration: Dollar Strength, LAGGED (Forward-Predictive) Version on MNQ

**Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** Trial 143 of the declared 155 (13 remaining
before this trial).

## 1. Novelty check (RESEARCH_RULES.md 0.22) and motivation

Hypothesis JJJ (`reports/PHASE5_HYPOTHESIS_JJJ_PREREGISTRATION.md`/`_RESULTS.md`) already tested DTWEXBGS
(broad trade-weighted dollar index) against MNQ, and found a genuinely strong **same-day, contemporaneous**
correlation (dev r=−0.2991 p=0.0000, validation r=−0.1793 p=0.0060, CPCV 28/28 combinatorial paths correctly
signed and independently significant — one of the strongest, most robust raw-edge findings this project has
produced for MNQ). **JJJ's own pre-registration explicitly disclosed, in advance, the exact caveat this trial
now resolves**: "a genuine result could partly reflect same-day contemporaneous macro-news co-movement rather
than a cleanly anticipatory relationship." JJJ's own downstream Phase 9 strategy assembly was later corrected
(the pooled-P&L-as-trading-strategy claim reversed sign once genuinely sequential single-position execution
was enforced — the signal fires on ~80% of days, an execution-layer overlap problem, not a correlation-layer
one) and the naive daily strategy was withdrawn as not viable — **but JJJ's own underlying same-day
correlation itself was never falsified and remains a valid, closed raw-edge finding of record.**

**This trial is genuinely distinct from JJJ, not a re-test**: it tests whether DTWEXBGS's own change on day t
predicts MNQ's return on the NEXT available trading day (t+1) — a forward-lagged, directly actionable
construction, as opposed to JJJ's own same-day, non-actionable contemporaneous test. If DTWEXBGS's own
end-of-day print on day t reflects the same intraday information that already moved MNQ during day t (a
live possibility, since both series can react to the same macro news simultaneously), the lagged version
should show a materially weaker or absent relationship — informative either way, and the correct way to
determine whether JJJ's own strong finding reflects genuine forward-predictive content or contemporaneous
co-movement.

## 2. Mechanism — identical economic story to JJJ, different transmission-timing claim

Same named mechanism as JJJ (0.6): a strengthening dollar mechanically reduces the dollar value of
Nasdaq-100 constituents' own overseas revenue when translated back to USD (the earnings-translation effect),
plus export-competitiveness pressure. **Predicted sign: negative** — a rising dollar on day t predicts a
lower MNQ return on day t+1, IF the transmission genuinely takes at least one day (e.g., via analyst
repricing, overnight futures-market digestion, or index-level flow adjustments) rather than being fully
absorbed same-day.

## 3. Construction — frozen

- Predictor: `dollar_change[t] = DTWEXBGS[t] − DTWEXBGS[t−1]` (daily change, identical definition to JJJ).
- Outcome: MNQ's own RTH close-to-close log return realized on the **next available trading day** strictly
  after `t` present in the MNQ RTH corpus (genuinely sequential, correctly skipping weekends/holidays on
  both sides — matching the already-established `build_panel`-style "next available trading day" convention
  used throughout this session, e.g. Hypothesis XXXX).
- Statistical tool: `block_bootstrap_correlation` (matching JJJ's own tool choice for direct comparability).
- No magnitude threshold — a first-stage, pooled/unconditioned test, matching JJJ's own first-stage design.

## 4. Sample period and split

Identical to JJJ and every other MNQ macro-correlation trial this session: dev block 2020-2023, validation
block 2024. 2025 holdout remains untouched (already permanently spent on an unrelated MNQ candidate).

## 5. Decision rule

- **Gate 1 (dev block)**: `block_bootstrap_correlation(dollar_change[t], mnq_fwd_return[t+1])` must be
  NEGATIVE and p<0.05.
- **Gate 2 (validation block)**: identical construction on 2024, reported for transparency regardless of
  Gate 1's outcome, decisive only if Gate 1 first passes.
- Both pass → SUPPORTED at the raw-edge level only (RESEARCH_RULES.md 0.2).

**This trial does not test materiality/2.0pt-floor economics** — it is purely a raw-edge correlation test
answering the specific "same-day vs. lagged" question JJJ's own pre-registration named, not a strategy-
assembly step. If SUPPORTED, a materiality/execution-viability follow-up (magnitude-conditioned for
single-position tradability, mirroring this session's own established stop/threshold-isolation pattern)
would be a legitimate, distinct future candidate, not performed in this same trial (RESEARCH_RULES.md 0.7/0.19).

## 6. Self-test plan (before any real-data result is seen)

A synthetic boundary-case test verifying: (a) the "next available trading day" lookup correctly skips a
weekend gap (a Friday `dollar_change` maps to the following Monday's MNQ return, not Saturday/Sunday); (b)
the lag direction is correct — day t's dollar change is paired with day t+1's MNQ return, never day t's own
contemporaneous return; (c) a synthetic negatively-correlated lagged series is detected as significant.

## 7. Variant-budget logging

`hypothesis_id="H_NNNNN_dollar_strength_lagged_mnq"`, phase 5, `dev_2020_2023_then_validation_2024`. Trial
143 of 155.
