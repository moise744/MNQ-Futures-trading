# Phase 5 — Hypothesis T Results: Lunch-Effect Continuation, 2024 Validation Block — NOT SUPPORTED (borderline)

**Result: NOT SUPPORTED, by a very narrow margin.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_T_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_t_lunch_effect_2024_validation.py`.

## 1. What was tested

249 usable 2024 trading days (the declared validation block, genuinely out-of-sample from every prior
Discovery-phase exploration of this claim, all of which used only 2020-2023). Model:
`afternoon_ret ~ morning_ret + lunch_range_z + morning_ret × lunch_range_z`, block-bootstrapped significance on
the interaction coefficient (theory predicts negative: higher lunch range weakens the morning-to-afternoon
trend-continuation link).

## 2. Result

**Interaction coefficient: −0.0659, block-bootstrap p = 0.0504, 95% CI = [−0.1995, +0.0000].** Correctly
signed (negative, as the mechanism predicts) and the confidence interval's upper bound sits essentially at
zero — this is a hair's breadth from clearing the pre-registered α=0.05 bar, not a comfortable miss.

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.0504 ≥ 0.05). The pre-registration's own
decision rule is respected without adjustment — a borderline miss is still a miss, and RESEARCH_RULES.md 0.22 is
explicit that "a disappointing result" is never grounds to revisit a decision rule after the fact.

## 3. Why this is still a genuinely informative result, not a clean null

This is the **second independent sample** to produce a same-signed, borderline-significant estimate of this
exact interaction coefficient:

| Sample | n | Interaction coefficient | p (block-bootstrap) |
|---|---|---|---|
| 2020–2023 development block (Discovery-phase, `LUNCH_EFFECT_EVIDENCE_GATHERING.md` §3) | 998 | −0.0743 | 0.0828 |
| **2024 validation block (this trial, formal decision rule)** | **249** | **−0.0659** | **0.0504** |

Two genuinely different, non-overlapping samples, tested with the identical frozen construction, both land
within a narrow band just outside conventional significance, both correctly signed, with comparable coefficient
magnitude (−0.074 vs −0.066). This is a materially different evidentiary picture than either (a) a clean null
that happened to look interesting once, or (b) a real effect that should have cleared significance easily on
two independent looks. It sits precisely in the "plausibly real, genuinely underpowered at this sample size"
category — the same honest, non-manufactured disposition this project has given a small number of other
borderline candidates (Hypothesis F, the 2024 out-of-sample check on H_S) rather than forcing a cleaner
narrative in either direction.

## 4. Disposition

**Formally NOT SUPPORTED per its own pre-registered decision rule — closed as a Phase 5 trial.** Per RESEARCH_RULES.md
0.22, this specific frozen construction and decision rule now joins the closed-hypothesis roster and is not
reopened without one of the six named reopening reasons (a genuinely new dataset extending the corpus beyond
what these two samples already cover is the most plausible future one, consistent with the original Discovery
document's own stated "worth prioritizing for revisit if this project's corpus is ever extended").
**Not** reopened by, and does not itself justify, further immediate variant testing — this project's own
standing instruction against "searching for something, anything, to test next" applies with particular force
now, given the variant budget's remaining scarcity (see §5).

## 5. Variant budget

Trial logged: `hypothesis_id="H_T_lunch_effect_continuation_2024_validation"`, raw trial_id 47, phase 5,
fold "2024 validation block". Per `config/project_config.yaml`'s reconciled genuine-trial accounting (raw
count minus the 3 confirmed-accidental Hypothesis A duplicate re-logs): **genuine cumulative count now 44 of
the declared 45 — 1 trial of budget remains.** Any further new MNQ Phase 5 hypothesis should weigh this
scarcity explicitly, per RESEARCH_RULES.md 0.5/0.19's variant-budget discipline.
