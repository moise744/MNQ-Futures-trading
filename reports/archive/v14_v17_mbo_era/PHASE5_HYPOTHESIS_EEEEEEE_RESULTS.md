# Phase 5 Results — Hypothesis EEEEEEE: RTH-Only Day-to-Day Return Autocorrelation (Mean Reversion)

**Disposition: NOT SUPPORTED — Gate 1 fails on the more rigorous, block-bootstrapped significance test, a
genuinely informative methodological finding: the naive Pearson correlation disclosed in Hypothesis WWWWW's
own pre-registration overstated this pattern's significance once properly accounted for.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2020-2023) | r, p, n | -0.0645, p=0.0770, n=1,030 | r<0, p<0.05 | **FAIL** — a genuine near-miss |
| 2 (validation, not reached) | — | — | — | correctly never touched |

**Overall: NOT SUPPORTED.**

## Interpretation

**The point estimate exactly reproduces the already-disclosed Discovery-phase observation** (r=-0.0645,
matching WWWWW's own pre-registration to the fourth decimal place, confirming the construction was correctly
reused verbatim per RESEARCH_RULES.md 0.11). **The p-value, however, differs materially**: WWWWW's own disclosure
reported p=0.0387 via a plain `scipy.stats.pearsonr` test; this trial's own `block_bootstrap_correlation`
(block_size=5, this project's own standard tool, accounting for residual daily autocorrelation) returns
p=0.0770 — a genuine near-miss, not a clear pass.

**This is a real, disclosed methodological lesson, not a construction error**: a naive Pearson correlation
test on a daily-cadence financial return series can understate the true uncertainty relative to a properly
block-bootstrapped test, when the underlying series carries even mild residual autocorrelation — exactly the
reason this project's own standard practice (used throughout this session's other hypotheses) is to use
`block_bootstrap_correlation`/`block_bootstrap_mean` rather than a raw scipy significance test for this kind
of data. WWWWW's own already-closed disposition is unaffected (it never relied on this specific p-value as its
own gate — it used the VWAP-relative predictor as its own primary test, which independently failed on
validation regardless).

**Per RESEARCH_RULES.md 0.7, no threshold, block size, or lag structure is adjusted in response to this near-miss.**
The underlying academic mechanism (day-to-day reversion in aggregate RTH index returns) is not decisively
falsified — it remains a genuine near-miss on the more conservative test, consistent with this project's own
broader finding that MNQ short-horizon signals lean toward reversal rather than continuation — but does not
independently clear this project's own significance bar on its own terms.

## What this does and does not affect

Does not reopen or touch WWWWW's, H_NN's, or the overnight-reversal evidence-gathering's own dispositions
(RESEARCH_RULES.md 0.7/0.22 — a distinct, additive question was tested, not a re-specification of any of them).

## MNQ variant budget

Logged as trial_id 191 (`EEEEEEE_rth_ar1_reversion_mnq`) in `reports/variant_budget_log.jsonl`. **MNQ variant
budget: 186 of 205 used, 19 remaining.**
