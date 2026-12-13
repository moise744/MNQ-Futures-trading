# MNQ — Phase 5 — Hypothesis WWWW Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the fifteenth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 125 of 135 used before this trial, 10 remaining — 9 remaining after this one.

---

## 1. Mechanism and motivation

**Standalone test of Leveraged Money's own short-side %OI LEVEL as a forward-volatility predictor — a
genuinely different mechanism and outcome variable from every prior COT check in this project's history, not a
re-specification of Hypothesis VVVV.**

**Directly motivated by VVVV's own result, not a blind guess**: VVVV's joint regression (`conc_short_z` +
`lev_short_pct_oi_z` → forward RTH range) found `lev_short_pct_oi_z` strongly significant and correctly-
signed-as-expected (coefficient +97.05, p=0.0000) — but that trial's own decision rule was about
`conc_short_z`, entered only as a nuisance control. This trial promotes the level term to the headline claim,
tested on its own terms with its own frozen decision rule.

**Disclosed scope-check — genuinely distinct from every prior COT check on this project**:
- `scripts/leveraged_funds_momentum_evidence_gathering.py` (Discovery-phase only, not pre-registered) tested
  Leveraged Money's own **net positioning CHANGE** (`lev_net_pct_oi_change`) predicting forward **return
  direction** — a momentum/herding-flow mechanism, entirely different predictor (change, not level; net, not
  one-sided) and entirely different outcome (return, not volatility/range).
- `reports/COT_CONCENTRATION_EVIDENCE_GATHERING.md`'s own opening line ("every COT check this project has run
  ... used net positioning direction") refers to Discovery-phase directional checks, not this trial's own
  magnitude/level-vs-volatility framing.
- `reports/variant_budget_log.jsonl` searched for "lev" + "money": only VVVV itself matches (as a control, not
  a standalone claim). Confirmed genuinely untested as its own hypothesis.

**Mechanism**: a large aggregate short position outstanding (relative to total open interest) represents
concentrated risk that, if forced to cover (a margin call, a risk-limit breach, or simply the position closing
out as futures contracts approach expiry), consumes liquidity and produces larger subsequent price swings —
independent of how many distinct traders hold that exposure (VVVV's own already-closed concentration
question). **Named loser (RESEARCH_RULES.md 0.6)**: participants who size their own risk assuming a "typical" week's
range when aggregate short exposure is unusually large, unaware that a larger pool of forced-covering risk sits
behind the current price.

**Data**: `data/cot/mnq_cot_2020_2025.csv` (already owned), joined with MNQ 1-minute RTH OHLCV (`build_rth_bars`,
RESEARCH_RULES.md 0.11 reuse). Same publish-lag-corrected, causally-clean forecast-window construction as VVVV (a
genuine methodological fix over the Discovery-phase precursor scripts, reused verbatim here for consistency,
not re-derived).

## 2. Construction, fixed in advance

- **Predictor**: `lev_short_pct_oi` = `Lev_Money_Positions_Short_All / Open_Interest_All`, z-scored on the dev
  block's own mean/std (frozen, applied unchanged to validation).
- **Publish lag / forecast window**: identical to VVVV — `publish_date = as_of_date + 3 calendar days`;
  forecast window = the first Monday strictly after `publish_date`, through that week's Friday (5 RTH
  sessions, ≥3 required).
- **Outcome**: `fwd_rth_range` = mean of (daily RTH high − daily RTH low) across the forecast window's RTH
  sessions — identical construction to VVVV.
- **Model**: single-predictor OLS, `fwd_rth_range ~ const + lev_short_pct_oi_z`, fit separately on the dev
  block and the validation block (matching VVVV's own established convention).
- **Sample/split**: development block (2020-08-04, the COT data's own start, through 2023-12-31), validation
  block (2024) only if both dev gates pass.

## 3. Decision rule

**Gate 1 (dev)**: `lev_short_pct_oi_z`'s own coefficient must be **positive** (larger aggregate short exposure
→ more forward range) and **statistically significant at p<0.05**.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on the 2024
validation block alone. Coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates.** Two-gate structure (no materiality-floor gate), matching VVVV's own
established convention for this outcome type (a volatility/range regression, not a signed P&L return).

## 4. Honest scope statement

**This is explicitly a raw EDGE-layer test (RESEARCH_RULES.md 0.2), not a trading signal.** Even if SUPPORTED, this
establishes only that aggregate short-side sizing carries forward-volatility information — no entry rule is
implied. A genuinely large aggregate short-side %OI figure is also, definitionally, a somewhat mechanical/
structural quantity (large open interest itself often co-occurs with higher activity generally) — a disclosed
limitation to weigh honestly if this trial passes, not glossed over.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The predictor, the publish-lag/forecast-window
construction, the outcome variable, the single-predictor model, and the two-gate decision rule are all frozen
as of this document.
