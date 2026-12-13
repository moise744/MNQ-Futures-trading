# MNQ Phase 5 — Hypothesis LLL Results: NOT SUPPORTED — Clean Null, No Relationship Found

**Result: NOT SUPPORTED — a clean, decisive null, not a near-miss.** WTI crude oil's daily change shows
essentially zero relationship with MNQ's own return, even at the top-quartile magnitude threshold.
Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_LLL_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_lll_oil_inflation_mnq.py`. **First trial this session to compute Gate 2 on a
genuinely sequential, non-overlapping trade sample from the start**, per this session's own corrected
methodology.

## 1. Result

Dev block (2020-2023), frozen top-quartile threshold (|oil_change| ≥ 1.9100):

| Metric | Value |
|---|---|
| Qualifying days (pooled count) | 251 |
| Gate 1 correlation | r=−0.0037, p=0.9920 |
| Sequential (non-overlapping) trades | 183 |
| Gate 2 (sequential) mean edge | −0.7923 pts, p=0.9860, Sharpe=−0.0038 |

**Gate 1 (dev correlation, predicted negative): FAIL — essentially zero relationship, not a sign or power
issue.** Gate 2 also fails. Per the pre-registration, the validation block was correctly not touched.

## 2. Interpretation

No evidence of a relationship between oil price shocks and MNQ returns, even conditioned on large oil moves.
Unlike KKK (gold, which showed a strong but wrong-signed relationship) or the rates-channel family (which
showed correctly-signed but validation-short relationships), oil shows literally no detectable association at
all. This is informative: it suggests the "inflation/stagflation-risk" narrative that connected KKK's gold
finding and the rates-channel family does not extend to energy prices specifically — whatever channel is
driving those other results, it is not simply "any inflation-adjacent macro series will show it." Oil price
moves may be too dominated by their own idiosyncratic supply/demand shocks (OPEC decisions, geopolitical
events) to carry a clean, consistent inflation-expectations signal the way bond yields or gold do.

## 3. Disposition

Closed, not chased with a different threshold or specification per RESEARCH_RULES.md 0.7. This is the first hypothesis
this session whose Gate 2 was computed on a genuinely sequential (non-overlapping) trade sample from the
start — the methodology itself is now confirmed straightforward to apply prospectively, not just as a
corrective measure.

## 4. Variant budget

MNQ trial, spending 1 of 7 remaining. **MNQ track: 89 of 95 used, 6 remaining.**
