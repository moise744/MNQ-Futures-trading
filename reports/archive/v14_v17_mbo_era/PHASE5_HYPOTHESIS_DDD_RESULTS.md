# Phase 5 — Hypothesis DDD Results: Monday→Tuesday Follow-Through — FALSIFIED, Borderline

**Result: FALSIFIED under the frozen rule, but a genuine near-miss worth recording honestly.** Script:
`scripts/phase5_hypothesis_ddd_monday_tuesday_followthrough.py`.

## 1. Result

n=257, r=−0.1246, p=0.0576, CI=[−0.2461, +0.0031] — misses the 0.05 threshold by a small margin. Direction is
negative (mild reversion — a stronger Monday RTH move tends to be followed by a slightly weaker Tuesday, and
vice versa), the CI's upper bound sits just above zero.

**Decision, applied exactly per the frozen rule: FALSIFIED** (p ≥ 0.05).

## 2. Why this is not being chased further this session

This is a genuine near-miss (unlike some of this session's other borderline results, e.g. QQ's own directional
replication), but two things argue against spending further budget on it right now: (1) it was already tested
on the **full** 2020–2024 combined sample — there is no untouched dev/validation slice left to run a fresh
confirmatory test on the way QQ was tested on 2024 after PP's own dev-block observation; the only remaining
unexamined MNQ data is the 2025 one-shot holdout, which RESEARCH_RULES.md 0.8 reserves for an actual validated
candidate, not a borderline p=0.058 result. (2) the remaining budget (4 trials after this one) is better
reserved for genuinely independent questions than a same-data re-examination of this specific near-miss.

## 3. Disposition

**Closed as FALSIFIED, borderline (RESEARCH_RULES.md 0.17 Category A)** — recorded honestly as a mild, correctly-
directioned-toward-reversion near-miss, not elevated to a finding, not discarded from the record either. If
future data (2025 or beyond) becomes available for genuinely fresh testing, this would be a reasonable
candidate to revisit under RESEARCH_RULES.md 0.22's reopening policy (new external evidence).

## 4. Variant budget

Trial logged: `hypothesis_id="H_DDD_monday_tuesday_followthrough"`, trial_id 84, phase 6. Genuine MNQ trial
count now **81 of 85, 4 remaining.**
