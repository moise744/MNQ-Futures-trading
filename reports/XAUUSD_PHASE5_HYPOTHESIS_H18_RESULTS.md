# XAU/USD Phase 5 — Hypothesis H18 Results: ADX-Filtered Breakout Continuation — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H18_PREREGISTRATION.md`, frozen before this test ran.

## Result

**FALSIFIED.** Difference in 10-day forward return between 20-day-breakout signals preceded by low trend-strength (ADX(15)<20) vs. high trend-strength (ADX(15)≥20), 2008–2018: **mean low-ADX = +3.3465, mean high-ADX = −0.3210, difference = +3.6674**, 95% CI **[−3.8211, +11.0447]**, **p = 0.309** — not significant. n=324 low-ADX breakout signals, n=487 high-ADX breakout signals (both directions, long and short, pooled).

## Interpretation

The point estimate is directionally consistent with the source's own claim (low-ADX-preceded breakouts averaged a meaningfully larger forward move than high-ADX-preceded ones — not a trivial difference in magnitude), but the confidence interval is wide enough to comfortably include zero, and with n≈324–487 per group this is a real, if modest, power constraint, not a razor-thin miss. This is reported honestly as a genuine null on the pre-registered significance bar — the directionally-suggestive point estimate does not change that verdict, consistent with this project's own discipline of not over-reading a promising-looking number that doesn't clear the pre-registered bar (the same standard applied to H11's nominally-large-but-insignificant FOMC-window estimate).

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A different lookback length, ADX threshold, ADX period, or holding horizon would each be a new, separately-logged variant (0.19) — none pursued here. The directionally-suggestive point estimate is not, on its own, sufficient justification to search parameter space for a version that clears significance (0.7, 0.19) — that would be exactly the kind of post-hoc tuning this project's discipline exists to prevent.

## Variant budget

Trial logged: `hypothesis_id="XAU_H18_adx_filtered_breakout_continuation"`, trial_id 18, phase 5. **Cumulative XAU/USD trial count: 18 of 50 declared.**

## Track status

Eighteen hypotheses tested. One Category B (H2), one supported-descriptive-only (H12), one confirmatory-but-untradable regime study (H14), fifteen clean falsifications. Two genuinely new candidates sourced this session from a second discovery pass (H17 from `video_transcripts/`, H18 from `books/`) — both falsified, but both were real, well-motivated, non-redundant tests, not manufactured busywork.
