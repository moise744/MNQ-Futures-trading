# Phase 10 — Hypothesis GGGGGGG (TTTTTT's same-day return, joint GEX+VXN filter): CPCV Robustness

**Status: budget-free Stage 2/Phase 10 diagnostic work (RESEARCH_RULES.md 0.14/0.20) on an already-closed hypothesis
(GGGGGGG, NOT SUPPORTED — a genuine near-miss, dev mean=+23.3076pt, p=0.0693, n=191). Not a new hypothesis
test — matches the standard due-diligence check already given to every other near-miss this session.**

## Method

Reused `build_joint_panel` unchanged. Two independent robustness checks on the dev-block series (n=191):

- **Combinatorial path stability (CPCV)**: 8 chronological groups, all C(8,2)=28 possible 2-group
  combinations, each independently tested via `block_bootstrap_mean`.
- **Leave-one-calendar-month-out**: each of the 24 distinct calendar months in the dev-block sample excluded
  in turn.

## Result — a genuinely stable, power-limited near-miss

**CPCV (28 paths)**: 24 of 28 (85.7%) stay correctly signed; 5 of 28 (17.9%) are both correctly signed AND
independently significant on their own quarter-sized sub-sample.

**Leave-one-month-out (24 months)**: **all 24 of 24 (100%) stay correctly signed** — no single month's
removal flips the result negative; 3 of 24 are independently significant on their own reduced sample.

## Interpretation

**A genuinely stable direction, not a fragile artifact of a handful of outlier observations.** The 100%
leave-one-month-out sign-stability is a materially reassuring profile, comparable to the "genuinely stable"
tier already established for several of this session's own strongest findings (though the CPCV significance
rate of 17.9% is more modest than those, e.g. RRRRRR's own 96.4%). Combined with the already-disclosed
year-by-year breakdown (all 4 dev years correctly signed, no reversal), this materially strengthens the
already-stated reading that GGGGGGG's own near-miss reflects a genuine power limitation at n=191, not a
spurious or unstable pattern.

## What does not change

GGGGGGG's own frozen NOT SUPPORTED disposition is unaffected (RESEARCH_RULES.md 0.7/0.20 — a robustness
characterization, not a re-test). Does not reopen TTTTTT's, RRRRRR's, AAAAAAA's, or BBBBBBB's own frozen
dispositions. Not logged against the variant budget. **MNQ variant budget unaffected: 188 of 205 used, 17
remaining.**
