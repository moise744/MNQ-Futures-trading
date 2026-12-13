# FX & XAU/USD Track — Cross-Pair Phase 5 — Hypothesis NN Pre-Registration: CFNAI Composite Activity, Pooled 3-Pair Stouffer Meta-Analysis

**Track:** FX & XAU/USD, scope: **cross-pair (USD/JPY, EUR/USD, GBP/USD)**. **Phase:** 5, trial 40 of USD/JPY's
own declared 40 — **the last trial on USD/JPY's own ledger.** **Status:** FROZEN before any result is seen
(RESEARCH_RULES.md 0.20). A pooled meta-analysis of three already-closed, individually pre-registered results — GBP/USD
Hypothesis JJ, EUR/USD Hypothesis KK, USD/JPY Hypothesis MM — combining them via Stouffer's weighted Z-score
method, matching this track's own established precedent (Hypotheses T, DD, JJ, LL). **No new price data is
collected or re-analyzed.**

**Explicit disclosure, given this spends USD/JPY's own final remaining trial**: this is judged well-motivated
because the underlying pattern is the tightest cross-pair magnitude convergence this track has yet produced
(all three pairs' own validation-block effect sizes fall within a 0.331–0.355 band once translated to a common
direction, per `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_MM_RESULTS.md`'s own comparison table) — a genuinely
distinct statistical question (does the pooled evidence clear significance) from any of the three individual
tests, and the natural, disclosed-in-advance completion of this specific family. After this trial, USD/JPY's
declared budget (40) is exhausted; any further USD/JPY-specific work requires the owner's own explicit
authorization to raise the ceiling, per this track's own standing discipline (RESEARCH_RULES.md 0.24 pt.8 / the
project's general variant-budget-exhaustion protocol).

## 1. Motivation

GBP/USD-JJ, EUR/USD-KK, and USD/JPY-MM all independently found: (a) an essentially null or wrong-signed
development block, and (b) a validation-block correlation of closely-matched magnitude in the same economic
direction (dollar strengthens on above-trend CFNAI), two of three individually significant and the third a
near-miss (p=0.0519). A pooled test asks whether the *combined* evidence across all three pairs clears
significance at each gate — informative regardless of any single pair's own result, exactly the question this
track's own established pooled-meta-analysis precedent was designed to answer.

## 2. Construction — frozen, reusing the already-established signed one-tailed Stouffer method

**Methodological note, frozen here before combining**: all three pairs' own development-block inputs are
wrong-signed (GBP/USD +0.1431 vs. predicted negative; EUR/USD +0.0541 vs. predicted negative; USD/JPY −0.0075
vs. predicted positive) — matching Hypothesis JJ's and LL's own situation (not T's or DD's, whose inputs were
uniformly correctly signed on the block combined). Per the same correction already disclosed and applied in
those two prior pooled analyses, each input is converted to a properly SIGNED one-tailed p-value in its own
predicted direction before combining: `p_one = p_two/2` if correctly signed, `p_one = 1 − p_two/2` if
wrong-signed.

**Inputs, reused verbatim from each pair's own already-closed results** (no re-analysis):

Development block (Gate 1):
- GBP/USD-JJ: p_two=0.0651, correct=**False**, n=167
- EUR/USD-KK: p_two=0.4876, correct=**False**, n=167
- USD/JPY-MM: p_two=0.9231, correct=**False**, n=167

Validation block (Gate 2):
- GBP/USD-JJ: p_two=0.0478, correct=True, n=35
- EUR/USD-KK: p_two=0.0365, correct=True, n=35
- USD/JPY-MM: p_two=0.0519, correct=True, n=35

**Statistical tool**: Stouffer's weighted Z-score method, weight = √n per pair, matching Hypotheses T/DD/JJ/LL's
own already-established convention exactly.

## 3. Statistical test and decision rule

Gate 1 (dev, pooled): combined Z-score, α=0.05, one-tailed. Gate 2 (validation, pooled): identical method, run
and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED (a pooled raw-edge finding only, 0.2).

## 4. Variant-budget logging

`hypothesis_id="FXGOLD_CROSSPAIR_NN_cfnai_pooled_stouffer"`, phase 5, trial 40 of USD/JPY's own declared 40 —
**the final trial on this pair's ledger.**

## 5. What this pre-registration explicitly does not claim

Does not reopen or change any of the three underlying per-pair hypotheses' own frozen dispositions (RESEARCH_RULES.md
0.7/0.20). The same Stouffer independence-assumption caveat already disclosed for Hypotheses T/DD/JJ/LL
applies here too: the three pairs are not fully independent samples (a common CFNAI release and a common
global dollar-strength driver), so the combined p-value should be read as suggestive, not a rigorously
independent test. Raw edge finding only — no direction beyond what's already stated, no cost analysis, no
execution modeling.
