# MNQ — Phase 5 — Hypothesis VVVV Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the fourteenth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 124 of 135 used before this trial, 11 remaining — 10 remaining after this one.
**Per the owner's own explicit direction**: a genuinely new mechanism, not a further execution-layer variant on
an already-closed signal, and not an MBO-based construction.

---

## 1. Mechanism and motivation

**A genuinely new data source for this session: CFTC COT (Commitment of Traders) trader-concentration data —
not OHLCV price geometry.** This session's prior thirteen trials (JJJJ–UUUU) all used either MBO or 1-minute
OHLCV bars. This trial uses `data/cot/mnq_cot_2020_2025.csv` (already owned, zero new data-acquisition cost,
RESEARCH_RULES.md 0.11), a weekly CFTC "Traders in Financial Futures" (TFF) report already partially explored in a
**Discovery-phase-only** thread (`reports/COT_CONCENTRATION_EVIDENCE_GATHERING.md`,
`scripts/cot_concentration_robustness_check.py`, `scripts/cot_concentration_joint_model.py`) — no prior
pre-registered trial exists on this data (confirmed via `reports/variant_budget_log.jsonl` — no genuine match
for "concentration," "COT," "crowding," or "fragility"; two superficial substring hits, `H_AA_nvda_earnings...`
and `H_JJJJ_...cluster...`, are unrelated). This is the first formal Phase 5 trial on this data source.

**Mechanism** (independently developed in the Discovery-phase source document, restated here): a market where a
handful of large traders hold a large share of one side's open interest is structurally fragile. If one of
those few large positions needs to unwind (margin call, risk-limit breach, redemption), there may not be enough
comparably-sized counterparties to absorb it without a disproportionate price move — unlike the same net
exposure spread across many small traders. **Named loser (RESEARCH_RULES.md 0.6)**: the concentrated large traders,
forced to unwind into a market that can't absorb their size, and other participants who sized their own risk
assuming normal liquidity depth, unaware the visible open interest was concentrated in few hands.

**Two disclosed reasons this is a genuinely NEW hypothesis, not a re-test of the Discovery-phase finding**
(RESEARCH_RULES.md 0.19 — a structural/conceptual change is a new variant, not a rerun):

1. **A genuine, previously-undisclosed timing correction.** The Discovery-phase scripts (`..._joint_model.py`
   line 41-47) used `Report_Date_as_YYYY-MM-DD` directly as the forecast anchor and measured forward returns
   starting immediately after that date. **Verified by direct inspection**: this column is the report's own
   "as-of" Tuesday (266 of 268 rows fall on a Tuesday, confirmed via `.dt.weekday` — 2 fall on Monday, likely a
   holiday-shifted reporting week), **not** the actual public release date. The CFTC's TFF report is released
   to the public the **following Friday**, three calendar days after the Tuesday as-of date. The Discovery-phase
   analysis's own forward window therefore included Wednesday–Friday of the *same* week the data was not yet
   public — a genuine look-ahead risk in that prior work, not previously flagged in either the evidence-gathering
   report or the joint-model script. **This trial fixes it**: the forecast window used below starts only after
   a full week's buffer past the true publish date (§2), a strictly more conservative, causally sound
   construction than anything tested so far on this data.
2. **A genuinely different outcome variable.** The Discovery-phase work measured forward **weekly close-to-close
   realized volatility** (daily log-return std over the following week). This trial measures forward **intraday
   RTH range** (mean daily high−low across the following week's RTH sessions) — a materially different, more
   directly scalping-relevant measurement (RESEARCH_RULES.md §0.25's own execution mandate), reusing this session's
   already-established `build_rth_bars` helper (RESEARCH_RULES.md 0.11).

**Addressing the disclosed confound directly, per the source report's own named next step.** The evidence-
gathering report's own §5 explicitly stated: "the 'pure' concentration effect... is not cleanly separable from
[a single-predictor] analysis alone... [a] proper multivariate specification... [is] a legitimate next step."
This trial is exactly that: concentration and Leveraged Money's own short-side %OI level are entered
**together** in one joint OLS regression, so concentration's own coefficient is tested net of the level
control, not in isolation.

## 2. Construction, fixed in advance

- **Data**: `data/cot/mnq_cot_2020_2025.csv` (weekly), joined with the already-owned MNQ 1-minute RTH OHLCV
  corpus (`build_rth_bars`, reused from `scripts/phase5_hypothesis_sss_1min_volatility_expansion.py`).
- **As-of date**: `Report_Date_as_YYYY-MM-DD` (the report's own Tuesday as-of date).
- **Publish date**: `as_of_date + 3 calendar days` (the following Friday, the CFTC's own standard TFF release
  lag).
- **Forecast window (causally clean, a full week's buffer past the true publish date)**: the first Monday
  strictly after the publish date, through the Friday of that same week (5 RTH sessions). This is deliberately
  more conservative than "the week immediately following publish" — it guarantees every trader in the sample
  window has had at least a full weekend plus the entire preceding week to react to the newly public report.
- **Predictors** (both z-scored on the dev block's own mean/std, frozen and applied unchanged to validation —
  matching this project's own established frozen-threshold convention):
  - `conc_short_z`: `Conc_Net_LE_4_TDR_Short_All`, z-scored.
  - `lev_short_pct_oi_z`: `Lev_Money_Positions_Short_All / Open_Interest_All`, z-scored (the control).
- **Outcome**: `fwd_rth_range` = mean of (daily RTH high − daily RTH low) across the forecast window's 5 RTH
  sessions. A week with fewer than 3 valid RTH sessions in the window (holiday-shortened weeks) is dropped.
- **Model**: `fwd_rth_range ~ const + conc_short_z + lev_short_pct_oi_z` (OLS, statsmodels), fit **separately**
  on the dev block and the validation block (not a single frozen-coefficient model applied out-of-sample — this
  is a magnitude/relationship test, matching the established convention already used in this project's own
  FX-track OLS-decomposition family, e.g. Hypothesis BB/FF).
- **Sample/split**: development block first (2020-08-04, the data's own start, through 2023-12-31, 163 weekly
  rows available before any join-driven drop), validation block (2024, 53 weekly rows available) only if both
  dev gates pass.

## 3. Decision rule

**Gate 1 (dev)**: in the joint regression fit on dev-block rows only, `conc_short_z`'s own coefficient must be
**positive** (matching the fragility mechanism's predicted sign) and **statistically significant at p<0.05**.
No requirement on the level control's own coefficient — it is included to net out the confound, not itself
under test.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on the 2024
validation block alone. `conc_short_z`'s own coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.** This is a two-gate structure (no materiality-floor gate) since the outcome
is a volatility/range measurement, not a signed P&L return — matching this project's own established convention
for raw-edge magnitude/relationship tests (e.g., Hypotheses I, O, P, S in the FX track; QQQQ/RRRR/SSSS this
session).

## 4. Honest scope statement

**This is explicitly a raw EDGE-layer test (RESEARCH_RULES.md 0.2), not a trading signal.** Even if SUPPORTED, this
would establish that concentration carries independent forward-volatility information — it says nothing about
direction, and by itself implies no entry rule. Per the source Discovery-phase report's own honest framing,
this is naturally suited to a risk-management/position-sizing or volatility-regime-filter role, not a standalone
trade trigger — consistent with RESEARCH_RULES.md 0.2's own explicit sequencing rule that a raw edge must be
established before any signal/entry layer is researched on top of it.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The publish-lag definition, the forecast-window
construction, the two predictors, the z-scoring convention, the joint-regression model, and the two-gate
decision rule are all frozen as of this document.
