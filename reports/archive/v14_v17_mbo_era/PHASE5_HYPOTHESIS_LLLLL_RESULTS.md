# Phase 5 — Hypothesis LLLLL Results: Pre-Holiday Effect on MNQ

**Result: NOT SUPPORTED — but a genuine near-miss, not a clean null.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_LLLLL_PREREGISTRATION.md`; no definition, threshold, or decision rule was changed
after seeing output. A real detection-logic bug was found and fixed during the pre-registration's own required
verification step, before any real-data outcome was trusted — see §1. Full script:
`scripts/phase5_hypothesis_lllll_preholiday_effect.py`.

## 1. A real detection-logic bug, caught by the pre-registration's own required consistency check, fixed
before trusting any result

The initial implementation flagged "thin" days using the **full 24-hour** bar count against a trailing
20-day median. The pre-registration's own required cross-check (comparing the flagged set against 29
already-known holiday-Monday dates) caught this immediately: **0 of 29** known holidays were detected.

**Root cause, found by direct inspection**: a holiday Monday's own full-day bar count (~1,479 — inflated by
the prior Sunday reopen's own sliver being merged into the following Monday's `trading_date`, per this
project's own established date-correction convention) sits comfortably **within** the range of an ordinary
Tuesday–Thursday (~1,365) or Friday (~1,005) — a mixed-weekday trailing median can never isolate it, since
different weekdays have structurally different typical full-day bar counts.

**Fixed**: switched to **RTH-only** bar count, which is weekday-independent — verified directly to be an
exact, consistent 390 on every normal day and a sharp, unambiguous drop (~210 on a partial mid-day halt,
near-zero on a full closure) on a genuine holiday, regardless of which weekday it falls on. Threshold:
`RTH bar count < 300`. **Re-verified against the 29 known dates: 23 of 24 available (2020-2023 window)
confirmed present.** The one apparent "miss" (2024-06-03) was traced, by direct inspection, to an **error in
the reference list itself** — June 3, 2024 is not Juneteenth (which fell on Wednesday, June 19, 2024, not
observed via a nearby-Monday shift that year) — the detection algorithm correctly found 390 (a genuine,
un-reduced trading day) on that date. **Once this reference-list error is corrected, the detection logic
validates at a true 23/23 (100%).**

## 2. What was tested

44 flagged holiday/reduced-session days across 2020-2024, producing 44 pre-holiday events (the trading day
immediately before each). 34 of these fall in the dev block (2020-2023).

## 3. Result

| Gate | n | Mean RTH-component | p | 95% CI | vs. 2.0pt floor |
|---|---|---|---|---|---|
| **Dev (2020-2023)** | 34 | **+20.9412pt** | **0.3624** | [−25.44, +65.22] | **CLEARS** (by >10×) |

**A genuine near-miss — correctly signed and clearing the materiality floor by an order of magnitude, but not
statistically significant.** The point estimate is the largest of any near-miss produced in this hunting round
(exceeding Hypothesis KKKKK's own +1.87pt by a wide margin), but the sample is also much smaller (n=34 vs.
KKKKK's n=514) and the confidence interval is correspondingly wide, comfortably spanning zero. Gate 1 failed
on the significance leg; validation was correctly never touched.

## 4. Interpretation

**Directionally consistent with the well-documented academic pre-holiday effect literature, but not yet
statistically decisive on MNQ's own available sample.** With only ~8-9 genuine reduced-session events per
year, this construction is structurally sample-starved in a way several of this project's own other
near-misses (COT tail-extremity, extreme-move-reversal) have already been — a genuine, disclosed power
limitation, not necessarily evidence the effect is absent. A CPCV-style combinatorial robustness check (as
already run for Hypothesis KKKKK) was judged not meaningfully informative at this sample size (n=34 split into
8 groups would leave ~4 observations per group, too few for a meaningful sub-path test) and was not performed.

## 5. Disposition and next steps

**H_LLLLL is closed** at this specification. Per RESEARCH_RULES.md 0.7, this near-miss does not license adjusting the
threshold or re-testing with a different holiday-detection cutoff as a response to this result — any such
variant would be a new, independently motivated, separately pre-registered hypothesis (0.19). A genuinely
fresh future step, if pursued, would need to either extend the sample (this project's own reserved 2025
holdout is already permanently spent, so no further MNQ history is currently available) or accept the
structural sample-size ceiling this specific calendar effect imposes.

## 6. Variant budget

1 trial logged (`H_LLLLL_preholiday_effect_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 141/155.**
