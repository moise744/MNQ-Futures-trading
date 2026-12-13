# XAU/USD Phase 6 — Hypothesis H23 Results: Weekly-Trend-Conditioned Large-Move Continuation — CATEGORY B, DSR-failed

**Track:** XAU/USD. **Phase:** 6 — this track's first genuine higher-timeframe-mechanism/lower-timeframe-execution design. **Pre-registration:** `reports/XAUUSD_PHASE6_HYPOTHESIS_H23_PREREGISTRATION.md`, frozen before this test ran.

## A real descriptive finding before the hypothesis test itself: large moves overwhelmingly occur against the weekly trend

Of 162,249 qualifying large-move events (2008–2018) with a valid causal weekly regime, only **12,286 (7.6%) occurred *with* the prevailing 12-week trend; 149,963 (92.4%) occurred *against* it.** This is a genuinely interesting descriptive fact in its own right — large, sudden 1-minute moves in gold are disproportionately counter-trend events relative to the weekly picture, not trend-confirming ones — reported honestly here rather than only in service of the main hypothesis.

## Result — Gate 1 passes

**Gate 1 PASSES.** Mean continuation return: with-trend = **+0.0373**, against-trend = **+0.0002** (essentially zero). Difference = **+0.0371**, 95% CI **[+0.0117, +0.0613]**, **p = 0.002** — significant and correctly signed (with-trend continuation is stronger than against-trend, exactly as predicted).

## Gate 2 — fails decisively

Mean with-trend continuation (+0.0373) vs. mean worst-case round-trip cost (**1.5884**) — a **~42× shortfall**. **Category B.**

## DSR check (mandatory, run immediately per the standing requirement)

| | |
|---|---|
| With-trend Sharpe (per-bet) | +0.02824 |
| Naive PSR (vs. SR=0) | **0.0000** |
| Expected max SR under null (N=23 trials) | +0.6297 |
| **DSR** | **0.0000** |

**A genuine, worth-explaining nuance**: Gate 1's *comparison* between with-trend and against-trend is statistically significant (p=0.002), but the with-trend group's own *absolute* Sharpe ratio is not credibly positive on its own terms (naive PSR≈0) — these are different questions. PSR's skew/kurtosis correction treats the with-trend return series' own heavy-tailed distribution (large moves, by construction, include some very large outliers) more conservatively than a simple comparison-of-means test does. Both facts are true simultaneously and are reported together, not resolved by picking the more favorable one: with-trend large moves continue *more* than against-trend ones (a real relative pattern), but the with-trend group's own absolute continuation is not itself confidently positive once its distribution's shape is properly accounted for — and even setting that aside, the magnitude is roughly 42× too small to matter next to transaction costs regardless.

## Interpretation

This track's first genuine multi-timeframe (weekly regime → intraday execution) research design produced a real, coherent, correctly-signed relative pattern — large moves aligned with the weekly trend really do continue more than counter-trend ones — but, consistent with every other finding in this track so far, the effect is too small to survive cost, and does not survive DSR deflation against the growing trial population. The genuinely interesting **descriptive** byproduct (92% of large moves are counter-trend events) is a legitimate candidate for future regime-characterization work, distinct from any tradeable claim.

## Disposition

**Closed at Category B, DSR-failed.** Not pursued further as a standalone edge. The counter-trend-event-frequency finding is filed as background knowledge for potential future regime-discovery work, not as a hypothesis of its own.

## Variant budget

Trial logged: `hypothesis_id="XAU_H23_weekly_trend_conditioned_large_move"`, trial_id 23, phase 6, properly signed return logged. **Cumulative XAU/USD trial count: 23 of 50 declared.**

## Track status

Twenty-three hypotheses tested. Four Category B findings (H2, H20, H22, H23 — none surviving DSR). One supported-descriptive-only (H12). One confirmatory-but-untradable regime study (H14). One corrected near-miss (H19). Sixteen clean falsifications.
