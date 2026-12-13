# MNQ Phase 5 — Hypothesis AAAA Results: NOT SUPPORTED — Dev Gates Passed, Validation Decisively Failed

**Result: NOT SUPPORTED. The regime filter cleared both dev-block gates cleanly, but failed the out-of-sample
validation test decisively — the classic signature of a pattern that was concentrated in one specific dev-block
year (2022) rather than a generalizable regime relationship.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_AAAA_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_aaaa_bollinger_atr_vol_regime.py`.

## 1. Result

**Dev block (2020-2023), high-realized-volatility-regime subset only** (median-split threshold frozen from
dev-block-only data, causal 20-day realized volatility, reused verbatim from H_S's own methodology):

| Metric | Value |
|---|---|
| Qualifying trades before regime filter | 14,149 (matches XXX's own already-reported count exactly) |
| Qualifying trades after high-vol-regime filter | 6,947 (49.1% of the unfiltered set — close to the intended ~50% median split) |
| Gate (mean, predicted POSITIVE) | **mean=+0.7650pt, p=0.0100** |
| Stop-hit rate | 43.0% |

**Gate 1: PASSES.** **Gate 2: PASSES** — +0.765pt comfortably clears the 0.5pt materiality floor, and is
materially stronger than XXX's own unfiltered near-miss (+0.4928pt).

**Validation block (2024), same frozen filter, threshold NOT re-computed**:

| Metric | Value |
|---|---|
| Qualifying trades before regime filter | 3,487 |
| Qualifying trades after frozen high-vol-regime filter | 2,230 (63.9% of the unfiltered validation set) |
| Gate (mean, predicted POSITIVE) | **mean=+0.1353pt, p=0.8120** |
| Stop-hit rate | 44.6% |

**Gate 3: FAILS decisively** — the mean collapses to essentially nothing and is statistically indistinguishable
from zero. Per the pre-registered rule, all three gates are required; the hypothesis is **NOT SUPPORTED**.

## 2. Interpretation — an honest, disclosed overfitting signature, not a wasted trial

**This is exactly the outcome the CPCV/year-breakdown diagnostic that motivated this trial should have made the
research team wary of, and the validation block correctly caught it.** The dev-block result (+0.765pt, p=0.010)
looks, on its own, like a clean improvement over XXX's unfiltered +0.493pt near-miss — but the diagnostic
already knew *why*: the unfiltered dev-block edge was concentrated almost entirely in 2022 specifically
(+1.14pt, p=0.006), not evenly spread across high-volatility conditions in general. A median-split volatility
filter retains most of 2022's own days (a genuinely high-vol year) but is not a targeted "isolate 2022" filter
— it also passes through a substantial fraction of 2020's and 2021's higher-vol days, which the earlier
diagnostic showed were much weaker (2020: p=0.110; 2021: p=0.203). **The dev-block Gate 1/2 pass here is
therefore still substantially driven by 2022's own outsized contribution, not evidence that "high realized
volatility" is itself a generalizable conditioning variable for this signal.** 2024's own realized-volatility
regime, whatever its absolute level, evidently does not reproduce 2022's specific relationship between
volatility and this Bollinger/ATR signal's edge — the validation result is close to pure noise (p=0.812),
not even a weaker version of the dev-block effect.

**This is a genuinely informative, disclosed negative result**, distinguishing between two explanations that
looked similar before this trial ran: (a) "high realized volatility generally improves this signal's edge" —
now falsified by the validation block; versus (b) "2022 specifically was an unusual year for this signal, for
reasons not (yet) explained by realized volatility alone" — the surviving, more accurate reading. A future,
genuinely fresh hypothesis investigating what specifically made 2022 different (a different regime variable
entirely — e.g., trend/directionality rather than volatility magnitude, or a macro-driven characteristic of
that specific year) is a plausible but untested candidate, not pursued here.

## 3. Disposition

Closed, NOT SUPPORTED — the regime-filter attempt to rescue the WWW/XXX construction into a validated, stable
edge did not survive out-of-sample testing. Both XXX's own original disposition and this trial's disposition
stand: the underlying 1-minute Bollinger/ATR-stop mechanism remains, at best, a real-but-marginal, non-regime-
stable pattern on MNQ's own 1-minute data.

## 4. Variant budget

MNQ trial, spending 1 of 2 remaining. **MNQ track: 104 of 105 used, 1 remaining.**
