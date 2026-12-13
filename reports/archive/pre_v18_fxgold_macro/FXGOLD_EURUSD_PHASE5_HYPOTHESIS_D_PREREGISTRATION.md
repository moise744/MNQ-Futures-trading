# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis D Pre-Registration: CFTC Leveraged-Fund Positioning Extremity (Contrarian Squeeze/Reversal Channel)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 4 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to USD/JPY Hypothesis G — a genuine cross-pair replication, not a re-specification

**A direct cross-pair replication of USD/JPY Hypothesis G's own full-sample linear construction**
(`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_G_RESULTS.md`, NOT SUPPORTED — a clean, decisive null, r≈0 on both
gates), applied fresh to EUR/USD using the same reusable CFTC data pipeline (`scripts/build_cftc_cot_corpus.py`,
`data/cftc_cot/eurusd_tff_weekly.csv`, already built and verified this session, no new download needed).
**Per RESEARCH_RULES.md 0.12's non-transfer principle, USD/JPY-G's own null result is not assumed to predict EUR/USD's
own result** — this is pre-registered fresh, testing whether the contrarian crowded-positioning mechanism
generalizes to a structurally different pair (EUR/USD has no equivalent to JPY's own carry-trade-funding role,
and Euro FX futures' own participant base differs from Japanese Yen futures'), not assumed either way.

**Not a repeat of USD/JPY Hypothesis H's own tail-extremity design** — this hypothesis uses the full-sample
linear construction (matching G, not H), since H's own result was inconclusive due to sample-size limitations
specific to the tail-restriction, not a reason to skip the full-sample test on a new pair.

## 2. Mechanism, named participant, and sign — worked through explicitly for EUR/USD's own quoting convention

**Mechanism**: identical to USD/JPY-G's own §2 (the contrarian crowded-positioning squeeze/reversal theory) —
not restated in full, cross-referenced instead.

**Sign derivation, worked through explicitly to avoid a quoting-convention error**: Euro FX futures are
quoted with the euro as the base currency (a long EUR futures position profits when the euro appreciates, i.e.
when EUR/USD rises) — the OPPOSITE convention from Japanese Yen futures, where a long JPY futures position
profits when the *yen* appreciates, which corresponds to USD/JPY *falling*. This means: `net_lev_position`
very **positive** for EUR futures represents a crowded **bullish EUR/USD** bet (the mirror-opposite
interpretation from USD/JPY-G's own positive-position-means-bearish-USD/JPY reading). Under the identical
contrarian theory, a crowded bullish-EUR/USD position is predicted to reverse — i.e., EUR/USD subsequently
**falls**, disappointing the crowd. So: `net_lev_position` positive → predicted forward EUR/USD return
**negative** — the opposite sign from USD/JPY-G's own positive prediction, a direct, mechanical consequence of
the two contracts' opposite quoting conventions (exactly the same kind of sign flip already handled correctly
in every other EUR/USD hypothesis in this track relative to its USD/JPY counterpart), not a separate empirical
claim.

**Named participant**: identical to USD/JPY-G's own — the crowded leveraged-fund cohort forced to unwind once
a squeeze/reversal begins, here specifically EUR-futures leveraged positioning.

**Sign, stated in advance**: **negative** — the raw signed z-scored net leveraged EUR position predicts the
forward EUR/USD return in the *opposite* direction (per the sign derivation above).

## 3. Construction — frozen, identical template to USD/JPY-G except the pair and sign

`z[t] = (net_lev_position[t] − rolling_mean_52w[t]) / rolling_std_52w[t]`, computed from
`data/cftc_cot/eurusd_tff_weekly.csv` (already built, verified: 839 weekly rows, 2010-07-20 to 2026-08-11).
Identical 3-day publication-lag buffer and forward-only `merge_asof` date alignment as USD/JPY-G, applied to
EUR/USD's own daily closes via `engine/fx_corpus.py`.

## 4. Sample period and split — matches USD/JPY-G's own data-availability-driven boundary (RESEARCH_RULES.md 0.19 consistency)

Development: 2011-01-01 → 2021-12-31 (same CFTC-data-availability-driven boundary as USD/JPY-G, applied
identically here for direct comparability across the two pairs' own results — not re-chosen per-pair).
Validation: 2022-01-01 → 2024-12-31. Holdout (reserved, untouched): 2025-01-01 → present.

## 5. Statistical test and decision rule — identical structure to USD/JPY-G, sign flipped

Gate 1 (dev block, one-week horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**. Gate 2
(validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1
first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; weekly resolution only).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_D_cot_positioning_extremity"`, phase 5, trial 4 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing.
