# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis C Pre-Registration: WTI Oil Price Changes as a Leading Indicator for GBP/USD via a North Sea Petro-Currency Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 3 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — genuinely distinct from Hypotheses A/B

Hypothesis A tested a rate-differential channel; Hypothesis B tested risk-sentiment (VIX). **This hypothesis
tests an oil/terms-of-trade channel** — genuinely distinct from either (RESEARCH_RULES.md 0.19) — but with a
**structurally opposite mechanism and predicted sign** from the only other oil hypothesis in this track
(USD/JPY Hypothesis D, `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_D_RESULTS.md`, NOT SUPPORTED).

**Why the opposite sign, stated explicitly**: Japan is overwhelmingly a net oil *importer*, so USD/JPY-D
predicted rising oil weakens Japan's terms of trade and depreciates the yen (USD/JPY up). The UK, historically,
has been a North Sea oil *producer* — during the 1980s-1990s peak, a genuine net exporter — giving sterling a
documented, if partial, "petro-currency" character in parts of the FX-literature and practitioner discussion
(the Kathy Lien seed corpus's own oil-as-CAD-driver candidate, seed #26, and the broader commodity-currency
framing that motivated it, extends this same logic to other oil-linked currencies; GBP is a weaker, more
historically dated instance of the same idea than CAD or NOK).

**A disclosed mechanism-weakening caveat, stated honestly in advance rather than discovered only in the
results**: North Sea production has declined substantially since its ~1999 peak, and the UK's own net
oil-trade position weakened materially and became inconsistent (net importer in some years, closer to balanced
in others) for a meaningful portion of this hypothesis's own 2008-2021 development block. **This mechanism is
therefore expected to be considerably weaker and less reliable over this specific sample period than the
"UK as oil exporter" framing alone would suggest** — this is disclosed explicitly as a reason a null result here
would be unsurprising, not a reason to avoid testing it (RESEARCH_RULES.md 0.15's explicit non-auto-rejection of a
candidate merely because its own mechanism has become weaker or contested over time).

## 2. Mechanism, named participant, and sign

**Mechanism**: rising oil prices, to the extent the UK retains any net oil-exporter characteristics, improve
the UK's own terms of trade and current-account position, supporting sterling. This is the mirror-image
mechanism from USD/JPY-D's own net-importer framing, applied to a different, only partially comparable
currency.

**Named participant**: UK oil-and-gas-sector export revenue flows and the broader current-account-balance
channel — a diffuse, macro-level participant rather than a specific identifiable trader counterparty, the same
kind of disclosed limitation already present in this track's own calendar-seasonality hypothesis (E).

**Sign, stated in advance**: **positive** — WTI oil price increases predict GBP/USD appreciation over the
following period.

## 3. Construction — frozen

`oil_change[t] = DCOILWTICO[t] - DCOILWTICO[t-1]` (FRED series DCOILWTICO, already downloaded and verified,
reused unmodified from USD/JPY-D per RESEARCH_RULES.md 0.11). `fwd_return[t+1] = ln(GBPUSD_close[t+1]) -
ln(GBPUSD_close[t])`. Same one-day lag, same no-lookahead reasoning as every prior hypothesis in this track.

## 4. Sample period and split — identical to GBP/USD-A/B, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).
Per this track's own standing caution (`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`),
any Gate-2-only pass is read with elevated default skepticism — Gate 1 remains this hypothesis's own decisive
test.

## 5. Statistical test and decision rule — identical structure to prior hypotheses

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — and, per §1's disclosed caveat, would be a genuinely
  notable finding given the mechanism's own expected weakening over this sample period, worth a closer look at
  whether it holds more strongly in the earlier vs. later portion of the development block).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_C_oil_petrocurrency"`, phase 5, trial 3 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No claim
that GBP is currently, or was throughout the full sample period, a genuine petro-currency in the way CAD or NOK
are — this is disclosed as a weaker, more historically contingent version of that mechanism (§1).
