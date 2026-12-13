# Phase 5 — Hypothesis S Results: Market Profile Value Area Breakdown Rejection (5-Day Horizon)

**Result: SUPPORTED under the pre-registered single-condition decision rule. Falls just short of the stricter,
project-wide deflated Sharpe (DSR) bar.** Both facts are reported together — neither is the whole picture alone.

## 1. Result against the pre-registered decision rule

n=171 effective (non-overlapping) bets, mean **+84.96 pts**, p=**0.0044** (block-bootstrap), CI=[+26.52,+142.66].
Significant (α=0.05, positive): yes. Material (>2.0 pt floor, by 42x): yes. **Both sub-conditions met — H_S is
SUPPORTED**, using a bet count that was correctly de-clustered from the start (§0 of the pre-registration),
not discovered as a post-hoc fix.

## 2. Regime breakdown (descriptive, per pre-registration §5)

| Year | n | Mean | p |
|---|---|---|---|
| 2020 | 40 | +111.57 | 0.094 |
| 2021 | 42 | +121.56 | **0.002** |
| 2022 | 46 | **−3.58** | 0.950 |
| 2023 | 43 | +119.17 | **0.032** |
| ex-2020 | 131 | +76.83 | **0.020** |

**2022 recurs as the weak point flagged in §0 of the pre-registration** — essentially flat, not significantly
different from zero, the only year without a clear positive effect. The stated hypothesis for why (2022's
sustained bear trend may have given genuine downside breakdowns real follow-through, unlike the more typical
two-sided/range-bound conditions in other years) remains untested — this report does not resolve it, only
confirms the pattern recurs under the corrected methodology. Every other year, and the ex-2020 aggregate, is
directionally positive; three of five rows are individually significant.

## 3. Project-wide deflated Sharpe (RESEARCH_RULES.md §0.5)

Annualized Sharpe: **1.467**. Run through this project's aggregate PSR/DSR script
(`scripts/phase5_aggregate_dsr_analysis.py`) across all 40 genuine, de-duplicated trials in this project's
Phase 5 history (A through S): **DSR = 0.9042** — the probability this result's Sharpe exceeds the expected
*maximum* Sharpe that 40 independent trials would produce by pure chance alone, under a true null.

**This is below the conventional DSR > 0.95 bar** ("does not support a real effect" by that specific,
stricter, multiple-testing-corrected standard) — **but it is the highest DSR this project has ever produced**,
across every Phase 5 and MBO-era hypothesis tested since this project began (previous best: Hypothesis D,
DSR = 0.7682, from `PHASE5_AGGREGATE_DSR_ANALYSIS.md`).

**Why both §1 and §3 are reported, not just whichever looks better**: §1 is this specific hypothesis's own
pre-registered test, evaluated on its own terms (as every other Phase 5 hypothesis has been). §3 asks a
different, stricter question — accounting for the fact that this is the *best of 40 things tried*, is it still
distinguishable from luck? A single hypothesis can honestly clear the first bar and fall just short of the
second; that is exactly what deflation is for, and reporting only §1 would misrepresent how much confidence
this result actually deserves.

## 4. Outstanding limitations (carried forward from Hypothesis R, not resolved by this narrower test)

- Same 2020-2023 development block the mechanism was discovered on; 2024 validation block and 2025 holdout
  remain untouched, reserved for eventual strategy-level validation.
- No transaction-cost modeling yet (likely immaterial at ~$170+ per-bet average move, unverified).
- The 2022 weak point is unexplained, only re-confirmed.
- The staleness concern (Market Profile is decades-old, well-known among professional futures traders) is
  unresolved — flagged explicitly in the pre-registration, not newly raised here.

## 5. Disposition

**H_S is the strongest result this project has produced in its own Phase 5 history** — supported on its own
pre-registered terms, and the closest any result has come to clearing the project-wide deflated-Sharpe bar,
without quite reaching it. This is genuinely different from every one of the ten candidates tested earlier this
session, all of which failed cleanly. It is not a validated, deployable strategy: the DSR shortfall, the 2022
weak point, the untouched holdout, and the staleness concern are all real, stated reasons for caution, not
formalities.

**Variant budget now at 45/45** — the declared Phase 5-9 ceiling (`PHASE2_SPLIT_DESIGN_AND_VARIANT_BUDGET.md`
§3), reached, not silently exceeded. Per that document, this is a planning discipline, not a hard technical
stop, but continuing to generate new Phase 5 hypotheses from here should be a deliberate decision (raising the
declared budget, with the DSR-deflation consequences that implies), not an unexamined default.

**Recommended next step, consistent with the research pipeline (RESEARCH_RULES.md §4)**: rather than a new Phase 5
hypothesis, move toward Phase 6 (regime/condition discovery — specifically investigating the 2022 mechanism
directly, since it is now this project's best-evidenced open question) and Phase 7 (transaction-cost-inclusive
execution research) on this specific, narrowly-scoped result — the natural continuation of "keep hunting" is no
longer generating new candidates from scratch, but rigorously developing the one candidate that has actually
earned it.
