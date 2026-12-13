# Phase 5 Results — Hypothesis HHHHHHH: Philadelphia Fed Manufacturing Index, Growth Channel on MNQ

**Disposition: NOT SUPPORTED — wrong-signed, a decisive rejection of the growth-channel direction, not a
near-miss.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2020-2023) | r, p, n | -0.1506, p=0.8465 (one-tailed positive), n=48 | r>0, p<0.05 | **FAIL** |
| 2 (validation, not reached) | — | — | — | correctly never touched |

**Overall: NOT SUPPORTED.**

## Interpretation

The Philly Fed's own manufacturing-activity survey shows a wrong-signed relationship with MNQ's own forward
monthly return over the development block — higher manufacturing activity readings are, if anything, mildly
associated with WEAKER subsequent MNQ returns, the opposite of the growth/earnings-channel mechanism
predicted. This mirrors, rather than contradicts, this project's own broader pattern this session: several
growth-channel-motivated macro predictors (CFNAI/MMMMM, this one) have failed on their own predicted sign,
while discount-rate-channel predictors have generally shown more traction (albeit with their own instability
issues, per the FFF/GGG/HHH/OOO/PPP family).

## What this does and does not affect

Does not reopen or touch MMMMM's own frozen disposition (a genuinely different data source, RESEARCH_RULES.md
0.7/0.22). Per RESEARCH_RULES.md 0.7, no threshold, lag, or channel-sign reversal is tested in this same trial — a
fresh, independently pre-registered discount-rate-channel version of this predictor (if a plausible mechanism
exists) would be a distinct future candidate, not adopted here.

## MNQ variant budget

Logged as trial `H_HHHHHHH_phillyfed_growth_channel_mnq` in `reports/variant_budget_log.jsonl`. **MNQ variant
budget: 189 of 205 used, 16 remaining.**
