# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis C Results: WTI Oil Price Changes as a Leading Indicator for GBP/USD via a North Sea Petro-Currency Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_C_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 correctly signed, a genuine near-miss at longer horizons; Gate 2 mixed and inconsistent across horizons

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,366, r=+0.0246, p=0.2372 — correctly signed (predicted positive) but not significant. Secondary horizons
are genuine near-misses, both correctly signed: 5-day r=+0.0330, p=0.0912; 10-day r=+0.0318, p=0.1000.

**Gate 1 FAILS** on the primary horizon.

## Gate 2 — Validation block (2022-2024), reported for transparency

n=709, r=+0.0369, p=0.3592 — correctly signed on the primary 1-day horizon but not significant. **The
secondary horizons flip to significantly WRONG-signed**: 5-day r=−0.0838, p=0.0132; 10-day r=−0.0680, p=0.0252
— both independently significant in the opposite direction from the primary horizon's own (non-significant)
sign.

**Gate 2 FAILS** (moot given Gate 1's failure, reported per this track's transparency standard).

## Interpretation

**A genuinely different, more internally inconsistent failure pattern than any prior hypothesis in this
track.** Every other hypothesis so far has shown broadly consistent signs across its own three horizons within
each block (even when wrong-signed, the wrong sign has generally held across 1d/5d/10d together). Here, the
development block shows a mild, correctly-signed near-miss that *strengthens* slightly at longer horizons
(1d weakest, 5d/10d both approaching significance) — a pattern that would, on its own, be a mildly encouraging
sign for a genuine but slow-acting terms-of-trade mechanism. But the validation block's own 5-day and 10-day
horizons flip to significantly the *opposite* sign, directly contradicting the development block's own
directional lean at those same horizons.

**This internal inconsistency is itself the most informative part of this result**, and is read as evidence
against, not for, the mechanism — a genuine terms-of-trade channel operating consistently across regimes would
be expected to show the same sign at the same horizon across both blocks, not a reversal. Combined with this
hypothesis's own explicitly disclosed pre-registration caveat (§1: North Sea production's substantial decline
since ~1999 means the UK's own "petro-currency" character is weaker and more historically dated than for a
genuine oil exporter like Canada or Norway), this result is consistent with a mechanism that, if it were ever
robust, has plausibly weakened or become regime-dependent over the specific 2008-2026 sample period tested —
though this is offered as a plausible reading, not established by this single test alone.

**Not chased into a follow-up this round** (RESEARCH_RULES.md 0.7) — a genuinely fresh, independently pre-registered
version restricted to an earlier sub-period when the UK's own net-oil-exporter position was more clearly
established would be a legitimate, distinct future hypothesis, not a re-specification of this one.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=3`. **GBP/USD variant budget: 3 of 40 used, 37
remaining.**
