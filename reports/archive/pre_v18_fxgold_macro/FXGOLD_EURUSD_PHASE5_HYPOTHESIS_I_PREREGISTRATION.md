# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis I Pre-Registration: Equity-Selloff Risk-Currency Barometer

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 9 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely distinct mechanism from USD/JPY-N, not a mirror re-specification

USD/JPY Hypothesis N tested Kathy Lien seed #61 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` line 3490) —
USD/JPY as a carry-trade-*funding*-currency barometer, predicting USD/JPY *decline* following an equity
selloff because forced JPY-funded-carry unwinding buys back JPY. **That specific mechanism does not transfer
to EUR/USD** — the euro is not a classic carry-funding currency the way JPY is (JPY's persistently low policy
rate over most of this track's sample period is the entire reason it functions as a funding currency; the euro
has not occupied that role for most of 2008-2024). Per RESEARCH_RULES.md 0.12's non-transfer principle, EUR/USD's own
version of this candidate is **not** a mechanical sign-flip of N's own result (which would violate 0.7's
discipline against re-specifying after seeing a result, if it were reusing N's own already-seen finding) — it
is a **freshly and independently pre-registered hypothesis testing a different, EUR/USD-appropriate mechanism**:
EUR/USD's own already-logged general risk-currency/safe-haven-demand candidate (the same mechanism family
already tested via VIX in EUR/USD Hypothesis C), now conditioned on the same **extreme equity-index selloff**
predictor device introduced in USD/JPY-N, rather than a VIX-level predictor — a genuinely different predictor
type from Hypothesis C's own construction, applied fresh to a new mechanism-appropriate sign.

**Mechanism**: during a sharp, extreme equity-index selloff, capital broadly rotates out of risk-correlated
assets (including risk currencies like EUR, which trades pro-cyclically with global growth/risk sentiment) and
into the US dollar as a safe-haven/liquidity destination — mechanically weakening EUR/USD (dollar strengthens
against the euro) specifically during and immediately after severe equity drawdowns, beyond whatever milder
general risk-sentiment co-movement an ordinary equity move would produce.

**Named participant**: global macro/risk-parity funds and other pro-cyclical asset allocators reducing EUR-
denominated risk exposure and reallocating to USD-denominated safe assets under stress — a diffuse but
structurally motivated (forced de-risking, not discretionary) flow.

**Sign, stated in advance**: **negative** — EUR/USD's forward 1-day return following an MNQ bottom-decile
selloff day is lower than following an ordinary day (dollar strengthens against the euro).

## 2. Construction — frozen, reuses the already-computed MNQ threshold (not pair-specific, no re-derivation needed)

**Predictor (MNQ, the equity-index proxy)**: identical to USD/JPY-N — MNQ's continuous front-month 1-minute
series (`engine.corpus.load_continuous_front_month`, `roll_adjust=True`), resampled to daily close-to-close log
returns. **The extreme-selloff threshold is the bottom-decile value already frozen in USD/JPY-N's own
pre-registration (−0.015793, computed from MNQ's 2020-2023 dev-block data)** — reused verbatim, not recomputed,
because this threshold is a property of MNQ's own return distribution alone and has no dependence on which FX
pair the response variable happens to be; recomputing an identical number from the identical source data would
add no information and risks looking like an undisclosed re-derivation. This is explicitly different from the
extreme-move-reversal (H) family, where the threshold was properly derived fresh per pair because it was
computed from each pair's own response-variable distribution.

**Response (EUR/USD)**: for every MNQ trading day `t` classified as extreme-selloff, take EUR/USD's own forward
1-day log return, `t → t+1` (the next EUR/USD trading day after MNQ day `t`'s own calendar date) — lagged,
forward-predictive, not same-day contemporaneous co-movement, matching N's own construction exactly.

**Group A = "extreme selloff"** vs. **Group B = "ordinary"**, identical definitions to N.

**Statistical tool**: `block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5`.

## 3. Sample period and split — identical to USD/JPY-N's own disclosed departure

Development block: 2020-01-01 to 2023-12-31 (MNQ-data-availability-driven, per N's own §4 disclosure).
Validation block: 2024-01-01 to 2024-12-31. 2025 not used, matching N's own convention.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed negative (Group A mean < Group B mean).
Gate 2 (validation block): same construction, threshold reused unchanged, run and reported regardless of Gate
1's outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_I_equity_selloff_risk_currency"`, phase 5, trial 9 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that this is the same underlying mechanism as USD/JPY-N (§1 — explicitly a
different, EUR-appropriate mechanism, not a mirror). No claim about same-day contemporaneous co-movement. MNQ
is used purely as a data source (0.11/0.12) — no MNQ-track conclusion is treated as evidence here.
