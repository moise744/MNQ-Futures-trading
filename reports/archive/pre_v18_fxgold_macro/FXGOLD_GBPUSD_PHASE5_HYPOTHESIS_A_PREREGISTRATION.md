# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis A Pre-Registration: 10-Year Treasury Yield Changes as a Leading Indicator for GBP/USD

**Track:** FX & XAU/USD, pair: **GBP/USD** (this track's third FX pair). **Phase:** 5, trial 1 of a
freshly-declared budget (RESEARCH_RULES.md 0.24 pt.8 — never pooled with USD/JPY's or EUR/USD's own ledgers).
**Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and why GBP/USD, third

GBP/USD ("cable") is one of the oldest and most heavily-traded FX pairs, and the Bank of England is a
major, independent-policy central bank whose divergence from the Fed is referenced throughout the Kathy Lien
Research Foundation corpus (seed #1's central-bank-divergence mechanism explicitly names BoE alongside
Fed/ECB/BoJ; the FOMC/BoE/ISM-Services quadruple-decision-week session in §2a and the ECB/BoC session in §2h
both treat BoE decisions as a first-class part of the same reactive-trading process already tested for
USD/JPY and EUR/USD). Chosen as this track's third pair to extend the same US-yield-vs-USD-strength test
across a third, independent central-bank relationship — testing whether the mechanism generalizes further,
never assumed either way (RESEARCH_RULES.md 0.12's non-transfer principle applies exactly as strictly here as it did
for EUR/USD).

**A true bilateral yield-differential test (US minus UK gilt yield) was not attempted this trial** — following
the same disclosed reasoning already established for EUR/USD (RESEARCH_RULES.md 0.18): locating and verifying a
suitable daily-frequency UK gilt-yield series was not performed as part of this specific hypothesis, to keep
this first GBP/USD trial structurally identical to the already-tested USD/JPY-A and EUR/USD-A designs
(RESEARCH_RULES.md 0.11 — reuse, not reinvent, for the pair's own *first* hypothesis specifically). A genuine bilateral
UK differential hypothesis is named as a distinct, separately-justified future candidate.

**Explicitly not leaning on the newly-confirmed 2022-2024 anomaly**: per the immediately-preceding Phase 10
diagnostic (`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`), this track's own default
posture toward any future hypothesis is now elevated skepticism of a result that depends primarily on the
2022-2024 validation block. This hypothesis's own decisive test (Gate 1) is the 2008-2021 development block —
a 14-year, cross-regime sample untouched by that specific anomaly — with the validation block reported only for
transparency, exactly as every prior hypothesis in this track has done; no design choice here was made to lean
on 2022-2024 specifically.

## 2. Mechanism, named participant, and sign

**Mechanism** — identical reasoning to USD/JPY Hypothesis A and EUR/USD Hypothesis A, restated for this pair's
own quoting convention: a rise in US Treasury yields makes USD-denominated assets relatively more attractive,
drawing capital toward the dollar. **GBP/USD is quoted as US dollars per pound** (the same USD-as-counter-
currency convention as EUR/USD, the inverse of USD/JPY's yen-per-dollar convention) — so dollar strength
implies GBP/USD **depreciation**, the same sign as EUR/USD-A, opposite of USD/JPY-A.

**Named participant**: the same broad category of investor who does not immediately reprice a
GBP-vs-USD-denominated portfolio allocation in response to a shift in relative yield attractiveness — the
classic uncovered-interest-parity counterparty, restated for this pair.

**Sign, stated in advance**: **negative** — a rise in the 10-year yield predicts GBP/USD depreciation over the
following period.

## 3. Construction — frozen, structurally identical to USD/JPY-A and EUR/USD-A

`yield_change[t] = DGS10[t] - DGS10[t-1]` (same already-owned FRED series, reused). `fwd_return[t+1] =
ln(GBPUSD_close[t+1]) - ln(GBPUSD_close[t])`, computed via `engine/fx_corpus.py`'s `resample(df, "1D")` over
the GBP/USD Dukascopy corpus (this track's own generalized loader, reused unmodified for a third pair — exactly
the design intent stated when it was built). Same one-day lag, same no-lookahead reasoning as prior hypotheses.

## 4. Sample period and split (RESEARCH_RULES.md 0.8, 0.24 pt.8 — a fresh split for this pair)

GBP/USD 1-minute Dukascopy data downloaded fresh this session (bid+ask, 2008-01-01 → 2026-08-16, matching the
other two pairs' own history start). A dedicated Phase 2 audit
(`reports/FXGOLD_GBPUSD_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md`) is run before this hypothesis's own test
executes, following the same independent-verification protocol already used for USD/JPY and EUR/USD. Using
**the identical calendar-year split already used for both prior pairs** (deliberate consistency, not laziness —
a different split chosen specifically for this pair would itself raise a legitimate multiple-testing concern,
RESEARCH_RULES.md 0.19):

- **Development: 2008-01-01 → 2021-12-31.**
- **Validation: 2022-01-01 → 2024-12-31.**
- **Holdout (reserved, one-shot, untouched): 2025-01-01 → present.**

## 5. Statistical test and decision rule — identical structure to prior hypotheses

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes. **Per §1's explicit disclosure above**, any Gate-2-only "pass" here would
be read with the same elevated default skepticism this track now applies to any 2022-2024-concentrated result,
not treated as equally strong evidence to a Gate-1 pass.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2).

## 6. Variant-budget logging

**A fresh variant budget is declared for GBP/USD**, per RESEARCH_RULES.md 0.24 pt.8: `fxgold_gbpusd_track` budget =
**40** trials (matching USD/JPY's and EUR/USD's own starting number, for consistency, not because the three
pairs are assumed equally promising). Tracked via a dedicated new ledger,
`engine/fxgold_gbpusd_variant_budget.py` → `reports/fxgold_gbpusd_variant_budget_log.jsonl`, never pooled with
USD/JPY's, EUR/USD's, XAU/USD's, or MNQ's own ledgers.

`hypothesis_id="FXGOLD_GBPUSD_A_dgs10_yield_change"`, phase 5, trial 1 of the declared 40.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A true bilateral US-UK yield-differential construction (once a suitable daily gilt-yield source is located and
verified), a different lag structure, or a different horizon promoted to primary would each be a new,
separately-logged variant/hypothesis.

## 8. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing.
