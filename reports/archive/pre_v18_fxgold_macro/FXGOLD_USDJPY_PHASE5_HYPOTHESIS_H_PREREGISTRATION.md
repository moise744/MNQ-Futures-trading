# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis H Pre-Registration: CFTC Positioning Extremity, Tail-Only Construction (|z| > 2)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 8 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to Hypothesis G — a genuinely new construction, not a re-specification

Hypothesis G (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_G_RESULTS.md`) tested a full-sample linear correlation
between the 52-week-rolling-z-scored net leveraged-fund JPY position and the following week's USD/JPY return,
and found a clean, decisive null (r≈0 on both gates). That result's own discussion section named, **in
advance of any further work**, a specific, distinct hypothesis as a legitimate future candidate: the underlying
seed's own framing (Kathy Lien seed #58) is specifically about **extreme** positioning ("bearish Yen bets at
the highest level since 2007"), not an always-on linear relationship across the full range of ordinary,
non-extreme weeks — a linear correlation across the *entire* sample could dilute a real tail-only effect with
the large mass of uninformative middle-of-the-distribution weeks.

**This is a new hypothesis under RESEARCH_RULES.md 0.19, not a re-specification of Hypothesis G**: it restricts the
sample to a different, narrower population (only weeks with genuinely extreme positioning) and tests a
distinct claim (does the reversal effect exist specifically at the tails, even if it is absent on average
across the full distribution) — this was named as a candidate *before* Hypothesis G's own result was seen in
any way that could have suggested this specific follow-up (the tail-extremity concern is a standard, generic
critique of any linear-correlation design applied to a claim about "extremes," not something derived from
Hypothesis G's own specific numbers). No parameter here was chosen by looking at Hypothesis G's own results.

## 2. Mechanism, named participant, and sign — identical to Hypothesis G, restricted sample

Mechanism, named participant, and sign derivation are **identical to Hypothesis G's own §2** (the contrarian
crowded-positioning squeeze/reversal theory, worked through there in full using the seed's own example) — not
restated in full here to avoid duplication, cross-referenced instead. **Sign, stated in advance: positive**
(same as Hypothesis G).

## 3. Construction — frozen, a genuinely distinct restricted-sample design

Identical predictor and target construction to Hypothesis G (52-week causal rolling z-score of net
leveraged-fund JPY positioning; 1-week forward USD/JPY return via the same 3-day publication-lag buffer and
forward-only `merge_asof` alignment), **but the panel is restricted to weeks where `|z| > 2`** (a standard,
common "2-sigma" statistical threshold for extremity, not tuned or chosen after seeing any result — a
conventional, pre-specified choice, disclosed as such rather than presented as uniquely justified by theory).

## 4. Sample period and split — identical to Hypothesis G, not re-chosen

Development: 2011-01-01 → 2021-12-31 (same CFTC-data-availability-driven boundary as Hypothesis G, RESEARCH_RULES.md
0.19 consistency). Validation: 2022-01-01 → 2024-12-31. Holdout (reserved, untouched): 2025-01-01 → present.
**Disclosed in advance**: restricting to |z|>2 will substantially shrink the usable sample size relative to
Hypothesis G's own 547/157 observations — the exact resulting n is not yet known and will be reported plainly,
including if it turns out too small to draw any confident conclusion either way.

## 5. Statistical test and decision rule — identical structure to Hypothesis G

Gate 1 (dev block, restricted to |z|>2 weeks): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**.
Gate 2 (validation block, same restriction): same construction, run and reported regardless of Gate 1's
outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; and, given the necessarily smaller
  restricted sample, treated with the same power-caveat discipline this track already applies to any
  small-sample result, e.g. Hypothesis E's own 3-distinct-April validation caveat).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_H_cot_tail_extremity"`, phase 5, trial 8 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. If the
restricted sample turns out too small for a meaningful test, this will be reported as an inconclusive-by-
insufficient-data result, not stretched into either a positive or negative claim.
