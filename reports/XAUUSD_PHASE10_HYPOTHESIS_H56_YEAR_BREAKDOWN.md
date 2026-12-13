# XAU/USD Phase 10 — Hypothesis H56 Year-by-Year and Leave-One-Year-Out Robustness Diagnostic

**Status: budget-free (RESEARCH_RULES.md 0.14/0.20). NOT a new hypothesis test. NOT logged against the XAU/USD
variant budget (59/65 used, unaffected). Does not reopen or change H56's own frozen NOT SUPPORTED
disposition — this characterizes an already-closed result, matching this project's own established
convention (e.g., the MNQ track's own AAAAA/BBBBB year-breakdown diagnostics).**

## Why this was run

H56 ("buy gold" Google search interest → gold's own forward weekly return) was NOT SUPPORTED, but showed a
genuine near-miss with a stable-or-strengthening pattern across its own two pre-registered blocks (dev
r=+0.1156, p=0.0270; validation r=+0.1283, p=0.0750). Before considering whether any further Trends-based
candidate is worth one of the now-scarce remaining trials, this diagnostic checks whether H56's own
underlying relationship is broadly, consistently present across time, or concentrated in a small number of
unusual periods — directly informing how much weight the near-miss itself should carry.

## Result

**Year-by-year breakdown (pooled dev+validation, n=468, naive Pearson correlation per year, no
block-bootstrap adjustment)**:

| Year | n | r | p |
|---|---|---|---|
| 2014 | 52 | +0.2196 | 0.1178 |
| 2015 | 52 | +0.1060 | 0.4545 |
| 2016 | 52 | **−0.0274** | 0.8473 |
| 2017 | 53 | +0.1965 | 0.1586 |
| 2018 | 52 | +0.2229 | 0.1123 |
| 2019 | 52 | +0.1472 | 0.2977 |
| 2020 | 52 | +0.2308 | 0.0998 |
| 2021 | 52 | +0.2293 | 0.1020 |
| 2022 | 51 | +0.0592 | 0.6801 |

**8 of 9 years are correctly signed (positive)** — only 2016 leans (negligibly) the other way. No single year
individually clears p<0.05, but the direction is remarkably consistent across nearly the entire 9-year span,
not concentrated in one or two anomalous years.

**Leave-one-year-out** (excluding each year in turn from the full pooled sample): **all 9 exclusions remain
positive** (r range +0.048 to +0.105) — the sign never flips regardless of which single year is removed, and
one exclusion (removing 2019) independently reaches significance (p=0.0317).

**A genuinely informative, disclosed nuance**: the naive full-pooled correlation (n=468, r=+0.0678, p=0.1429)
is WEAKER than either of H56's own separately-computed block correlations (dev +0.1156, validation +0.1283).
This is not a contradiction — a pooled linear correlation across two adjacent multi-year regimes can differ
from either sub-period's own correlation when the general level of either variable shifts between periods
(a familiar "Simpson's-paradox-adjacent" pooling effect, not a sign of a computational error) — but it is
disclosed honestly rather than glossed over, since a naive reader might otherwise expect the pooled figure to
simply average the two block results.

## Interpretation

**H56's own relationship is directionally very stable across time** (8/9 years correctly signed, sign never
flips under any single-year exclusion) **but is consistently modest in magnitude and does not clear this
project's own significance bar when analyzed as one pooled sample.** This is a meaningfully more reassuring
profile than a result driven by one or two outlier years would show, but it does not change H56's own frozen
NOT SUPPORTED disposition, and it does not, on its own, justify spending a further trial chasing a different
threshold, sub-period, or construction of this same relationship — doing so now would risk exactly the kind
of post-hoc searching RESEARCH_RULES.md 0.7/0.19 exist to prevent. This diagnostic is recorded as context for any
future session considering this candidate, not as grounds for immediate further action.

## What does not change

H56's own frozen disposition is unaffected (RESEARCH_RULES.md 0.7/0.20 — a robustness characterization, not a
re-test). H57's own frozen disposition (the "sell gold" mirror, decisively null) is likewise unaffected and
not re-examined here. Not logged against the XAU/USD variant budget — **remains 59 of 65 used, 6 remaining.**
