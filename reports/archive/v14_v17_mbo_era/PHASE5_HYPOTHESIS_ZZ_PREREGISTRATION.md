# Phase 5 — Hypothesis ZZ Pre-Registration: 2-Year Treasury Yield Changes vs. MNQ Forward Returns

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_zz_2yr_yield.py` is run.

## 1. Novelty check

Full-text `Grep` across `reports/PHASE5_*.md` for "DGS2", "2-year yield", "two-year yield" returns no hits — the
2-year Treasury yield has previously appeared only as one leg of the already-tested 10yr−3mo curve-**slope**
calculation (Template A) — its own **level/change**, isolated as a direct near-term-policy-expectations signal,
has never been tested on its own for MNQ.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6), and why this is distinct from SS/TT and the curve-slope candidate

Three genuinely different rates-channel candidates now exist on this track, each with its own distinct
mechanism:
- **Curve slope (10yr−3mo, original Template A)**: a recession-probability/regime signal, literature's own
  expected lag measured in months — already tested, inconclusive (corpus-length-limited).
- **10yr real yield (Hypotheses SS/TT)**: a long-duration discount-rate channel — already tested, NOT SUPPORTED,
  does not replicate OOS.
- **2yr nominal yield (this hypothesis)**: the market's cleanest single read on **near-term Fed policy-rate
  expectations** specifically (distinct from both the recession-probability curve-slope framing and the
  long-duration real-rate framing) — widely cited by rates desks as the most FOMC-cycle-sensitive point on the
  curve. Rising 2yr yields signal tightening near-term policy expectations, which should compress growth-stock
  (NDX-heavy MNQ) valuations via a nearer-dated repricing channel than the 10yr real yield's own longer-duration
  effect. Named loser: participants slow to reprice growth-tech valuations against shifting near-term policy
  expectations, arbitraged by rates-aware macro participants.

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 through 2023-12-31 (development block, matching
  SS's own convention for direct comparability). FRED `DGS2` (already downloaded,
  `data/external_macro/fred_dgs2.csv` — no new data acquisition).
- **`yield_2y_change[t]`** = `DGS2[t] − DGS2[t-1]`.
- **`fwd_ret[t, h]`** = `MNQ_close[t+h] − MNQ_close[t]`, h ∈ {1, 5} trading days. Primary horizon: **1-day**
  (matching SS's own primary-horizon convention and this mechanism's own short, policy-expectation-repricing
  nature).
- **Predicted sign: NEGATIVE** — rising 2yr yield predicts lower forward MNQ return.

## 4. Statistical test

- `block_bootstrap_correlation(yield_2y_change, fwd_ret)` at each horizon, block_size=max(h,1), n_bootstrap=5000,
  seed=0.
- **Decision rule, fixed**: SUPPORTED iff primary (1-day) `p < 0.05` AND correlation negative. Otherwise NOT
  SUPPORTED. 5-day reported as secondary/descriptive only, not gating (per this session's own established
  discipline — SS's own 5-day secondary observation required its own separate, fresh trial (TT) rather than
  being treated as a finding on the same look; the same restraint applies here in advance).

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Macro/discount-rate mechanism, short (day-scale) horizon justified by the same reasoning already used for
SS — a rates-expectations repricing channel, not a multi-month recession-signal channel.

## 6. Variant budget

MNQ trial 77 of the 85-trial budget (9 remaining before this trial; 8 after). Logged via `log_trial()`
regardless of outcome.
