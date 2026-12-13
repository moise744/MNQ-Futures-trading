# Phase 10 — Hypotheses AAAAAAA and BBBBBBB (VXN → opening/closing 30-min range): CPCV Robustness

**Status: budget-free Stage 2/Phase 10 diagnostic work (RESEARCH_RULES.md 0.14/0.20) on two already-closed, already-
SUPPORTED hypotheses. Not a new hypothesis test, not logged against the MNQ variant budget (184/185 used, 1
remaining, unaffected). Matches this project's own established convention of running this check on every
formally SUPPORTED finding (RRRRRR, and the earlier ZZZZZZ/LLLLLL near-misses).**

## Method

Reused each hypothesis's own already-frozen construction exactly (RESEARCH_RULES.md 0.11). Two independent robustness
checks on each hypothesis's own pooled dev+validation panel:

- **Combinatorial path stability (CPCV)**: 8 chronological groups, all C(8,2)=28 possible 2-group
  combinations, each independently tested via `block_bootstrap_correlation`.
- **Leave-one-calendar-month-out**: each of the 60 distinct calendar months in the combined sample excluded in
  turn.

## Result — exceptional robustness for both, matching or exceeding this project's strongest findings

| Hypothesis | Pooled n | Pooled r | CPCV correctly-signed | CPCV sig+correct | Leave-one-out sig+correct | LOO r range |
|---|---|---|---|---|---|---|
| **AAAAAAA** (opening) | 1,256 | +0.3981, p=0.0000 | 28/28 (100%) | 27/28 (96.4%) | 60/60 (100%) | [+0.3459, +0.4220] |
| **BBBBBBB** (closing) | 1,245 | +0.4698, p=0.0000 | 28/28 (100%) | 26/28 (92.9%) | 60/60 (100%) | [+0.3360, +0.4878] |

**Both hypotheses show every single leave-one-out exclusion (all 60 of 60 calendar months, for each) staying
both correctly signed and independently significant** — matching the "genuinely stable" tier already
established for RRRRRR's own comparable diagnostic (100%/96.4%) and the FOMC decision-vs-minutes family's own
celebrated 100% leave-one-out result. **CPCV path stability is equally strong**: every one of the 28
combinatorial 2-group paths for both hypotheses lands on the correct sign, with the large majority (92.9-96.4%)
also independently significant on their own quarter-sized sub-sample.

## Interpretation

This decisively confirms both VXN-based findings are genuinely, robustly real — not fragile, not driven by a
handful of outlier months or an unstable combinatorial sub-sample. Combined with the already-disclosed dev/
validation comparison (AAAAAAA essentially flat, BBBBBBB genuinely attenuated but still decisive), the full
robustness picture is: **AAAAAAA is this project's single most stable volatility-forecasting construction to
date** (tightest dev/validation match AND top-tier combinatorial robustness); **BBBBBBB is also genuinely
robust internally, even though its own dev-to-validation point estimate shows more attenuation than AAAAAAA's
own** — the two are not in tension: a relationship can show real internal stability across sub-samples of the
combined 2020-2024 history while also showing a genuine, disclosed shift in strength between the dev and
validation eras specifically.

## What does not change

Neither hypothesis's own frozen ★ SUPPORTED ★ disposition is affected (RESEARCH_RULES.md 0.7/0.20 — a robustness
characterization, not a re-test). Not logged against the MNQ variant budget. **MNQ variant budget unaffected:
184 of 185 used, 1 remaining.**
