# XAU/USD Phase 5 — Hypothesis H7 Results: Gold/Silver Ratio Mean-Reversion — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H7_PREREGISTRATION.md`, frozen before this test ran.

## Data note (disclosed, not silently absorbed)

XAG/USD was downloaded and compiled fresh this round (`xauusd-dukascopy-downloader`, 2003–2018, bid+ask): 7,037,280 bars, 0 duplicate timestamps, 0 OHLC invariant violations. The compiler's own quality report flagged a small number of isolated intraday gaps — one ~6-day gap in 2005, and four single-day-scale gaps across 2006/2008/2013/2014 (5 total flagged occurrences across 16 years). These are disclosed rather than silently absorbed; at this hypothesis's monthly resample cadence, a handful of multi-day gaps within specific months is very unlikely to have materially distorted the month-end closes used here, but it is a real, known limitation of the silver corpus (in contrast to XAU/USD's own corpus, which had zero flagged intraday gaps across its full 23-year history per Phase 2's audit) — worth remembering if XAG/USD is used again for a minute-resolution hypothesis rather than a monthly one.

## Result

**FALSIFIED.** Correlation between gold/silver log-ratio deviation from its own trailing 24-month baseline and the ratio's subsequent 1-month change, 2008–2018 (24-month burn-in pushes the effective test start to late 2009): **r = −0.0455**, 95% CI **[−0.3865, +0.3225]**, **p = 0.750**. n=108 monthly observations.

The sign is, for what it's worth, in the predicted (reversion) direction — but the effect is nowhere near significant, and the confidence interval is wide relative to the point estimate (n=108 monthly observations is a genuinely small sample for this kind of test, itself worth noting rather than glossed over).

## Interpretation

This result is consistent with — not merely coincidentally similar to — the multi-year non-reversion regime risk Phase 1 flagged in advance for this exact candidate: the gold/silver ratio has, in this project's own prior research history (the MNQ-track discipline of taking staleness/regime risk seriously), been observed to trend for extended periods without reverting on any specific tradeable horizon. A 24-month baseline / 1-month reversion test finding nothing is fully consistent with that risk having actually materialized in this sample, rather than being evidence the underlying "the ratio has *some* mean-reverting tendency at *some* horizon" idea is entirely wrong — this test can only speak to the specific horizon and baseline window it pre-registered.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A different baseline window or reversion horizon would be a new, separately-logged variant (0.19) with its own justification — not pursued here, and not implied to be more likely to succeed merely because this one didn't.

## Variant budget

Trial logged: `hypothesis_id="XAU_H7_gold_silver_ratio_reversion"`, trial_id 7, phase 5. **Cumulative XAU/USD trial count: 7 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #8 — **USD proxy relationship** (gold vs. a EURUSD-based dollar-strength proxy) — is next; also acquirable via the same Dukascopy downloader.
