# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis AA Pre-Registration: 10-Year Real Yield (DFII10) vs. Forward GBP/USD Returns

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 27 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). Letter sequence continues past Z to AA.

## 1. Candidate and mechanism family — the third and final leg of the DFII10-real-yield replication

USD/JPY Hypothesis CC and EUR/USD Hypothesis AA both found a genuinely consistent pattern: correctly signed
at the primary 1-day horizon in both blocks, underpowered near-misses rather than either wrong-signed or
contradicted results (USD/JPY: dev p=0.3276, validation p=0.1472; EUR/USD: dev p=0.1076, validation p=0.1136,
if anything a stronger pattern). This hypothesis completes the 3-pair replication on GBP/USD — a genuinely new
pair-level test, not a re-specification of either already-closed result (RESEARCH_RULES.md 0.19). If GBP/USD shows the
same pattern, that would be a materially informative three-way convergence, even without any individual pair
formally clearing this track's own two-gate significance bar.

## 2. Mechanism, named participant, and sign

**Mechanism**: identical to USD/JPY-CC and EUR/USD-AA — a higher/rising US real yield attracts global capital
seeking a genuine positive real return, appreciating the dollar broadly, including against GBP.

**Named participant**: unchanged from the prior two legs.

**Sign, stated in advance**: **negative**, matching EUR/USD-AA's own convention (both pairs sharing the
USD-per-foreign-currency quoting convention).

## 3. Construction — frozen, identical to the prior two legs

`dfii10_change[t] = DFII10[t] − DFII10[t-1]`. `gbpusd_fwd_ret[t] = ln(close[t+1]) − ln(close[t])`. Three
horizons reported (1d primary, 5d, 10d secondary), decisive only on the 1-day primary horizon. **Statistical
tool**: `block_bootstrap_correlation`, identical to both prior legs' own construction, reused deliberately
(RESEARCH_RULES.md 0.11).

## 4. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block, 1-day primary horizon): block-bootstrap correlation, α=0.05, one-tailed negative. Gate 2
(validation block): identical construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_AA_dfii10_real_yield"`, phase 5, trial 27 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Neither
USD/JPY-CC's nor EUR/USD-AA's own results are assumed to transfer to GBP/USD (RESEARCH_RULES.md 0.12) — this is
independent evidence either way, even though the prior two legs' own pattern is explicitly named as the
motivation for running this replication.
