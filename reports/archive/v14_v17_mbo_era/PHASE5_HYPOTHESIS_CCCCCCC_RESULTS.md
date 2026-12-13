# Phase 5 Results — Hypothesis CCCCCCC (last-7-minute closing momentum-continuation, Kathy Lien seed #166)

**Disposition: NOT SUPPORTED — a correctly-signed validation-block near-miss, exactly consistent with the
decay pattern this hypothesis's own pre-registration disclosed and flagged in advance.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev correlation) | r, p, n | +0.1965, p<0.000001, n=998 | r>0, p<0.05 | **PASS** |
| 2 (dev materiality, top quartile \|first_move\|) | aligned mean, p, n | +4.9363pt, p=0.0038, n=251 | ≥2.0pt AND p<0.05 | **PASS** |
| 3 (validation 2024, blind) | r, p, n | +0.0890, p=0.1613, n=249 | r>0, p<0.05 | **FAIL** — correctly signed, not significant |

**Overall: NOT SUPPORTED**, per the frozen three-gate rule.

## Interpretation — exactly the disclosed decay pattern, not a surprise

The pre-registration's own §"Construction" explicitly flagged, in advance, a genuine year-by-year decay in the
development block: 2020 (r=+0.3678, p=0.0000) and 2021 (r=+0.2901, p=0.0000) both strongly significant; 2022
(r=+0.0580, p=0.3613) and 2023 (r=+0.1045, p=0.1006) both weak. **The validation-block result (r=+0.0890,
p=0.1613) sits squarely within the already-weak 2022-2023 range, not below it** — this is not a surprising
collapse but the continuation of a pattern already disclosed before validation was ever touched. The
mechanism's own strength in 2020-2021 (the COVID-crash and immediate post-crash period, both unusually
high-volatility, high-participation eras) plausibly reflects genuinely stronger market-on-close institutional
flow signal-to-noise during those specific years — a plausible, undecided explanation, not tested further here
(RESEARCH_RULES.md 0.7).

## What this is, and is not

**This is a genuine, informative negative result, not a wasted trial.** It tested this project's first
genuinely short-horizon (few-minute), directional, sourced candidate — directly relevant to the standing
scalp-execution search (RESEARCH_RULES.md §0.25) — and found real, mechanism-consistent structure in the earlier
development years that did not carry through to genuinely blind, more recent data with sufficient strength to
formally validate. Unlike several other candidates this session (VXN-change, the same-day trend-continuation
check), this was NOT a single-year-driven artifact — two of four development years were independently strong
— but the specific mechanism's own signal-to-noise ratio appears to have genuinely weakened in the more
recent regime, a real and disclosed limitation rather than a construction flaw.

## What does not change

Hypotheses AAAAAAA and BBBBBBB's own frozen SUPPORTED dispositions are entirely unaffected. Not chased with a
different window, split time, or materiality threshold in response to this result (RESEARCH_RULES.md 0.7) — a
genuinely fresh, independently pre-registered follow-up restricted to a more recent sub-period, or using a
different closing-window width, would be a legitimate distinct future candidate, not pursued here given the
now-critical scarcity of the remaining budget.

## MNQ variant budget

Logged as trial `CCCCCCC_last7min_closing_continuation_mnq` in `reports/variant_budget_log.jsonl`. **MNQ
variant budget: 184 of 185 used, 1 remaining — the final trial under the current ceiling. Any further new MNQ
hypothesis after this requires the owner's own explicit authorization to raise the ceiling again.**
