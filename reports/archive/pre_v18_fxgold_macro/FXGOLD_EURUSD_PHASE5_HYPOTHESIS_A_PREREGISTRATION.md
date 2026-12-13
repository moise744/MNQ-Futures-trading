# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis A Pre-Registration: 10-Year Treasury Yield Changes as a Leading Indicator for EUR/USD

**Track:** FX & XAU/USD, pair: **EUR/USD** (this track's second FX pair). **Phase:** 5, trial 1 of a
freshly-declared budget (RESEARCH_RULES.md 0.24 pt.8 — never pooled with USD/JPY's own ledger). **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and why EUR/USD, second

EUR/USD is the single most liquid FX pair in the world and the pair most directly implicated by Kathy Lien's
own repeatedly-stated central mechanism — central-bank policy divergence (Fed vs. ECB), named seed #1 of the
Phase 1 corpus and referenced explicitly and repeatedly across dozens of transcripts (the ECB rate-decision
reaction sessions, the "sell/buy Euros" reactive-trading examples throughout §2 of the Phase 1 report). Chosen
as this track's second pair specifically to test whether the US-yield-vs-USD-strength mechanism already tested
on USD/JPY (Hypotheses A/B/C, all three NOT SUPPORTED) **generalizes to a structurally different pair** — EUR/USD
sits between two large, broadly comparable advanced-economy central banks (Fed/ECB), unlike USD/JPY's own
idiosyncratic ultra-low-rate/BOJ dynamics — a genuinely informative robustness question, not an assumption in
either direction (RESEARCH_RULES.md 0.12's non-transfer principle applies exactly as strictly here as it did moving
from MNQ to XAU/USD, or from XAU/USD to FX).

**A true bilateral yield-differential test (US minus German/Eurozone yield) was investigated first and
explicitly ruled out for this specific trial**: FRED's own German 10-year long-term-rate series
(IRLTLT01DEM156N) is confirmed accessible (HTTP 200) but is **monthly**, not daily, frequency — incompatible
with this track's own established daily-lag raw-edge construction without a materially different (coarser)
test design. Per RESEARCH_RULES.md 0.18's disclosed-blocker protocol, this is stated explicitly rather than silently
worked around: **this hypothesis tests the US-side yield alone** (mirroring Hypothesis A's own USD/JPY
construction exactly, RESEARCH_RULES.md 0.11 — reuse, not reinvent), not a true bilateral differential. A genuine
US-Eurozone daily yield-differential hypothesis is named as a distinct, separately-justified future candidate,
contingent on locating a suitable daily-frequency Eurozone/German yield source.

## 2. Mechanism, named participant, and sign

**Mechanism** — identical reasoning to USD/JPY Hypothesis A, restated for this pair's own quoting convention:
a rise in US Treasury yields makes USD-denominated assets relatively more attractive, drawing capital toward
the dollar. **EUR/USD is quoted as US dollars per euro** (the inverse convention from USD/JPY's yen-per-dollar
quoting) — so dollar strength implies EUR/USD **depreciation**, the opposite sign from Hypothesis A's own
USD/JPY test, not a different underlying claim.

**Named participant**: the same broad category of investor who does not immediately reprice a
EUR-vs-USD-denominated portfolio allocation in response to a shift in relative yield attractiveness — the
classic uncovered-interest-parity counterparty, restated for this pair.

**Sign, stated in advance**: **negative** — a rise in the 10-year yield predicts EUR/USD depreciation over the
following period.

## 3. Construction — frozen, structurally identical to USD/JPY Hypothesis A

`yield_change[t] = DGS10[t] - DGS10[t-1]` (same already-owned FRED series, reused). `fwd_return[t+1] =
ln(EURUSD_close[t+1]) - ln(EURUSD_close[t])`, computed via `engine/fx_corpus.py`'s `resample(df, "1D")` over
the EUR/USD Dukascopy corpus (this track's own generalized loader, reused unmodified for the second pair —
exactly the design intent stated when it was built). Same one-day lag, same no-lookahead reasoning as
Hypothesis A.

## 4. Sample period and split (RESEARCH_RULES.md 0.8, 0.24 pt.8 — a fresh split for this pair)

EUR/USD 1-minute Dukascopy data spans **2008 → 2026** (2008-2018 pre-existing from a prior session's own
XAU/USD-track auxiliary work; 2019-2026 downloaded fresh this session). A dedicated Phase 2 audit
(`reports/FXGOLD_EURUSD_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md`) is run before this hypothesis's own test
executes. Using **the identical calendar-year split already used for USD/JPY** (deliberate consistency, not
laziness — a different split chosen specifically for this pair would itself raise a legitimate multiple-testing
concern, RESEARCH_RULES.md 0.19):

- **Development: 2008-01-01 → 2021-12-31.**
- **Validation: 2022-01-01 → 2024-12-31.**
- **Holdout (reserved, one-shot, untouched): 2025-01-01 → present.**

## 5. Statistical test and decision rule — identical structure to USD/JPY Hypothesis A

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2).

## 6. Variant-budget logging

**A fresh variant budget is declared for EUR/USD**, per RESEARCH_RULES.md 0.24 pt.8: `fxgold_eurusd_track` budget =
**40** trials (matching USD/JPY's own starting number, for consistency, not because the two pairs are assumed
equally promising). Tracked via a dedicated new ledger, `engine/fxgold_eurusd_variant_budget.py` →
`reports/fxgold_eurusd_variant_budget_log.jsonl`, never pooled with USD/JPY's, XAU/USD's, or MNQ's own ledgers.

`hypothesis_id="FXGOLD_EURUSD_A_dgs10_yield_change"`, phase 5, trial 1 of the declared 40.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A true bilateral yield-differential construction (once a suitable daily Eurozone/German yield source is
located), a different lag structure, or a different horizon promoted to primary would each be a new,
separately-logged variant/hypothesis.

## 8. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing.
