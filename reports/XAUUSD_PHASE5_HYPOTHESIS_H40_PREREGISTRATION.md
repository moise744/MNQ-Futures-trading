# XAU/USD Phase 5 — Hypothesis H40 Pre-Registration: Intraday EUR/USD → Gold Lead-Lag

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/xauusd_phase5_h40_eurusd_gold_leadlag.py` is run.

## 1. Novelty check and motivation

Full-text `Grep` for "contemporaneous" across `reports/XAUUSD_*.md` (per the H37 lesson) confirms this gap is
**explicitly flagged, not newly discovered**: H8's own pre-registration and results state plainly that it tested
only the *lagged, daily* EUR/USD–gold relationship (FALSIFIED, r=−0.0123, p=0.525) and that "a contemporaneous
(same-day) version of this test... would be a new, separately-logged variant" (H8 §7). This hypothesis is that
explicitly-named follow-up — but at **intraday** (minute-scale) resolution rather than daily, directly mirroring
this track's own established, productive template: H20 found USD/JPY→gold lead-lag genuinely real (but
~536x short of cost) at minute resolution after H19's *daily* JPY test was null; H32 replicated the same
minute-scale-vs-daily pattern for silver→gold. This hypothesis runs the identical construction for EUR/USD, the
single most direct dollar-strength proxy, completing the natural "does the daily-null relationship reappear at
minute resolution" check across all three cross-asset pairs this track has now examined (JPY, silver, EUR).

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

Gold is priced in USD; broad dollar strength/weakness mechanically affects gold's own USD-denominated price
level, and EUR/USD is the single largest-weighted, most liquid dollar-strength proxy (as already disclosed in
H8). At minute resolution, this reflects fast cross-market information transmission — participants pricing
dollar-strength information into EUR/USD (the deepest, fastest FX pair) fractionally before it is fully
reflected in gold. Named loser: slower cross-asset arbitrageurs/market-makers in gold who take a few minutes to
fully incorporate a dollar move already visible in FX.

## 3. Construction, fixed in advance

- **Data**: XAU/USD and EUR/USD 1-minute Dukascopy corpora, 2008-01-01 to 2018-12-31, intersected on common
  timestamps (identical methodology to H32). EUR/USD loaded via H8's own `load_eurusd_range` helper, reused
  directly, not reimplemented.
- **`eurusd_return[t]`** = `eurusd_close[t] − eurusd_close[t-1]` (EUR/USD rising = dollar weakening).
- **`gold_fwd[t, k]`** = `gold_close[t+k] − gold_close[t]`, for k ∈ {1, 5, 15} minutes. **Primary horizon: k=5**
  (matching H20/H32's own primary horizon for direct comparability).
- **Predicted sign: POSITIVE** — EUR/USD rising (dollar weakening) predicts gold rising, the same direction as
  the well-established inverse dollar-gold relationship (and the same sign H8 predicted for its own, different,
  daily-lagged test).

## 4. Statistical test (two-gate structure, matching H20/H32's own template exactly)

- **Gate 1 (primary, k=5min)**: `block_bootstrap_correlation(eurusd_return, gold_fwd)`, block_size=10,
  n_bootstrap=2000, seed=0. Secondary k=1 and k=15 reported descriptively for context, not gating.
  FALSIFIED if `p >= 0.05`; FALSIFIED (wrong-signed) if `p < 0.05` but r `<= 0`.
- **Gate 2 (cost-net, only if Gate 1 passes)**: implied trading rule (`trade_side = sign(eurusd_return)`,
  `signed_return = trade_side × gold_fwd`), tested via `block_bootstrap_mean`, compared against mean worst-case
  round-trip spread cost (`round_trip_spread_cost_points`, `WORST_CASE_INFLATION = 1.0`, entry/exit spread taken
  from gold's own spread at the relevant offsets — EUR/USD's own spread is irrelevant since it is a signal input,
  not a traded leg, per H8's own stated convention). CATEGORY C if edge exceeds cost; CATEGORY B if not.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Cross-market information-transmission mechanism, natural timeframe of minutes (RESEARCH_RULES.md 0.16's "execution
algorithms"/"liquidity" rows) — identical justification already used for H20/H32. No new data acquisition;
EUR/USD 2008–2018 minute data already compiled for H8.

## 6. Variant budget

XAU/USD trial 40 of the 50-trial budget (11 remaining before this trial; 10 after). Logged via `log_trial()`
regardless of outcome.
