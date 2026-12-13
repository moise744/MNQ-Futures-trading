# XAU/USD Phase 5 — Hypothesis H13 Results: Seasonal Physical-Demand Pattern — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H13_PREREGISTRATION.md`, frozen before this test ran.

## Result

**FALSIFIED.** Full-sample (2003–2018) mean return during the commonly-cited seasonal months (Sep/Oct/Nov/Jan/Feb) vs. other months: **mean seasonal = +0.66 points, mean other = +7.88 points, difference = −7.21 points**, 95% CI **[−22.43, +5.87]**, **p = 0.261**. Not significant — and notably, the point estimate is in the *opposite* direction from the practitioner claim (seasonal months averaged *lower*, not higher, returns), though this is moot since the result doesn't clear significance either way.

## Secondary (non-gating) split-sample context

| Period | mean seasonal | mean other | diff | p |
|---|---|---|---|---|
| 2003–2010 | +12.52 | +9.35 | +3.17 | 0.771 |
| 2011–2018 | −10.60 | +6.46 | −17.06 | 0.098 |

Neither half is individually significant, but the pattern across halves is worth noting honestly as descriptive color, not as a finding: the early half shows a nominally positive (though far from significant) seasonal difference, while the late half shows a nominally negative one closer to (but still short of) significance. This is *consistent with*, though it does not prove, the regime-stability concern this pre-registration flagged in advance — that any once-real physical-seasonal-demand pattern may have weakened or inverted as financialized/paper demand's share of the market grew over the sample. It is reported as context, not used to override the primary decision.

## Interpretation

This candidate carried the sharpest staleness-gate caution of any tested so far, and the result is consistent with that caution being warranted: a widely-repeated practitioner claim, tested at the simplified fixed-calendar-month resolution it is actually stated at, shows no significant effect on XAU/USD's own data — and trends, if anything, the wrong way. This is exactly the kind of "rediscovering a famous pattern" staleness check RESEARCH_RULES.md 0.7 exists to apply, and the honest result here is a clean null rather than a confirmation of folklore.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A lunar-calendar-adjusted version of this claim (a materially different, more careful construction, not a simple re-run) would be a new, separately-justified hypothesis — not pursued here given the primary test's own clean null result and the added complexity such a construction would require.

## Variant budget

Trial logged: `hypothesis_id="XAU_H13_seasonal_demand"`, trial_id 13, phase 5. **Cumulative XAU/USD trial count: 13 of 50 declared.**

## Next step

Per the Phase 4 queue, the remaining candidates (#14 ETF flow, #15 safe-haven co-movement, #16 miner equities, #17 central-bank demand) all require new external data acquisition with real limitations already flagged (open causal-direction questions, no owned risk-proxy data, no equity data, weak "name the loser" fit). This is a natural point to take stock of the full Phase 5 run so far before deciding how to proceed.
