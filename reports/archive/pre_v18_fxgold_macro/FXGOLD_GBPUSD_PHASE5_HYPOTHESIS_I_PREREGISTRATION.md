# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis I Pre-Registration: Equity-Selloff Risk-Currency Barometer

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 9 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — third and final leg of the equity-selloff replication with USD/JPY-N and EUR/USD-I

Completes the three-pair equity-selloff/risk-barometer family started with USD/JPY Hypothesis N (carry-
funding-unwind mechanism, NOT SUPPORTED) and EUR/USD Hypothesis I (flight-to-USD-safety/risk-currency
mechanism, NOT SUPPORTED, `reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_I_RESULTS.md`). **This is not a mirror
re-specification of either prior result** (RESEARCH_RULES.md 0.7) — the mechanism for GBP/USD is independently
justified below, and shares its underlying logic with EUR/USD-I's own (not USD/JPY-N's), since sterling, like
the euro, is a risk-correlated currency rather than a carry-funding currency, matching the treatment already
established for this pair on the analogous VIX-based mechanism (GBP/USD Hypothesis B mirrored EUR/USD's own
Hypothesis C sign logic, not USD/JPY's own opposite-signed C).

**Mechanism**: during a sharp, extreme equity-index selloff, capital broadly rotates out of risk-correlated
currencies — including sterling, which trades pro-cyclically with global growth/risk sentiment and carries
its own structural vulnerability (the UK's persistent twin current-account/fiscal deficits, which make GBP
particularly reliant on continued foreign capital inflows that a risk-off shock would interrupt) — and into the
US dollar as a safe-haven/liquidity destination, mechanically weakening GBP/USD specifically during and
immediately after severe equity drawdowns.

**Named participant**: global macro/risk-parity funds and other pro-cyclical asset allocators reducing GBP-
denominated risk exposure and reallocating to USD-denominated safe assets under stress — the same diffuse but
structurally motivated flow already named in EUR/USD-I's own §2.

**Sign, stated in advance**: **negative** — GBP/USD's forward 1-day return following an MNQ bottom-decile
selloff day is lower than following an ordinary day (dollar strengthens against sterling).

## 2. Construction — frozen, reuses the already-computed MNQ threshold (not pair-specific)

Identical construction to USD/JPY-N and EUR/USD-I: MNQ's continuous front-month 1-minute series
(`engine.corpus.load_continuous_front_month`, `roll_adjust=True`), resampled to daily close-to-close log
returns. **The extreme-selloff threshold is the bottom-decile value already frozen in USD/JPY-N's own
pre-registration (−0.015793)** — reused verbatim a third time, since it is a pure property of MNQ's own
return distribution and has no dependence on which FX pair the response variable happens to be.

**Response (GBP/USD)**: for every MNQ trading day `t` classified as extreme-selloff, GBP/USD's own forward
1-day log return, `t → t+1` — lagged, forward-predictive, matching N and I exactly.

**Group A = "extreme selloff"** vs. **Group B = "ordinary"**, identical definitions.

**Statistical tool**: `block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5`.

## 3. Sample period and split — identical to N and I

Development block: 2020-01-01 to 2023-12-31. Validation block: 2024-01-01 to 2024-12-31. 2025 not used.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed negative (Group A mean < Group B mean).
Gate 2 (validation block): same construction, threshold reused unchanged, run and reported regardless of Gate
1's outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_I_equity_selloff_risk_currency"`, phase 5, trial 9 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim about same-day contemporaneous co-movement. MNQ is used purely as a data source
(0.11/0.12) — no MNQ-track conclusion is treated as evidence here. No claim that GBP/USD's own result will
match EUR/USD-I's own, despite the shared mechanism logic — each pair's own result stands on its own evidence
per RESEARCH_RULES.md 0.12.
