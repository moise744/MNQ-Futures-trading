# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis U Pre-Registration: CFTC Positioning Extremity, Tail-Only Construction (|z| > 2)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 21 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the CFTC tail-extremity replication

USD/JPY Hypothesis H tested the tail-only (|z|>2) restriction of CFTC positioning extremity and returned an
inconclusive-leaning-negative result on a disclosed-as-underpowered sample (48 dev-block qualifying weeks).
EUR/USD Hypothesis U tested the same construction on a materially better-powered sample (84 dev-block
qualifying weeks — nearly double USD/JPY-H's own) and found a clean, decisive, wrong-signed null. **GBP/USD
has never been tested for this construction.** This hypothesis completes the replication across all three
pairs, closing the last previously-identified coverage gap in this track.

**Genuinely distinct construction from GBP/USD Hypothesis D**: D tested the full-sample linear correlation
(all weeks, any z-score magnitude, already NOT SUPPORTED — the strongest validation-block near-miss in the
whole level-transformation family, p=0.0764). This hypothesis restricts the identical predictor/target
construction to only weeks with |z|>2 — a different, narrower population, mirroring USD/JPY-H's and
EUR/USD-U's own construction exactly, per RESEARCH_RULES.md 0.19.

## 2. Mechanism, named participant, and sign — identical to GBP/USD Hypothesis D's own §2, restricted sample

Mechanism, named participant, and sign derivation are identical to GBP/USD Hypothesis D's own §2 (the
contrarian crowded-positioning squeeze/reversal theory) — not restated in full here, cross-referenced instead.
**Sign, stated in advance: negative** (matching GBP/USD-D's own convention — no additional flip between the
full-sample and tail-restricted constructions for the same pair, exactly as both prior legs of this
replication kept their own respective level-hypothesis's sign unchanged).

## 3. Construction — frozen, identical to USD/JPY-H and EUR/USD-U except the FX pair

Identical predictor and target construction to GBP/USD Hypothesis D (52-week causal rolling z-score of net
leveraged-fund GBP positioning; 1-week forward GBP/USD return via the same 3-day publication-lag buffer and
forward-only `merge_asof` alignment), but **the panel is restricted to weeks where `|z| > 2`** (the identical
standard 2-sigma threshold used in both prior legs, not tuned or chosen after seeing any result).

## 4. Sample period and split — identical to both prior legs and every prior GBP/USD CFTC hypothesis (0.19 consistency)

Development: 2011-01-01 to 2021-12-31. Validation: 2022-01-01 to 2024-12-31. Holdout (reserved, untouched):
2025-present. **Disclosed in advance**: the exact resulting restricted-sample size is not yet known and will
be reported plainly, including if it turns out too small to draw any confident conclusion either way (the
same `n < 10 → inconclusive` floor already used in both prior legs' own scripts).

## 5. Statistical test and decision rule — identical structure to USD/JPY-H and EUR/USD-U

Gate 1 (dev block, restricted to |z|>2 weeks): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block, same restriction): same construction, run and reported regardless of Gate 1's
outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; and, given the necessarily smaller
  restricted sample, treated with the same power-caveat discipline already applied to comparable small-sample
  results in this track).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_U_cot_tail_extremity"`, phase 5, trial 21 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that GBP/USD's own result will match either prior leg's own outcome (USD/JPY-H
inconclusive-underpowered, EUR/USD-U a decisive well-powered null) — each pair's own result stands on its own
evidence per RESEARCH_RULES.md 0.12. If the restricted sample turns out too small for a meaningful test, this will be
reported as an inconclusive-by-insufficient-data result, not stretched into either a positive or negative
claim.
