# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis S Pre-Registration: April Calendar-Month Seasonality

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 19 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the April calendar-month seasonality replication

USD/JPY Hypothesis E tested Kathy Lien seed #61's own "April is historically strong for USD/JPY" claim and
found a decisive development-block rejection (wrong-signed, p=0.5188). EUR/USD Hypothesis S tested the same
generalized "April is seasonally dollar-strong" claim and found a genuine wrong-signed near-miss on
development (p=0.1124) rather than a decisive rejection, with a validation-block-only correctly-signed but
non-significant lean explicitly flagged as confounded by sharing the identical 2022-2024 window and the
identical 3 calendar Aprils with USD/JPY-E — meaning EUR/USD-S's own apparent partial cross-pair "agreement"
with USD/JPY-E was disclosed as likely reflecting one shared macro regime, not independent confirmation.
**GBP/USD has never been tested for this calendar effect.** This hypothesis completes the replication across
all three pairs and is genuinely useful precisely because it provides a third, structurally distinct currency
pair — sterling shares neither JPY's carry-trade/BoJ-divergence dynamics nor EUR's own status as the single
largest DTWEXBGS component currency — even though its own validation-block calendar window still necessarily
overlaps the same 2022-2024 period already flagged as confounding for the other two pairs' own cross-pair
comparison.

**Generalization, stated explicitly, matching EUR/USD-S's own standard**: the original seed's own wording is
USD/JPY-specific; this hypothesis tests the generalized "April is seasonally dollar-strong" claim on GBP/USD,
not a GBP-specific seasonal claim with its own independent source. No result is assumed to transfer from either
prior leg (RESEARCH_RULES.md 0.12).

## 2. Mechanism, named participant, and sign

**Mechanism**: identical disclosure standard to USD/JPY-E and EUR/USD-S's own — no single decisive causal story
is offered; this remains an explicitly weaker, purely empirical/statistical claim (RESEARCH_RULES.md 0.15's "neither
auto-rejected nor auto-accepted" standard for calendar claims), disclosed honestly rather than papered over.

**Named participant**: no single, specific counterparty is named — an explicit, disclosed departure from this
track's usual "name the loser" standard (RESEARCH_RULES.md 0.6), matching both prior legs' own disclosure.

**Sign, stated in advance**: **negative** — matching EUR/USD Hypothesis S's own sign (no additional flip
between pairs sharing the same quoting convention). GBP/USD, like EUR/USD, is quoted USD-per-GBP, the inverse
convention from USD/JPY's own JPY-per-USD.

## 3. Construction — frozen, identical to USD/JPY-E and EUR/USD-S except the FX pair

For every trading day `t` in the development block, compute the realized daily log return
`daily_ret[t] = ln(close[t]) − ln(close[t−1])`. Partition into **Group A = April** (`month == 4`), **Group B =
all other months** (`month != 4`). **Statistical tool**: `block_bootstrap_difference`, `block_size=5` for both
groups (identical to both prior legs' own convention).

## 4. Sample period and split — identical to both prior legs and every prior GBP/USD hypothesis (0.19 consistency)

Development block: 2008-01-01 to 2021-12-31 (14 distinct Aprils). Validation block: 2022-01-01 to 2024-12-31
(3 distinct Aprils, a small but honestly-disclosed sample for Gate 2). Holdout: 2025-present, reserved,
untouched. **Disclosed explicitly, per §1**: GBP/USD's own validation-block Aprils are the same 3 calendar
Aprils already flagged as a shared, non-independent macro window for USD/JPY-E and EUR/USD-S — any Gate 2
result here should be read with that same shared-window caveat, not as an independent third confirmation of
whatever direction the other two pairs' own validation blocks lean.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference(April_returns, non_April_returns, block_size_a=5,
block_size_b=5)`, α=0.05, one-tailed negative (April mean < non-April mean). Gate 2 (validation block):
identical construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy; and, given the disclosed
  shared-window caveat above, any SUPPORTED disposition here would itself need to be read cautiously given the
  Gate 2 sample's own overlap with the other two pairs' own validation windows).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_S_april_seasonality"`, phase 5, trial 19 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2). No specific causal mechanism or named loser is asserted (§2). No claim that GBP/USD's own
result will match either prior leg's own outcome — each pair's own result stands on its own evidence per
RESEARCH_RULES.md 0.12. RESEARCH_RULES.md 0.7's staleness gate applies with particular force to any seasonal/calendar finding.
