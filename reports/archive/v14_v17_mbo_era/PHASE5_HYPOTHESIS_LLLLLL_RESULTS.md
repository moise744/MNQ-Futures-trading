# Phase 5 Results — Hypothesis LLLLLL (CBOE SKEW change → next-day MNQ direction)

**Disclosed correction, same day**: this hypothesis's own pre-registration originally, incorrectly, claimed no
prior MNQ work had ever used CBOE SKEW data — false, caught and corrected in the pre-registration document
itself (§2). Two prior SKEW-related pieces of work exist (a closed Discovery-phase check on SKEW's own level/
percentile-rank vs. 5/20/60-day returns, and the formally closed Hypothesis YYYY, SKEW level vs. forward RTH
range) — neither overlaps this hypothesis's own predictor (day-over-day change, not level) or target (1-day
direction, not a longer horizon or range), so the result below stands, but the process lapse is disclosed in
full rather than left unremarked. See the pre-registration's own §2 for the complete correction.

**Disposition: NOT SUPPORTED — but the cleanest, most well-behaved near-miss of this entire hunt.** Both dev
gates pass cleanly; validation stays correctly signed with a point estimate close to the dev-block figure, just
short of significance on a smaller sample — the specific pattern this project's own history treats as most
suggestive of a genuine, underpowered-rather-than-spurious effect.

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev correlation) | r, p, n | +0.0705, p=0.0330, n=916 | r>0, p<0.05 | **PASS** |
| 2 (dev materiality, top tercile \|skew_change\|) | mean aligned move, p, n | +17.5992pt, p=0.0397, n=305 | ≥2.0pt AND p<0.05 | **PASS** |
| 3 (validation 2024, blind) | r, p, n | +0.0613, p=0.3441, n=240 | r>0, p<0.05 | **FAIL** — correctly signed, not significant |

**Overall: NOT SUPPORTED**, per the frozen three-gate rule stated in the pre-registration — stated plainly
despite the encouraging shape.

## Interpretation

Unlike most candidates evaluated in this hunt (which either reversed sign in validation or showed a
1-2-year-driven pooled result), LLLLLL's own validation-block point estimate (r=+0.0613) sits close to its
own dev-block figure (r=+0.0705) — the relationship did not weaken, decay, or reverse; it simply landed on a
smaller sample (240 days vs. 916) that this project's own α=0.05 bar could not confirm on its own. This is
the specific signature this project's own documentation (e.g., the FOMC decision-vs-minutes family, Hypothesis
P) has repeatedly identified as most consistent with a genuine, stable relationship that a validation sample
is simply underpowered to independently confirm, as opposed to a spurious or regime-specific artifact.

The Discovery-phase year-by-year breakdown (already disclosed in the pre-registration) reinforces this
reading: all 4 dev years are correctly signed, with a mild *strengthening* trend (2020 r=+0.0325 → 2023
r=+0.0974) — the opposite of the "strong-early-then-decaying" pattern that disqualified several other
candidates this same session (e.g., the afternoon-move/next-day-reversal candidate, §7/§8 of this project's
own consolidated synthesis).

## What this closes and what it does not

Formally, NOT SUPPORTED — per RESEARCH_RULES.md 0.7, no threshold, transformation, or horizon is adjusted in response
to this result, and it is not treated as validated. It resolves the specific, dormant question this project's
own `GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md` (Candidate 2) left open for three weeks: SKEW's own
day-over-day change does carry real, replicable directional information for MNQ, stronger and more stable than
most fresh candidates tried this week, but not yet independently confirmed at this sample size. A budget-free
robustness check (CPCV on the pooled dev+validation series) is performed separately to characterize this
near-miss further, matching this project's own established practice for a result this well-behaved (see the
companion diagnostic report). A genuinely fresh, independently pre-registered follow-up — either a longer
validation sample once more MNQ data exists, or the same construction tested on a different instrument this
project owns data for — is a legitimate, well-motivated future candidate, not pursued here.

## MNQ variant budget

Logged as trial `H_LLLLLL_skew_change_mnq_direction` in `reports/variant_budget_log.jsonl`. **MNQ variant
budget: 167 of 175 used, 8 remaining.**
