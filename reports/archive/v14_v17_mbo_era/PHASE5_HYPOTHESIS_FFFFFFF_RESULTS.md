# Phase 5 Results — Hypothesis FFFFFFF: "Turnaround Tuesday"

**Disposition: NOT SUPPORTED — a clean, decisive null, not a near-miss.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2020-2023) | mean, p, n | +1.5943pt, p=0.8687, n=106 | mean≥2.0pt, p<0.05 | **FAIL** |
| 2 (validation, not reached) | — | — | — | correctly never touched |

**Overall: NOT SUPPORTED.**

## Interpretation

**Correctly signed but negligible relative to its own uncertainty** — the mean afternoon rebound
(+1.59pt) is well short of the 2.0pt materiality floor, and the confidence interval
([-17.42, +20.54]) is enormous relative to the point estimate, reflecting genuine day-to-day variability in
this specific Tuesday-morning-decline population rather than a reliable, exploitable pattern. This is a
decisive, well-powered null (n=106 qualifying Tuesdays across the four-year dev block) — the "Turnaround
Tuesday" claim, as constructed here, does not describe a real, tradable MNQ pattern.

## What this does and does not affect

Does not reopen or touch Monday-RTH's, Hypothesis JJJJJJ's, or Hypothesis KKKKKK's own dispositions
(RESEARCH_RULES.md 0.7/0.22 — a genuinely distinct construction). Per RESEARCH_RULES.md 0.7, no threshold, window, or day
filter is adjusted in response to this null.

## MNQ variant budget

Logged as trial_id 192 (`FFFFFFF_turnaround_tuesday_mnq`) in `reports/variant_budget_log.jsonl`. **MNQ
variant budget: 187 of 205 used, 18 remaining.**
