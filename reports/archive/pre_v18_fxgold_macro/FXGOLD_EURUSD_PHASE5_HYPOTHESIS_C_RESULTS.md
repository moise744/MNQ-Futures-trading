# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis C Results: VIX (Risk-Sentiment) Changes as a Leading Indicator for EUR/USD via the Risk-Currency/Safe-Haven-Demand Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_C_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 wrong-signed, not significant; Gate 2 correctly signed but a near-miss

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,389, r=+0.0313, p=0.2200 — wrong-signed (predicted negative) and not significant. Both secondary horizons
are also wrong-signed and weak (5-day: r=+0.0061, p=0.8128; 10-day: r=+0.0027, p=0.8856).

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), reported for transparency

n=761, r=−0.0601, p=0.0712 — correctly signed, a genuine near-miss just short of α=0.05. Secondary horizons
also correctly signed but weaker and non-significant (5-day: r=−0.0436, p=0.1376; 10-day: r=−0.0369, p=0.2316)
— at least directionally consistent across all three horizons, unlike EUR/USD-B's own validation result where
secondary horizons contradicted the primary.

**Gate 2 FAILS** (moot given Gate 1's failure, reported per this track's transparency standard).

## Interpretation — a partial, non-decisive echo of USD/JPY-C's own wrong-signed development-block finding

**This result is notable mainly for what it does NOT show, set against USD/JPY-C's own decisive result**
(`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_C_RESULTS.md`: development-block r=+0.0929, p=0.0000 — a strongly
significant, wrong-signed finding that the dollar strengthens, not weakens, against the yen during VIX spikes).
EUR/USD-C's own development-block point estimate is **directionally the same** (positive — i.e., in both cases
the dollar's own value rose against the counter currency during risk-off, since USD/JPY rising and EUR/USD
falling both represent dollar strength given the two pairs' opposite quoting conventions... but here EUR/USD's
own point estimate is POSITIVE, meaning EUR/USD itself *rose* — the opposite of what a "USD is the dominant
safe haven" story would predict for this pair's own quote convention).

**This distinction matters and is stated precisely, not glossed over**: EUR/USD's own wrong-signed development
point estimate (r=+0.0313, meaning VIX-up days weakly associate with the EURO strengthening, not the dollar)
runs in the **opposite direction** from what USD/JPY-C's own "USD as dominant safe haven" explanation would
predict for a second pair — if the dollar were a broadly dominant safe haven that also draws flows away from
the euro, EUR/USD's own development-block coefficient should have been negative (like USD/JPY's own positive
coefficient represented dollar strength there), not positive. Instead, EUR/USD's own development-block result
weakly (and non-significantly) points toward the **euro**, not the dollar, gaining in VIX spikes over
2008-2021, while the validation block (2022-2024) shows the conventional-direction near-miss instead. **Neither
gate is remotely decisive on its own, and the two gates for this pair point in opposite directions from each
other** — this hypothesis provides no clean, corroborating evidence either for or against the "USD is a
dominant, cross-pair safe haven" explanation floated (and explicitly not confirmed) in USD/JPY-C. Per this
pre-registration's own §2 disclosure, this test was never designed to disambiguate the two competing
mechanisms in the first place, and the mixed, non-significant result here does not change that.

**Not chased further this round** (RESEARCH_RULES.md 0.7) — the specific, disambiguating cross-currency design named as
a future candidate in the pre-registration (comparing multiple pairs' own VIX-sensitivity coefficients
directly, or a proper multi-currency regression) remains a legitimate, more informative future step, not
attempted here.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=3`. **EUR/USD variant budget: 3 of 40 used, 37
remaining.**
