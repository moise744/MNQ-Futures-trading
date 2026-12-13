# Phase 5 — Hypothesis PP Results: Monday (Weekend) Effect — NOT SUPPORTED (as hypothesized), but a notable unregistered opposite-signed observation surfaced

**Result: NOT SUPPORTED**, exactly per the frozen decision rule in `reports/PHASE5_HYPOTHESIS_PP_PREREGISTRATION.md`
(literature's own claimed direction — negative Monday returns). Full console output and script:
`scripts/phase5_hypothesis_pp_monday_effect.py`.

## 1. What was tested

205 Monday trading days, 2020–2023 development block, mean daily return tested one-sided against the
literature's claimed negative direction.

## 2. Primary result (as pre-registered)

| | n | mean | p (one-sided, negative) | CI |
|---|---|---|---|---|
| Monday | 205 | +29.37 pt | 0.0264* | [+3.34, +54.31] |

\* This p-value is computed for the **positive-tail** test the bootstrap reports; under the pre-registered
one-sided-negative decision rule, `significant = (p < 0.05 AND mean < 0)` evaluates to **False**, because the
observed mean is positive, not negative. The frozen rule was applied exactly as written — this is not a case of
a borderline miss, the sign itself is opposite to what was hypothesized.

**Decision, applied exactly per the frozen rule: NOT SUPPORTED.** The classic weekend/Monday effect (Monday
returns anomalously negative) is not present in this sample — if anything, the opposite.

## 3. A notable, honestly-disclosed, NOT-yet-validated observation

This is not a marginal or ambiguous null. Monday's mean return (+29.37pt) is the largest-magnitude, most
statistically distinguishable-from-zero result of any weekday, and is the strongest pooled point estimate of
this entire continuation's calendar-cadence work:

| Weekday | n | mean | p |
|---|---|---|---|
| **Mon** | 205 | **+29.37** | **0.026** |
| Tue | 208 | +10.76 | 0.321 |
| Wed | 208 | −5.83 | 0.701 |
| Thu | 209 | −1.91 | 0.926 |
| Fri | 204 | +2.53 | 0.849 |

Monday stands out clearly from the other four weekdays, both in magnitude and in nominal significance. Regime
breakdown: 2020 (+74.88, p=0.007) and 2023 (+42.09, p=0.006) individually significant on their own, 2021
(+22.11, p=0.40) directionally consistent but not significant, 2022 the lone exception (−22.11, p=0.46) — 3 of 4
years positive, broadly consistent rather than the kind of year-to-year sign-flip that undermined Hypothesis
OO's own positive point estimate.

**This is explicitly NOT being reported as a validated finding.** Testing the opposite sign after seeing the
data is precisely the kind of post-hoc reinterpretation RESEARCH_RULES.md 0.7's confirmation-bias and 0.20's
Discovery/Validation separation exist to prevent — the pre-registered hypothesis (negative Monday effect) was
tested and failed on its own terms; noticing an unregistered, opposite-signed pattern in the same look does not
promote it to a finding. It is disclosed here, plainly, as a **Discovery-phase observation** (0.20) — mechanism-
plausible (a "reverse weekend effect" has some precedent in more recent literature for growth/tech-heavy
indices, where positive weekend news flow or dip-buying institutional flow re-entering Monday could plausibly
dominate over the classic 1980s-era retail-pessimism mechanism, though this specific causal story is
speculation, not evidence, per RESEARCH_RULES.md §6 category 5) — that would need its **own fresh pre-registration and,
ideally, an out-of-sample check** before being treated as a candidate finding, exactly the precedent already set
by Hypothesis T (elevated from a Discovery-phase candidate to a frozen decision rule tested specifically on the
2024 validation block to avoid cherry-picking risk, `PHASE5_HYPOTHESIS_T_PREREGISTRATION.md`).

## 4. Disposition

**Hypothesis PP as literally pre-registered (negative Monday effect): closed, NOT SUPPORTED (RESEARCH_RULES.md 0.17
Category A).** The classic weekend effect is not present in this MNQ sample.

**A new candidate is opened, not yet tested**: "reverse Monday effect" (positive Monday drift), to be tested as
its own genuinely fresh pre-registration on the 2024 validation block specifically — see
`reports/PHASE5_HYPOTHESIS_QQ_PREREGISTRATION.md` if pursued this session, following the Hypothesis T precedent
exactly, to keep this honest rather than letting a same-data reinterpretation stand as a result.

## 5. Variant budget

Trial logged: `hypothesis_id="H_PP_monday_weekend_effect"`, trial_id 70, phase 5. Genuine MNQ trial count now
**67 of 75, 8 remaining.**
