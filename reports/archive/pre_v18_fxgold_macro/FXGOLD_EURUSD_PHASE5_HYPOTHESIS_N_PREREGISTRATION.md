# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis N Pre-Registration: Equity-Index Co-Movement (Unconditional Lead-Lag)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 14 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — direct cross-pair replication of USD/JPY-U

USD/JPY Hypothesis U (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_U_RESULTS.md`) tested the seed #51 claim
("equity-index returns as a co-moving/leading signal for CHF/JPY specifically") as an unconditional, continuous
lead-lag correlation — NOT SUPPORTED, dev block wrong-signed (a genuine near-miss the opposite way),
validation essentially flat. **This hypothesis applies the identical construction to EUR/USD**, reusing the
same MNQ-as-equity-proxy data (RESEARCH_RULES.md 0.11/0.12) — a mechanism-appropriate, independently-justified sign for
EUR's own status as a risk-correlated currency (distinct from JPY's own funding-currency mechanism, though
implying the same predicted sign for a structurally different reason — matching the same treatment already
applied when this track's own equity-selloff family was extended from USD/JPY's carry-unwind framing to
EUR/USD's own risk-currency framing, Hypothesis I).

**Mechanism**: EUR trades pro-cyclically with global risk sentiment (a "risk currency," per this track's own
already-established framing from the equity-selloff/risk-currency family) — during risk-on periods (equities
rising), EUR strengthens against the dollar; during risk-off, EUR weakens. This predicts EUR/USD's own forward
return co-moves *positively* with the equity-index return, continuously across the full range of daily moves.

**Sign, stated in advance**: **positive** — MNQ's own daily return on day `t` is positively correlated with
EUR/USD's own forward 1-day return, `t → t+1`.

## 2. Construction — frozen, identical to USD/JPY-U except the FX pair

**Predictor (MNQ)**: identical to USD/JPY-U — MNQ's continuous front-month 1-minute series, resampled to daily
returns, no extremity filter. **Response (EUR/USD)**: forward 1-day log return, `t → t+1`. **Statistical
tool**: `block_bootstrap_correlation`, `block_size=5`.

## 3. Sample period and split

Identical to USD/JPY-U: development block 2020-01-01 to 2023-12-31 (MNQ-data-availability-driven), validation
block 2024-01-01 to 2024-12-31. 2025 not used.

## 4. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed positive (r > 0). Gate 2 (validation block): same construction, run and
reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_N_equity_comovement_unconditional"`, phase 5, trial 14 of the declared 40. Logged
via `engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that EUR/USD's own result will match USD/JPY-U's own (already NOT SUPPORTED) —
each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12.
