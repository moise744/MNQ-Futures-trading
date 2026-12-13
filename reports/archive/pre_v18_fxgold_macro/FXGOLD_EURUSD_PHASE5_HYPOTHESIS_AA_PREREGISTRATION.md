# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis AA Pre-Registration: 10-Year Real Yield (DFII10) vs. Forward EUR/USD Returns

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 27 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). Letter sequence continues past Z to AA, matching this project's
own already-established convention (USD/JPY's own AA/BB/CC sequence).

## 1. Candidate and mechanism family — a direct cross-pair replication of USD/JPY Hypothesis CC

USD/JPY Hypothesis CC tested the 10-year TIPS real yield (DFII10, a genuinely new predictor distinct from the
already-closed nominal-yield family) and found a correctly-signed-throughout, though not significant, null —
a more benign failure shape than the nominal-yield family's own essentially-exact-zero result, with a genuine
5-day near-miss on development (p=0.0860). This hypothesis replicates that identical construction on EUR/USD —
a genuinely new pair-level test, not a re-specification of the already-closed USD/JPY result (RESEARCH_RULES.md 0.19),
reusing already-owned data (RESEARCH_RULES.md 0.11).

## 2. Mechanism, named participant, and sign

**Mechanism**: identical to USD/JPY-CC — a higher/rising US real yield attracts global capital seeking a
genuine positive real return, appreciating the dollar broadly. For EUR/USD, this predicts the mirror-opposite
sign from USD/JPY-CC's own positive prediction (EUR/USD falls as the dollar strengthens), matching this
track's own established quoting-convention-flip rule.

**Named participant**: unchanged from USD/JPY-CC.

**Sign, stated in advance**: **negative** — rising DFII10 is predicted to correlate negatively with EUR/USD's
own forward return.

## 3. Construction — frozen, identical to USD/JPY-CC except for the sign and underlying pair

`dfii10_change[t] = DFII10[t] − DFII10[t-1]`. `eurusd_fwd_ret[t] = ln(close[t+1]) − ln(close[t])`. Three
horizons reported (1d primary, 5d, 10d secondary), decisive only on the 1-day primary horizon. **Statistical
tool**: `block_bootstrap_correlation`, identical to USD/JPY-CC's own construction, reused deliberately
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

`hypothesis_id="FXGOLD_EURUSD_AA_dfii10_real_yield"`, phase 5, trial 27 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. USD/JPY-
CC's own result is never assumed to transfer to EUR/USD (RESEARCH_RULES.md 0.12) — this is independent evidence
either way.
