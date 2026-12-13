# MNQ Phase 5 — Hypothesis RRRRRR Pre-Registration: Dealer Gamma Exposure (GEX) Predicts MNQ's Forward RTH Range

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** This trial is spent following
the owner's own explicit 2026-08-30 directive to resume MNQ hunting broadly ("do all possible, read papers,
scrape") — this candidate is checked against, and clears, every point of the MNQ track's own standing 5-point
bar for spending one of its 3 remaining protected trials (`reports/MNQ_MAGNITUDE_EDGE_FREEZE_AND_FUTURE_BAR_2026-08-29.md`).

## 0. Explicit check against the freeze document's own 5-point bar

1. **Genuinely different information source, not another price-geometry variant on MNQ's own 1-minute tape.**
   GEX (dealer options gamma exposure, aggregated from SPX/SPY options open interest) is measured from an
   entirely different market (the SPX options market's own dealer positioning), not from MNQ's own price
   series at all — squarely distinct from every price-geometry construction already closed this session.
2. **A named, specific, verifiable structural mechanism, not a plausible-sounding price-action story.** GEX's
   own mechanism is extensively, independently documented in the academic and practitioner literature (e.g.
   Egebjerg & Kokholm 2024, modeling how options-market-maker delta-hedging flows transmit gamma and inventory
   effects into underlying-market volatility; the original SqueezeMetrics 2017 whitepaper; CBOE's own 2024
   working paper on 0DTE-index-option gamma squeezes): when aggregate dealer gamma is NEGATIVE, dealers are
   short gamma and must delta-hedge by BUYING as price rises and SELLING as price falls — a mechanical,
   trend-amplifying flow that increases realized volatility. When aggregate dealer gamma is POSITIVE, dealers
   are long gamma and hedge by selling into rallies and buying dips — a mechanical, volatility-DAMPENING flow.
   This is checkable, real, institutional order-flow, not a narrative fitted after the fact.
3. **Free Discovery-phase evidence-gathering performed on the dev block before proposing this trial**, per the
   freeze document's own required checklist. Result (§1 below): a strong, well-powered, mechanism-consistent
   correlation (r=−0.3716, p=0.0000, n=1,031) between GEX and MNQ's own forward RTH range — checked further
   via a joint OLS regression against VIX (GEX's own natural confound, since implied and realized/positioning
   volatility measures are correlated) and found to remain independently, strongly significant net of VIX
   (coef=−29.69, t=−8.38, p<0.0001, joint R²=0.223) — genuinely incremental information, not a redundant
   re-statement of the already-validated VIX relationship (Hypothesis XXXX).
4. **A genuinely fresh, walk-forward-blind test is possible.** GEX has never been used in any prior MNQ (or
   XAU/USD, or FX) hypothesis on this project — the standard dev(2020-2023)/validation(2024) split remains
   fully blind for this predictor.
5. **Not proposed merely because budget remains** — this candidate was found via active, directed research
   (a targeted literature search into options-market-structure mechanisms, per the owner's own explicit "read
   papers" instruction) and independently earns its place on the strength of §1's own free due-diligence
   check, not chosen reflexively to use up a trial.

## 1. Free Discovery-phase evidence (dev block only, 2020-2023 — RESEARCH_RULES.md 0.15/0.20, no variant-budget cost)

**Data**: SqueezeMetrics' own publicly, freely released daily DIX/GEX dataset (`squeezemetrics.com/monitor/static/DIX.csv`,
no authentication, no scraping tools required — a plain HTTP GET), covering 2011-05-02 to present (3,855 daily
observations as of this trial), saved to `data/external_macro/squeezemetrics_dix_gex.csv`. **Boundary-case
check passed**: during the March 2020 COVID crash window, GEX drops to a genuinely negative reading
(min −$2.96B within Feb 15–Apr 15, 2020), matching the extensively-documented "negative gamma regime"
widely reported as amplifying that crash's volatility — confirms the data behaves as the literature predicts.
GEX is computed by SqueezeMetrics from SPX/SPY options open interest under a standard, publicly-documented
methodology (dealers assumed short every call, long every put) — an S&P 500-level measure, used here as a
cross-market spillover proxy for Nasdaq-100 futures, directly analogous to how VIX (itself an SPX-options-
derived index) already established a strong, validated spillover relationship with MNQ (Hypothesis XXXX).

**Result 1 (the proposed relationship itself)**: `block_bootstrap_correlation(GEX[known as of prior close],
MNQ forward RTH range)`, dev block 2020-2023, n=1,031: **r=−0.3716, p=0.0000** — strongly significant,
correctly signed per the mechanism (negative gamma → amplified volatility → larger range).

**Result 2 (incrementality check against VIX)**: joint OLS regression of MNQ's forward RTH range on
z-scored GEX and z-scored VIX (both known as of the prior close): GEX coefficient −29.69 (t=−8.38, p<0.0001),
VIX coefficient +37.42 (t=10.56, p<0.0001), joint R²=0.223. GEX and VIX are themselves correlated
(r=−0.386, expected — both reflect prevailing market stress) but each remains independently, strongly
significant net of the other — confirming this is not a duplicate finding.

**Two directional constructions (momentum-vs-reversion regime conditioning) were also free-checked and found
weak/null, disclosed for completeness, NOT pursued as this trial**: a signed morning-to-afternoon trend-
continuation score showed no relationship (r=−0.0079, p=0.906); an unsigned trend/chop efficiency-ratio
measure showed only a weak near-miss (r=−0.0460, p=0.098). This trial deliberately pursues the magnitude
relationship instead, since it is the one that survived free due diligence decisively.

## 2. Mechanism (RESEARCH_RULES.md 0.6)

Stated in full in §0 point 2 above. **Named loser**: a trader sizing or timing MNQ positions without reference
to the prevailing options-dealer gamma regime is blind to a real, mechanical, non-discretionary source of
forced dealer hedging flow that predictably amplifies or dampens realized volatility, independent of and
incremental to what VIX's own options-implied-volatility pricing already captures.

## 3. Construction — frozen, no parameter search

1. **Predictor**: GEX's own level (in dollars, not differenced — matching the already-established convention
   for VIX/H_XXXX and MNQ's own trailing range/H_AAAAA, both of which used levels, not changes), as of the
   most recent SqueezeMetrics-published trading day strictly BEFORE MNQ's own target trading day (i.e., known
   well before MNQ's own session begins). Z-scored using dev-block-only mean/std, frozen and applied unchanged
   to validation.
2. **Target**: MNQ's own forward RTH range for that trading day — `max(high) − min(low)` across all RTH
   1-minute bars for the day, using `build_rth_bars`/`build_daily_rth_range` (already-established, reused
   helper functions from `scripts/phase5_hypothesis_sss_1min_volatility_expansion.py` and
   `scripts/phase5_hypothesis_vvvv_cot_concentration_rth_range.py`, RESEARCH_RULES.md 0.11).
3. **Test**: `block_bootstrap_correlation`, block_size=5 (matching the established daily-cadence convention).

## 4. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2020-01-01 → 2023-12-31)**: correlation must be negative AND p < 0.05.
- **Gate 2 (validation, 2024-01-01 → 2024-12-31, genuinely blind)**: correlation must be negative AND p < 0.05.
- Both gates required for SUPPORTED. This is explicitly scoped per RESEARCH_RULES.md 0.2 as a raw EDGE-layer
  magnitude finding, not a trading signal or a directional entry rule — it says nothing about which way price
  moves, only how large the move is likely to be, exactly like the already-validated VIX/H_XXXX finding.

## 5. Self-test plan

A synthetic panel with a known exact GEX(prior day) → MNQ-forward-range(target day) relationship, verifying
the lag is applied correctly (GEX known strictly before the target trading day, never same-day or later)
before touching real data.

`hypothesis_id="RRRRRR_gex_forward_range_mnq"`, phase 5, next trial in the declared 175-trial MNQ budget
(currently 172 of 175 used, 3 remaining — this is trial 173 if it proceeds).
