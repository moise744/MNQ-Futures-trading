# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis N Pre-Registration: Equity-Index Co-Movement (Unconditional Lead-Lag)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 14 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg completing this family's three-pair picture

USD/JPY Hypothesis U tested the seed #51 claim as an unconditional, continuous lead-lag correlation — NOT
SUPPORTED, a benign wrong-signed-then-essentially-flat result. EUR/USD Hypothesis N tested the identical
construction — also NOT SUPPORTED, but a more concerning shape: a cleanly significant, correctly-signed
development-block correlation that reversed sign in validation, plausibly a regime-specific artifact of the
2020-2023 window rather than a stable relationship. **This hypothesis is the decisive third leg**, completing
the three-pair picture for this specific unconditional construction.

**Mechanism**: identical to EUR/USD-N's own §1 — GBP, like EUR, trades pro-cyclically with global risk
sentiment (a "risk currency," per this track's own already-established framing from the equity-selloff/
risk-currency family, Hypothesis I) — during risk-on periods (equities rising), GBP strengthens against the
dollar; during risk-off, GBP weakens. This predicts GBP/USD's own forward return co-moves *positively* with the
equity-index return, continuously across the full range of daily moves.

**Data**: identical to USD/JPY-U and EUR/USD-N — MNQ reused as a broad US-equity-index proxy (RESEARCH_RULES.md
0.11/0.12), no new acquisition.

**Sign, stated in advance**: **positive** — MNQ's own daily return on day `t` is positively correlated with
GBP/USD's own forward 1-day return, `t → t+1`.

## 2. Construction — frozen, identical to the prior two legs except the FX pair

**Predictor (MNQ)**: identical construction, no extremity filter. **Response (GBP/USD)**: forward 1-day log
return, `t → t+1`. **Statistical tool**: `block_bootstrap_correlation`, `block_size=5`.

## 3. Sample period and split

Identical to the prior two legs: development block 2020-01-01 to 2023-12-31, validation block 2024-01-01 to
2024-12-31. 2025 not used.

## 4. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed positive (r > 0). Gate 2 (validation block): same construction, run and
reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_N_equity_comovement_unconditional"`, phase 5, trial 14 of the declared 40. Logged
via `engine/fxgold_gbpusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that GBP/USD's own result will match either prior pair's own — each pair's own
result stands on its own evidence per RESEARCH_RULES.md 0.12, despite two consecutive NOT SUPPORTED results so far.
