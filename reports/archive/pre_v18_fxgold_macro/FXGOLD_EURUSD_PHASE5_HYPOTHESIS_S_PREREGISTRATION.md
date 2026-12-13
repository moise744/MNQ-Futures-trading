# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis S Pre-Registration: April Calendar-Month Seasonality

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 19 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — closing the final known coverage gap: EUR/USD and GBP/USD were never tested for April calendar-month seasonality

USD/JPY Hypothesis E tested Kathy Lien seed #61's own claim ("April specifically as historically strong for
USD/JPY, weak for JPY itself") and found a **clean, decisive rejection on the development block** (wrong-
signed, p=0.5188), with a validation-block-only correctly-signed-and-nominally-significant result explicitly
caveated in advance and again in the results as resting on only 3 distinct Aprils, a genuinely thin basis
regardless of the nominal p-value — overall NOT SUPPORTED. **EUR/USD and GBP/USD have never been tested for
this same calendar effect.** This is the last of the previously-identified known coverage gaps; closing it for
both remaining pairs completes the full family.

**Generalization, stated explicitly**: the original seed's own wording is USD/JPY-specific ("weak for JPY
itself"), but the underlying claim — April as a seasonally dollar-strong month — is not inherently tied to any
one currency pair; a genuine broad-dollar seasonal effect, if real, should show up (with the appropriate sign
flip) against other major currencies too. This hypothesis tests the generalized "April is seasonally
dollar-strong" claim on EUR/USD, not a EUR-specific seasonal claim with its own independent source — this
distinction is stated explicitly rather than left ambiguous, and no result is assumed to transfer from
USD/JPY-E per RESEARCH_RULES.md 0.12.

## 2. Mechanism, named participant, and sign

**Mechanism**: identical disclosure standard to USD/JPY-E's own — no single decisive causal story is offered.
Candidate explanations remain speculative (Japan's own fiscal-year-end portfolio-rebalancing flows spilling
into early April was the original seed's own implicit frame, specific to JPY and not obviously applicable to
EUR; a broader "April effect" in US dollar flows, if real, could stem from US tax-season capital repatriation,
Q1 corporate-earnings-driven flows, or a purely statistical artifact of a finite historical sample with no true
mechanism at all). This hypothesis is explicitly a weaker, purely empirical/statistical claim rather than a
mechanism-grounded one — RESEARCH_RULES.md 0.15's "neither auto-rejected nor auto-accepted" standard for calendar
claims applies exactly as it did for USD/JPY-E, disclosed honestly here rather than papered over.

**Named participant**: no single, specific counterparty is named — an explicit, disclosed departure from this
track's usual "name the loser" standard (RESEARCH_RULES.md 0.6), matching USD/JPY-E's own disclosure.

**Sign, stated in advance**: **negative** — EUR/USD's own daily returns during April are predicted to be
*lower*, on average, than during all other months (broad dollar strength in April implies EUR weakening
against the dollar, the mirror-opposite sign from USD/JPY-E's own positive convention, following the identical
quoting-convention flip already established throughout this track).

## 3. Construction — frozen, identical to USD/JPY-E except the FX pair and sign

For every trading day `t` in the development block, compute the realized daily log return
`daily_ret[t] = ln(close[t]) − ln(close[t−1])`. Partition into **Group A = April** (`month == 4`), **Group B =
all other months** (`month != 4`). **Statistical tool**: `block_bootstrap_difference`, `block_size=5` for both
groups (identical to USD/JPY-E's own, a judgment call disclosed as such, not a fitted parameter).

## 4. Sample period and split — identical to USD/JPY-E and every prior EUR/USD hypothesis (0.19 consistency)

Development block: 2008-01-01 to 2021-12-31 (14 distinct Aprils). Validation block: 2022-01-01 to 2024-12-31
(3 distinct Aprils, a small but honestly-disclosed sample for Gate 2, matching USD/JPY-E's own explicit
caveat). Holdout: 2025-present, reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference(April_returns, non_April_returns, block_size_a=5,
block_size_b=5)`, α=0.05, one-tailed negative (April mean < non-April mean). Gate 2 (validation block):
identical construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.
**Disclosed in advance, matching USD/JPY-E's own standard**: Gate 2's own April sample is only 3 calendar
months, a genuinely small sample for a seasonal claim — any Gate 2 result should be read with this caveat
explicit, not treated as equally powered to Gate 1.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy; and, given the small Gate 2
  April sample, any SUPPORTED disposition here would itself warrant treating this as weaker evidence than a
  correlation-based hypothesis with comparable p-values, matching USD/JPY-E's own explicit disclosure).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_S_april_seasonality"`, phase 5, trial 19 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2). No specific causal mechanism or named loser is asserted (§2, matching USD/JPY-E's own
disclosed departure from the usual standard). No claim that EUR/USD's own result will match USD/JPY-E's own
decisive dev-block rejection — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12. RESEARCH_RULES.md
0.7's staleness gate applies with particular force to any seasonal/calendar finding, since well-known calendar
anomalies are a classic case of easily-interpreted public information markets have had ample opportunity to
price away.
