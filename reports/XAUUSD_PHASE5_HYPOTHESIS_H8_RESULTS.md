# XAU/USD Phase 5 — Hypothesis H8 Results: Lagged USD-Strength Proxy vs. Gold Return — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H8_PREREGISTRATION.md`, frozen before this test ran.

## Result

**FALSIFIED.** Correlation between the prior day's EURUSD-based USD-strength proxy change and the next day's gold return, 2008–2018: **r = −0.0123**, 95% CI **[−0.0500, +0.0257]**, **p = 0.525**. n=3,427 daily observations — a well-powered sample, so this is a fairly decisive null for the specific relationship tested, not an underpowered non-result.

The sign is correctly negative (matching the predicted direction) but the effect is negligible and nowhere near significant.

## Interpretation — scope matters here

As stated explicitly in the pre-registration, **this result speaks only to the lagged (1-day-ahead) relationship** — it does not test, and says nothing about, whether gold and USD strength move together *contemporaneously* (same day), which is a distinct, more commonly cited version of this relationship and would require a different test design (same-bar correlation, not a lead-lag one). A genuinely predictive, tradeable version of "USD strength predicts gold" does not appear to exist at a 1-day lag using this single-pair proxy — that is the specific, honest scope of this finding, not a broader claim about USD/gold co-movement in general.

Also worth noting as a real limitation, stated in the pre-registration rather than discovered after the fact: EUR/USD is a single-pair proxy for broad dollar strength, not the full DXY basket. A genuinely different, broader USD proxy would be a new hypothesis, not a reason to consider this one inconclusive.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A contemporaneous-correlation version, a multi-currency basket proxy, or a different lag would each be a new, separately-logged variant (0.19) — none pursued here.

## Variant budget

Trial logged: `hypothesis_id="XAU_H8_usd_proxy_lagged"`, trial_id 8, phase 5. **Cumulative XAU/USD trial count: 8 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #9 — **month/quarter-end rebalancing** — is next; fully data-ready, no new acquisition needed.
