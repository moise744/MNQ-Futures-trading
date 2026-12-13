# Phase 5 — Hypothesis JJJJJ Results: Friday RTH Effect on MNQ

**Result: NOT SUPPORTED — a clean, decisive null.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_JJJJJ_PREREGISTRATION.md`; no definition, threshold, or decision rule was changed
after seeing output. Full script: `scripts/phase5_hypothesis_jjjjj_friday_rth.py`.

## 1. Result

| Gate | n | Mean RTH-component | p | 95% CI | vs. 2.0pt floor |
|---|---|---|---|---|---|
| **Dev (2020-2023)** | 202 | **+0.9950pt** | **0.8924** | [−20.72, +23.72] | short |

Both the point estimate and the p-value are decisively unfavorable — the mean sits well below half the
materiality floor, and the confidence interval is wide and centered near zero. Gate 1 failed outright;
validation was correctly never touched.

## 2. Interpretation

**Completes the natural early/mid/late-week comparison this project's own discovery chain implicitly
raised**: Monday's own RTH session shows a real, validated directional drift (the deployed Monday-RTH
strategy); Wednesday's own analogous RTH session shows none (Hypothesis XX); Friday's own analogous RTH
session shows none either. **The Monday effect appears genuinely specific to the start of the trading week,
not a general "any weekday's RTH session drifts" phenomenon** — consistent with, and further strengthening,
the already-disclosed working mechanism hypothesis for Monday-RTH (systematic weekly-rebalancing flow and a
"fresh week" positioning effect concentrated specifically at the week's own open, `STRATEGY_DETAILS.md` §1) —
a mechanism that has no obvious reason to also apply to Wednesday or Friday, and, tested directly now, does
not.

## 3. Disposition and next steps

**H_JJJJJ is closed** at this specification. Per RESEARCH_RULES.md 0.22, this null does not reopen Wednesday's own
already-closed Hypothesis XX, nor does it affect Monday-RTH's own frozen, deployed status. Thursday's own RTH
effect remains the one technically-untested day of the standard five-day week — named honestly as a
remaining gap, not pursued in this same round given the now-complete early/mid/late-week picture already
makes a Thursday-specific effect look unlikely on priors, and per the owner's own explicit "do not force an
edge" instruction, a weekday not yet tested is not, by itself, sufficient motivation to spend a trial without
a stronger, independent reason to expect a different result there specifically.

## 4. Variant budget

1 trial logged (`H_JJJJJ_friday_rth_effect_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 139/155.**
