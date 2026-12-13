# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis U Pre-Registration: CFTC Positioning Extremity, Tail-Only Construction (|z| > 2)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 21 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — closing the last known coverage gap: EUR/USD and GBP/USD were never tested for the tail-only (|z|>2) restriction of CFTC positioning

USD/JPY Hypothesis H tested a genuinely distinct, narrower construction from the already-fully-closed
level/extremity family (Hypotheses G/D/D, all NOT SUPPORTED across all three pairs): restricting the sample
to only weeks with genuinely extreme (|z|>2) positioning, on the theory that a full-sample linear correlation
could dilute a real tail-only reversal effect with the large mass of uninformative, non-extreme weeks.
USD/JPY-H itself was **explicitly disclosed as underpowered** (only 48 dev-block qualifying weeks) and
returned an inconclusive-leaning-negative result. **EUR/USD and GBP/USD have never been tested for this
tail-only construction.** This hypothesis closes the gap for EUR/USD; a matching GBP/USD hypothesis is named
as the natural next step to complete this replication, per the same discipline already applied to every other
3-pair family in this track.

**Genuinely distinct construction from EUR/USD Hypothesis D**: D tested the full-sample linear correlation
(all weeks, any z-score magnitude). This hypothesis restricts the identical predictor/target construction to
only weeks with |z|>2 — a different, narrower population and a distinct claim (does the reversal effect exist
specifically at genuine positioning extremes, even though it was absent on average across the full
distribution) — mirroring USD/JPY-H's own construction exactly, per RESEARCH_RULES.md 0.19.

## 2. Mechanism, named participant, and sign — identical to EUR/USD Hypothesis D's own §2, restricted sample

Mechanism, named participant, and sign derivation are identical to EUR/USD Hypothesis D's own §2 (the
contrarian crowded-positioning squeeze/reversal theory) — not restated in full here, cross-referenced instead.
**Sign, stated in advance: negative** (matching EUR/USD-D's own convention — no additional flip between the
full-sample and tail-restricted constructions for the same pair, exactly as USD/JPY-H kept USD/JPY-G's own
sign unchanged).

## 3. Construction — frozen, identical to USD/JPY-H and EUR/USD-D except the FX pair

Identical predictor and target construction to EUR/USD Hypothesis D (52-week causal rolling z-score of net
leveraged-fund EUR positioning; 1-week forward EUR/USD return via the same 3-day publication-lag buffer and
forward-only `merge_asof` alignment), but **the panel is restricted to weeks where `|z| > 2`** (the identical
standard 2-sigma threshold used in USD/JPY-H, not tuned or chosen after seeing any result).

## 4. Sample period and split — identical to USD/JPY-H, EUR/USD-D, and every prior EUR/USD CFTC hypothesis (0.19 consistency)

Development: 2011-01-01 to 2021-12-31. Validation: 2022-01-01 to 2024-12-31. Holdout (reserved, untouched):
2025-present. **Disclosed in advance, matching USD/JPY-H's own standard**: restricting to |z|>2 will
substantially shrink the usable sample relative to Hypothesis D's own 546/157 observations — the exact
resulting n is not yet known and will be reported plainly, including if it turns out too small to draw any
confident conclusion either way (the same `n < 10 → inconclusive` floor already used in USD/JPY-H's own
script).

## 5. Statistical test and decision rule — identical structure to USD/JPY-H

Gate 1 (dev block, restricted to |z|>2 weeks): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block, same restriction): same construction, run and reported regardless of Gate 1's
outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; and, given the necessarily smaller
  restricted sample, treated with the same power-caveat discipline already applied to comparable small-sample
  results in this track).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_U_cot_tail_extremity"`, phase 5, trial 21 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that EUR/USD's own result will match USD/JPY-H's own (inconclusive-leaning-
negative, underpowered) — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12. If the
restricted sample turns out too small for a meaningful test, this will be reported as an inconclusive-by-
insufficient-data result, not stretched into either a positive or negative claim.
