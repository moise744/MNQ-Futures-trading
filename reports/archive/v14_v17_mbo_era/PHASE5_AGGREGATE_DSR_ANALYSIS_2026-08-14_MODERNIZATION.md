# Aggregate DSR Script Modernization (2026-08-14) — Three Bugs Fixed, One Disclosed Not Fully Audited

Found stale while validating the Monday-RTH assembled strategy
(`reports/PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md`): `scripts/phase5_aggregate_dsr_analysis.py` had not
been updated since v17.4/v17.8 and would raise `ValueError` on any trial logged since (its own loud-failure
design working exactly as intended, not a silent bug). Engineering/reproducibility maintenance per RESEARCH_RULES.md
0.11 — not a new hypothesis test, no variant-budget cost.

## What was fixed, each individually verified before trusting it

1. **`YEARS_BY_SPLIT` extended** for two new fold strings (`"2020-2024 combined (dev+validation)"` = 5.0 years;
   `"2020 MBO (7 usable days)"` = 7/252 years), plus a new `SPECIAL_CASE_YEARS_BY_TRIAL_ID` override for the
   FFF-LLL rates/macro family, whose shared fold string is genuinely ambiguous by string alone.
2. **Trial 91 (H_JJJ)'s pooled return_series replaced** with a genuinely sequential, 2024-validation-only
   series — using the original would have reintroduced the exact pooled-vs-sequential P&L bug this project
   already found and corrected project-wide this session.
3. **Trial 67 (H_MM) excluded as not-annualizable** — a 7-day sub-minute microstructure diagnostic, not a
   repeatable daily strategy; annualizing it produced an implausible SR_ann=-24.9, caught via this project's own
   "verify via boundary case" discipline before being trusted.

## What was found but NOT fixed — disclosed, not absorbed

A fourth, deeper issue: `n_bets` is not used consistently across the ~82-trial ledger. For some trials it
correctly represents a genuine independent-bet count (trial 39, H_N, `n_bets=5` alongside a 293-row daily
sub-series). For others it appears to be an overlapping correlation-testing window count mistaken for a bet
count (trial 74, H_TT — already-closed NOT SUPPORTED — whose `n_bets=233` looks like its raw 5-day-forward
sample size, not a ~50/year sequential bet count, inflating its SR_ann to 2.712 and making it this run's new
best-observed trial). **This was not audited across the full ledger.** Doing so is a real, separate, larger
task — flagged here as a disclosed follow-up, not performed now to avoid further scope creep on what began as
a Monday-RTH validation pass.

## Current output

Project-wide DSR = **0.8989** (best trial H_TT, SR_ann=2.712) — a meaningfully improved, no-longer-crashing
figure, but **not a fully audited, final number** given the disclosed n_bets issue above. Older historical
citations of 0.6975 (v17.4) and 0.621077 (v17.8) elsewhere in this project are **not retroactively rewritten**
by this entry — this project's own append-only, non-retroactive convention (same as the trial log itself)
treats them as accurate statements of what was computed at the time, not as claims still being made today.

## Why this was NOT used to re-benchmark Monday-RTH

Applying this project-wide figure to the Monday-RTH candidate specifically would be methodologically awkward:
four of the 82 benchmark trials (PP/QQ/RR/UU) are Monday-RTH's own precursor trials, so including them in the
"other trials" population violates DSR's independent-trials assumption. `PHASE10_MONDAY_RTH_EFFECT_FULL_
VALIDATION.md`'s own thread-level DSR (7 looks specific to that discovery chain, 0.9378) remains the more
honest figure for that candidate — this project-wide number is a separate, general-purpose infrastructure
artifact, not a replacement for it.

## Variant budget / holdout accounting

Not logged against the MNQ variant budget (89/95, 6 remaining, unaffected) — engineering maintenance on
already-closed trials' own aggregate analysis, not a new hypothesis test. The 2025 holdout is unaffected.
