# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis D Pre-Registration: CFTC Leveraged-Fund Positioning Extremity (Contrarian Squeeze/Reversal Channel)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 4 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to USD/JPY-G and EUR/USD-D — the third leg of a cross-pair replication

**The third and final leg of a direct cross-pair replication** of USD/JPY Hypothesis G's own full-sample
COT-positioning-extremity construction (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_G_RESULTS.md`, NOT SUPPORTED,
a clean decisive null) and its EUR/USD counterpart, Hypothesis D
(`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_D_RESULTS.md`, NOT SUPPORTED — but a genuinely decisive, wrong-signed,
statistically significant continuation effect, the opposite of the contrarian theory tested). Reuses the
already-built CFTC data pipeline (`data/cftc_cot/gbpusd_tff_weekly.csv`, already downloaded and verified this
session, no new pipeline work needed).

**Explicitly pre-registered before seeing this pair's own result, per RESEARCH_RULES.md 0.12's non-transfer
principle**: EUR/USD's own wrong-signed continuation finding is not assumed to predict GBP/USD's own result —
sterling's own participant base (per this track's own already-disclosed GBP/USD-C discussion) may share more in
common with EUR's diverse, deep-liquidity base than with JPY's more carry-trade-concentrated one, which would
tentatively suggest a result resembling EUR/USD-D's own continuation finding rather than USD/JPY-G's own null
— but this is stated as a weak prior, not a claim, and the hypothesis is tested exactly as originally specified
(the contrarian reversal theory), not re-specified toward continuation in advance to chase EUR/USD-D's own
result.

## 2. Mechanism, named participant, and sign — worked through explicitly for GBP/USD's own quoting convention

**Mechanism**: identical to USD/JPY-G's and EUR/USD-D's own §2 (the contrarian crowded-positioning
squeeze/reversal theory) — not restated in full, cross-referenced instead.

**Sign derivation**: British Pound futures share the same quoting convention as Euro FX futures (GBP as the
base currency — a long GBP futures position profits when the pound appreciates, i.e. when GBP/USD rises), the
same convention already worked through in EUR/USD-D's own §2, and the opposite convention from Japanese Yen
futures. `net_lev_position` very **positive** for GBP futures therefore represents a crowded **bullish
GBP/USD** bet. Under the contrarian theory, this crowded position is predicted to reverse — GBP/USD
subsequently falls. So: `net_lev_position` positive → predicted forward GBP/USD return **negative**.

**Named participant**: identical to USD/JPY-G's and EUR/USD-D's own — the crowded leveraged-fund cohort forced
to unwind once a squeeze/reversal begins, here specifically GBP-futures leveraged positioning.

**Sign, stated in advance**: **negative** (same sign as EUR/USD-D, opposite of USD/JPY-G, both mechanically
determined by quoting convention alone).

## 3. Construction — frozen, identical template to USD/JPY-G and EUR/USD-D except the pair

`z[t] = (net_lev_position[t] − rolling_mean_52w[t]) / rolling_std_52w[t]`, computed from
`data/cftc_cot/gbpusd_tff_weekly.csv` (already built, verified: 839 weekly rows, 2010-07-20 to 2026-08-11).
Identical 3-day publication-lag buffer and forward-only `merge_asof` date alignment as the prior two
hypotheses in this family, applied to GBP/USD's own daily closes via `engine/fx_corpus.py`.

## 4. Sample period and split — matches USD/JPY-G's and EUR/USD-D's own data-availability-driven boundary

Development: 2011-01-01 → 2021-12-31 (identical CFTC-data-availability-driven boundary, applied consistently
across all three pairs' own COT hypotheses for direct comparability, RESEARCH_RULES.md 0.19). Validation: 2022-01-01 →
2024-12-31. Holdout (reserved, untouched): 2025-01-01 → present.

## 5. Statistical test and decision rule — identical structure to the prior two COT hypotheses

Gate 1 (dev block, one-week horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**. Gate 2
(validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1
first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; weekly resolution only).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_D_cot_positioning_extremity"`, phase 5, trial 4 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. This
hypothesis tests the ORIGINAL contrarian-reversal theory (negative sign), not EUR/USD-D's own
after-the-fact-observed continuation direction — a positive-sign momentum hypothesis for GBP/USD, if warranted,
would be a distinct, separately-justified future hypothesis (RESEARCH_RULES.md 0.19), not tested here.
