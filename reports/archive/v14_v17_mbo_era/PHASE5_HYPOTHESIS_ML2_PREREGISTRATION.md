# Phase 5 — Hypothesis ML2 Pre-registration: Does Better-Measured Volatility/Liquidity Change ML1's Result?

**Status: pre-registration fixed BEFORE any result is computed. Owner-approved** (Tier 1 of `reports/
PHASE5_ML2_AGGREGATION_EVALUATION_AND_PROPOSAL.md`, approved 2026-08-03) — explicitly the narrower question
("was ML1 affected by measurement limitations in specific features"), not the full intraday redesign
(Tier 2, not approved, not attempted here). This is a **materially different dataset** trial (RESEARCH_RULES.md
§0.3: uses the 1-minute corpus to construct features, not just daily OHLC), satisfying Phase 5's reopening
criteria on its own terms — not a retry of ML1 hoping for a different draw.

## 1. What is held EXACTLY fixed from ML1 — the isolation that makes this a clean test

Everything **except** two features is unchanged from `reports/PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md`:

- **Event universe and labels**: identical. The triple-barrier `barrier_vol` (close-to-close, shifted,
  2.0σ symmetric barriers, 10-trading-day vertical barrier) is **not changed** — only *feature* inputs
  change, not the prediction target, so ML1 and ML2 predict the exact same 1,084 labeled events with the
  exact same label distribution (500/465/119). This is deliberate: changing the labels too would confound
  "did better features help" with "did a different target help," which is not the question being asked.
- **8 unchanged features**: `trend_5d`, `trend_10d`, `trend_20d`, `day_of_week`, `day_of_month`,
  `near_fomc`, `price_location`, plus the two replaced below.
- **Model, grid, CV, decision rule**: identical — Random Forest, the same 8-configuration hyperparameter
  grid (§7 of ML1's pre-registration), the same purged/embargoed 3-fold CV, the same DSR>0.95-AND-≥2.0-point
  decision rule.

## 2. The two replaced features — exact formulas, fixed before any result is seen

**Why these two, stated again for the record**: both were among ML1's *weakest* features by MDA/SFI (not
selected because they looked promising), and both had a *pre-existing, documented* reason to expect poor
measurement at daily resolution — `vol_20d`/`vol_60d` used close-to-close returns (a well-established
information loss vs. genuine intraday realized volatility); `liquidity_cs_spread` used daily Corwin-Schultz,
which this project's own Phase 2 audit had already found implausible at daily resolution
(`reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md` §2).

1. **`realized_vol_20d`, `realized_vol_60d`** (replacing `vol_20d`, `vol_60d`): built and boundary-case-
   verified new infrastructure, `engine/features/realized_vol.py::session_realized_volatility` — sum of
   squared 1-minute log returns within each session (the standard realized-variance construction), with the
   inter-session gap return explicitly excluded (verified via a dedicated test,
   `test_the_inter_session_gap_return_is_excluded_from_both_sessions`). Feature = rolling 20-day / 60-day
   **mean** of this daily realized-vol series (a mean of already-volatility-scaled values, the standard way
   to build a longer window from a realized-vol series — not a std-of-returns computation, since the input
   series is already itself a volatility measure per day).
2. **`liquidity_relative_volume`** (replacing `liquidity_cs_spread`): `session_volume / session_volume.
   rolling(20).mean()` — total 1-minute volume within each session, relative to its own trailing 20-day
   average. Chosen over building a fancier intraday spread estimator because volume is a **directly observed**
   quantity (not a derived/approximated proxy like Corwin-Schultz, which Phase 2 already found unreliable
   even at 1-minute resolution, compromised by bar-emission sparsity — `reports/PHASE2_OHLCV_CORPUS_AUDIT.md`),
   and relative volume is a standard, simple liquidity/activity proxy in its own right, consistent with this
   project's preference for the simplest tool that answers the question (RESEARCH_RULES.md §0.3/§0.13).

Both computed using data through the event day's close, inclusive — the same "at or before" causality rule
ML1's own feature set used (§5 of its pre-registration), not shifted an extra day (only the *barrier*-defining
volatility is shifted, per ML1 §4, and that is unchanged here).

**10 total features**, matching ML1's own count exactly (8 unchanged + 2 replaced, not added).

## 3. Decision rule — identical to ML1, restated for completeness

Best of 8 configurations by DSR (using the raw 8-trial count, with the same deduplication-robustness check
ML1 applied if the same `max_features='sqrt'`/`'log2'` degeneracy recurs at 10 features): **supported** if
and only if `DSR > 0.95` **and** pooled-OOF mean realized point return per bet ≥ 2.0 MNQ points, both
required.

## 4. What would NOT be a fair test of this, stated in advance

- Treating a "DSR improves somewhat but still misses 0.95" result as informative support — the same binary
  rule as ML1 applies; a smaller gap is not partial credit.
- Attributing any change in result to "intraday is better" broadly — this trial isolates *feature
  measurement quality* specifically; it says nothing about labeling timescale (Tier 2, not tested here).
- Expanding to more replaced features, a different model, or a different grid after seeing this result —
  any such change requires its own new, separately pre-registered trial.

## 5. Variant budget

8 trials (one per hyperparameter configuration, identical grid to ML1), logged via
`engine.variant_budget.log_trial` with `return_series_horizon="triple_barrier_10d_vertical"` (matching
ML1's convention). Bringing the cumulative count from 22/45 to 30/45 once run.
