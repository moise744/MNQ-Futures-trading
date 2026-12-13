# Phase 5 — Hypothesis CCC Pre-Registration: Monday-RTH Effect Conditioned on VIX Regime

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_ccc_monday_rth_vix_regime.py` is run.

## 1. Novelty check and motivation

Full-text search confirms no prior trial conditions the Monday effect on VIX regime — Hypothesis YY conditioned
on prior-week price trend (a momentum dimension); this tests a genuinely different dimension, market-wide
fear/uncertainty level, using data already downloaded for the XAU/USD track (`data/external_macro/fred_vixcls.csv`,
shared across tracks per RESEARCH_RULES.md 0.11's reuse principle).

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

Two competing, honestly-stated candidate stories (not presupposing a direction, per the same discipline used
for YY): (a) **elevated-fear amplification** — in high-VIX regimes, dealer/hedging flow rebalancing and
systematic vol-targeting strategies are more active at week-open, amplifying whatever the Monday mechanism is;
(b) **complacent-regime consistency** — the (speculative, §2 of `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`)
dip-buying/re-entry story requires calm conditions to operate consistently, and elevated fear could disrupt it.

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 through 2024-12-31 (matching this session's combined
  dev+validation convention for single-shot trials); FRED `VIXCLS` (already downloaded, shared data resource).
  2025 holdout untouched.
- **Base sample**: Monday `rth_component`, identical to UU/YY's own construction (reused, not re-derived).
- **Conditioning variable**: VIX close on the trading day immediately before each Monday (the preceding Friday,
  causal — no lookahead).
- **Split**: VIX **≥ 20** ("elevated," the standard, universally-recognized industry threshold, not derived from
  this sample) vs. VIX **< 20** ("calm").

## 4. Statistical test

- `block_bootstrap_mean` on `rth_component` within each group, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points. **Decision rule, fixed**: each group independently classified
  SUPPORTED iff `p < 0.05` (one-sided, matching that group's own observed sign) AND `|mean| > 2.0` — a
  concentration check, not a single combined decision, matching YY's own framework exactly.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Multi-timeframe regime-conditioning structure, identical justification to YY.

## 6. Variant budget

MNQ trial 80 of the 85-trial budget (6 remaining before this trial; 5 after). Logged via `log_trial()`
regardless of outcome.
