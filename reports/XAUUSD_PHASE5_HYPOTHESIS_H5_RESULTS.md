# XAU/USD Phase 5 — Hypothesis H5 Results: Yield-Curve-Slope Change vs. Gold Return — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H5_PREREGISTRATION.md`, frozen before this test ran.

## Result

**FALSIFIED.** Correlation between monthly 10Y–2Y Treasury yield-curve slope change and next-month gold return, development block (2003-05 → 2018-12): **r = −0.0161**, 95% CI **[−0.1875, +0.1377]**, **p = 0.836** — indistinguishable from zero. n=187 monthly observations.

The sign, for the record (not that it matters at this p-value): negative, nominally consistent with mechanism (a) — flattening-as-hedge-demand — over (b), but far too weak to draw any conclusion from.

## Interpretation

**A genuinely fresh XAU/USD answer, not inherited from the MNQ track's own inconclusive result on the same nominal question.** Where the MNQ track's yield-curve-slope work was corpus-length-limited and left the question open, this test — run on 15+ years of gold's own data, more than double the entire MNQ corpus's length — gets a clean, decisive answer: no detectable relationship between yield-curve-slope changes and subsequent gold returns at a monthly cadence. This resolves what was an open question on the MNQ track (for MNQ specifically, still unresolved there) into a clear null for XAU/USD specifically. Per RESEARCH_RULES.md §1, this does not retroactively answer the MNQ question — the two remain separate, instrument-specific findings.

This is the second candidate from Phase 1's "cheap macro, proven FRED acquisition path" tier (#1 and #9) to be tested — a genuinely different construction and data source from H1–H4's all-Dukascopy-only tests, first successful use of `data/external_macro/` in this track.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** Per 0.22, a different curve construction (e.g. 10Y-3M) or cadence would be a new, separately-logged variant with its own justification, not pursued here.

## Variant budget

Trial logged: `hypothesis_id="XAU_H5_yield_curve_slope_change"`, trial_id 5, phase 5. **Cumulative XAU/USD trial count: 5 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #6 — **real-yield sensitivity** (gold vs. TIPS/real interest rates) — is next; the FRED acquisition infrastructure built this round (`scripts/download_fred_treasury_yields.py`, `data/external_macro/`) is directly reusable for it.
