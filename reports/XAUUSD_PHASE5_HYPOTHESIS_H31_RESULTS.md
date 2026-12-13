# XAU/USD Phase 5 — Hypothesis H31 Results: London-Session-to-NY-Overlap Momentum Continuation — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H31_PREREGISTRATION.md`,
frozen before this test ran — the track's first test of an order-flow-momentum-continuation mechanism
(mechanistically opposite to H2's liquidity-vacuum-reversion story), sourced from a specifically-cited,
widely-repeated practitioner claim about the London-to-NY-overlap session transition.

## Result

**Gate 1: not significant, but correctly signed.** Correlation between the London-session return (03:00-08:00
ET) and the following NY-overlap return (08:00-11:00 ET): **r = +0.0312**, 95% CI **[−0.0262, +0.0975]**,
**p = 0.3196** (n = 3,444 trading days, 2008–2018, well-powered). Positive as the continuation mechanism
predicts, but the confidence interval comfortably spans zero — nowhere close to significant.

**Decision, applied exactly per the frozen rule: FALSIFIED** (p=0.3196 ≥ 0.05).

## DSR check

H31 Sharpe = +0.0361. Naive PSR ≈ 0.0000. Expected max Sharpe under null (N=31) = +0.8501. DSR ≈ 0.0000 —
consistent with the decisive non-significance.

## Interpretation

The specific, widely-repeated practitioner claim — "the London session's trend continues into the NY
overlap as fresh liquidity arrives" — does not replicate on this project's own XAU/USD data at this
construction, despite a large, well-powered sample. This is a useful data point alongside H2: this track has
now tested both directions of session-transition mechanism (H2: thin→thick liquidity REVERSION, found
Category B/real-but-untradable; H31: established-trend→overlap CONTINUATION, found null) on two different
session pairs. Neither the "thin session move gets faded" story nor the "established trend gets extended"
story is a strong, general characterization of every XAU/USD session transition — each session-pair
relationship must be, and has been, tested on its own terms rather than assumed from a general "liquidity
matters" intuition.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A different overlap-window definition, the reverse
direction (overlap → NY afternoon), or the same construction on a different session pair would each be a new,
separately-logged variant (0.19) — not pursued here without a fresh, independent justification.

## Variant budget

Trial logged: `hypothesis_id="XAU_H31_london_overlap_momentum"`, trial_id 31, phase 5. **Cumulative XAU/USD
trial count: 31 of 50 declared — 19 remaining, genuine room for continued hunting.**

## Track status

Thirty-one hypotheses tested. Six Category B findings (H2, H20, H22, H23, H27, H28 — none surviving DSR). Two
supported-descriptive-only volatility-regime findings (H12, H30). One confirmatory-but-untradable regime study
(H14). One corrected near-miss (H19). Twenty-two clean falsifications.
