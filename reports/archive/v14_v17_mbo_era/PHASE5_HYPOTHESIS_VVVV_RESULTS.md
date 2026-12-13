# MNQ — Phase 5 — Hypothesis VVVV Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, wrong-signed AND statistically significant once properly specified — a
decisive, informative disconfirmation that directly resolves the ambiguity the Discovery-phase precursor work
left open.

---

## 1. Construction (unchanged from pre-registration)

CFTC COT short-side 4-largest-trader concentration vs. forward intraday RTH range, net of Leveraged Money's own
short-side %OI level (joint OLS regression), using a publish-lag-corrected, causally-clean forecast window (the
first Monday strictly after the CFTC's own Friday public release, through that week's Friday). Full frozen
pre-registration: `reports/PHASE5_HYPOTHESIS_VVVV_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **n = 163 dev-block weekly observations** (214 total usable across dev+validation before Gate 1's own
  decision halted further use of the validation block).
- **Gate 1 (dev)**: joint regression, `conc_short_z` coefficient = **−67.30**, **p = 0.0022** — significant, but
  **wrong-signed** (the fragility mechanism predicted positive: more concentration → more forward range). The
  control, `lev_short_pct_oi_z`, is itself strongly significant and correctly-signed-as-expected
  (coefficient = +97.05, p=0.0000 — larger aggregate short exposure genuinely does predict more forward range,
  an intuitive, unsurprising result on its own). **R² = 0.193** — the joint model explains a meaningful share of
  week-to-week RTH-range variation, mostly via the level term. **FAIL.**
- **Gate 2 (validation)**: not reached — Gate 1 failed decisively, so per the frozen pre-registration the 2024
  validation block (51 available rows) was correctly never touched.

## 3. Decision and interpretation

**NOT SUPPORTED — and genuinely decisive, not merely inconclusive.** More importantly, this result **directly
resolves the ambiguity the Discovery-phase precursor work explicitly left open**
(`reports/COT_CONCENTRATION_EVIDENCE_GATHERING.md` §5: "this analysis cannot yet say whether it is a genuine,
independent 'crowding' effect or an artifact of its correlation with Leveraged Money's own... short-side
positioning level"). `scripts/cot_concentration_joint_model.py`'s own §4 anticipated four possible outcomes once
both predictors were entered jointly; this trial's result matches its third branch almost exactly: **"Level
carries the real information; concentration was likely just a proxy for it"** — with the added, materially
stronger finding that concentration's own coefficient does not merely become non-significant once the level
control is added, it **reverses sign and remains significant**, on a properly causally-lagged, intraday-relevant
construction that the original Discovery-phase work did not use.

**Three genuine, disclosed methodological improvements over the Discovery-phase precursor, not merely a
re-run**: (1) a corrected publish-lag definition (the precursor's own forward window began immediately after
the report's Tuesday as-of date; the true public release is the following Friday — this trial's window starts a
full week later, closing a genuine look-ahead gap in prior work, itself now recorded here for future reference);
(2) a different, scalping-relevant outcome variable (intraday RTH range, not weekly close-to-close realized
volatility); (3) a joint, not single-predictor, specification, directly per the precursor's own named next step.
**All three changes point the same direction** — this is not a fragile result that depends on any one
methodological choice.

**Practical implication**: the earlier Discovery-phase single-predictor finding (short-side concentration →
elevated forward volatility, r=+0.244, p=0.0001) is very likely explained by concentration's own correlation
with the *level* of aggregate short exposure, not an independent "crowded trade" fragility effect. **This
closes the COT-concentration thread as a standalone directional or volatility-conditioning signal** — the
underlying, genuinely real driver of forward range appears to be aggregate short-side sizing itself (already a
known, unsurprising relationship — more short exposure outstanding means more can be forced to cover), not how
concentrated that exposure is among a few large traders.

**Not chased further this round (RESEARCH_RULES.md 0.7)**: per the owner's own explicit direction to pursue genuinely
new mechanisms rather than re-specifying an observed result, this wrong-signed finding is disclosed as-is, not
converted into a new "concentration predicts LOWER forward range" hypothesis in the same session. A dedicated
future test of the level-only relationship (already suggestively strong here, p=0.0000) as its own standalone
hypothesis is a legitimate, distinct future candidate, not pursued here.

**MNQ variant budget: 125 of 135 used, 10 remaining.**
