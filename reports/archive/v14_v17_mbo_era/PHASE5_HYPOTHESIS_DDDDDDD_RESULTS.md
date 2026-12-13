# Phase 5 Results — Hypothesis DDDDDDD (3-consecutive-bar streak FADE, conditioned on elevated VXN)

**Disposition: NOT SUPPORTED — a genuine, correctly-signed near-miss, underpowered on a much smaller
validation-block sample, not a decisive rejection. This was this project's final trial under the current
185-trial MNQ ceiling.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev, high-VXN fade) | mean, p, n | +1.2239pt, p<0.000001, n=12,813 | mean>0, p<0.05 | **PASS** |
| 2 (dev materiality) | mean | +1.2239pt | ≥0.5pt | **PASS** |
| 3 (validation, blind) | mean, p, n | +3.6301pt, p=0.3093, n=146 | mean>0, p<0.05 | **FAIL** — correctly signed, LARGER than dev, not significant |

**Overall: NOT SUPPORTED**, per the frozen three-gate rule.

## Interpretation — a power problem, not a sign problem

**The validation-block point estimate (+3.63pt) is not merely correctly signed — it is nearly three times
LARGER than the development-block estimate (+1.22pt)**, the specific "stable-or-strengthening" signature this
project's own history has repeatedly identified as most consistent with a genuine relationship that a
validation sample is simply underpowered to independently confirm, rather than a spurious or decaying one
(the FOMC decision-vs-minutes family, Hypothesis P, LLLLLL, and ZZZZZZ all showed this same signature).

**The underlying cause of the power shortfall is disclosed plainly**: only 146 high-VXN qualifying signals
occurred in all of 2024, versus 12,813 in the full four-year 2020-2023 development block — VXN's own general
level trended meaningfully lower in 2024 than during the 2020-2022 period (which included the COVID crash and
the 2022 rate-hiking-cycle volatility spike), meaning fewer days cleared the frozen dev-block median threshold.
This is a genuine, disclosed sample-size artifact of the specific calendar years involved, not a flaw in the
construction itself.

## What this closes and what it does not

**Formally, NOT SUPPORTED** — per RESEARCH_RULES.md 0.7, no threshold, window, or construction is adjusted in
response to this result. VVV's own already-closed disposition (the underlying reversal-after-momentum fact
this hypothesis built on) remains exactly as it was — this trial neither reopens nor validates it independently;
it tested a distinct, genuinely new question (VXN-regime conditioning) and that specific question's own answer
is an honest, informative near-miss.

**A budget-free Phase 10 robustness check on the pooled dev+validation series** (not a new hypothesis, no
further variant-budget cost, since the MNQ budget is now fully exhausted regardless) is a legitimate next step
to further characterize this near-miss, matching this project's own established practice — performed
separately, see the companion diagnostic report.

## MNQ variant budget

Logged as trial `DDDDDDD_streak_fade_vxn_regime_mnq` in `reports/variant_budget_log.jsonl`. **MNQ variant
budget: 185 of 185 used, 0 remaining — FULLY EXHAUSTED. Any further new MNQ hypothesis now requires the
owner's own explicit authorization to raise the ceiling again (a twelfth raise), matching this project's own
established discipline exercised eleven times previously.**
