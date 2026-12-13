# Phase 5 — Hypothesis HHHHH Results: Intraday Gold-Shock → MNQ Same-Session Lead-Lag (5-minute)

**Result: NOT SUPPORTED — a clean, decisive null, essentially exact zero, not a near-miss.** Executed exactly
as pre-registered in `reports/PHASE5_HYPOTHESIS_HHHHH_PREREGISTRATION.md`; no definition, threshold, or
decision rule was changed after seeing output. Full script:
`scripts/phase5_hypothesis_hhhhh_gold_leadlag_mnq.py`.

## 1. What was tested

97,786 total paired, genuinely consecutive (5-minute-apart, same-trading-day) RTH windows across gold and MNQ,
2020-2024. Dev-block abnormality threshold (top/bottom 10% of |gold 5-minute return|), frozen from dev data
only: 0.000910 (a ~0.09% 5-minute move). 7,820 of 78,194 dev-block windows qualified as abnormal.

## 2. Result

| Gate | n | Correlation | p | 95% CI |
|---|---|---|---|---|
| **Dev (2020-2023)** | 7,820 | **−0.0055** | **0.7300** | [−0.0339, +0.0262] |

**Essentially exactly zero — not merely non-significant, but a correlation an order of magnitude smaller than
what this project would typically even flag as a "weak lean."** Wrong-signed relative to the predicted
direction (positive), but the magnitude is far too small to characterize as a genuine wrong-signed finding
(unlike, e.g., Hypothesis UUUU's own decisively wrong-signed-and-significant result) — this is noise
fluctuating around zero, with a large, well-powered sample (n=7,820) making that conclusion robust rather than
merely underpowered. Gate 1 failed decisively; validation was correctly never touched.

## 3. Interpretation

**No detectable fast, same-session cross-asset lead-lag relationship between gold and MNQ, at 5-minute
resolution, in either direction — even restricting specifically to abnormally large gold moves.** This
contrasts informatively with the already-established daily-resolution finding (H_KKK: gold's daily return
predicts MNQ's own NEXT-DAY return, positively, wrong-signed relative to that trial's own safe-haven
prediction but a real, if modest, next-day relationship) — the two results together suggest that whatever
shared-driver relationship exists between gold and MNQ operates on a slower (day-to-day) timescale, not a fast
intraday one. A plausible, undecided explanation, not established here: any genuine fast cross-asset reaction
lag is most likely already arbitraged away well within a 5-minute window by fast, liquid cross-asset trading
systems — consistent with, not contradicting, this project's own repeatedly-applied staleness-gate reasoning
for well-known, easily-implementable techniques.

## 4. Disposition and next steps

**H_HHHHH is closed** at this specification. Per RESEARCH_RULES.md 0.7, this null does not license trying a different
window length (e.g. 1-minute or 15-minute instead of 5-minute) or a different abnormality threshold as a
response to this specific result — any such variant would be a new, independently motivated, separately
pre-registered hypothesis (0.19). Does not reopen or affect H_KKK's, CCCCC's, or DDDDD's own frozen
dispositions (0.7/0.22) — this closes only this specific fast-intraday-lead-lag construction.

## 5. Variant budget

1 trial logged (`H_HHHHH_gold_leadlag_5min_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 137/155.**
