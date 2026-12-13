# MNQ Phase 5 — Hypothesis MMM Results: NOT SUPPORTED — Wrong-Signed, Clean Null

**Result: NOT SUPPORTED — a clean falsification on the dev block, not a near-miss.** AAII's weekly individual-
investor Bull-Bear Spread, at its own top-quartile extreme readings, shows no contrarian relationship with
MNQ's following-week return — if anything, a weak (non-significant) relationship in the *opposite* direction
from the one predicted. Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_MMM_PREREGISTRATION.md`.
Script: `scripts/phase5_hypothesis_mmm_aaii_sentiment.py`.

## 1. Result

Dev block (2020-2023), frozen top-quartile |bull_bear_spread| threshold (≥0.2350):

| Metric | Value |
|---|---|
| Qualifying weeks (of 208 total) | 52 |
| Gate 1 correlation (predicted negative) | r=+0.0791, p=0.4750 |
| Gate 2 (sequential, n=52) mean edge | +8.5865 pts, p=0.8610 |

**Gate 1 (dev correlation, predicted NEGATIVE): FAIL — wrong sign, not significant.** Gate 2's mean edge
nominally clears the 2.0pt materiality floor but at p=0.861 — indistinguishable from noise, fully consistent
with Gate 1's own null finding (a positive-but-insignificant mean on a contrarian-direction trade return series
built from a correlation that isn't reliably negative in the first place — not a contradictory result, just two
views of the same non-finding). Per the pre-registration, the validation block was correctly not touched.

## 2. Interpretation

No evidence that AAII's individual-investor sentiment survey — despite being one of the most widely-cited
"dumb money" contrarian indicators in retail trading media — has any reliable extreme-reading relationship with
MNQ's following-week return, at least at this specific construction (top-quartile |spread|, one-week-forward,
Monday-to-Friday). This matches the staleness-gate suspicion explicitly flagged in this hypothesis's own
pre-registration: a famous, heavily-publicized heuristic that does not survive actual out-of-sample-disciplined
testing, joining VIX-spike reversion (III), the ICT concept family, and several other well-known retail
heuristics this project has tested and found wanting. A plausible (not proven) explanation: AAII surveys
sentiment about "the stock market" generally, not Nasdaq-100/growth-tech specifically — the mechanism may be
real for a broader-market instrument and simply not transfer to MNQ's own narrower, mega-cap-tech-concentrated
composition, or the weekly-survey/weekly-forward-return construction may not be the horizon at which any real
relationship actually expresses itself. Neither alternative is chased further here per RESEARCH_RULES.md 0.7's
discipline against re-specifying after seeing a null result.

## 3. Disposition

Closed, not chased with a different threshold or horizon. This specific construction (top-quartile |spread|,
1-week-forward, contrarian direction) is falsified; this does not rule out every possible operationalization of
AAII sentiment as a signal, only this one.

## 4. Data-access note

Confirms and closes out the data-access disclosure from this hypothesis's own pre-registration: CBOE's total
put/call ratio was attempted first and found blocked (HTTP 403, two independent attempts); AAII sentiment was
the freely-accessible alternative actually tested. `data/aaii_sentiment/sentiment_raw.xls` is retained as a
new, permanent, re-usable data asset for this project (weekly, 1987-2026, freely re-fetchable), independent of
this specific hypothesis's own null result — available for a differently-constructed future candidate if one is
ever well-motivated.

## 5. Variant budget

MNQ trial, spending 1 of 6 remaining. **MNQ track: 90 of 95 used, 5 remaining.**
