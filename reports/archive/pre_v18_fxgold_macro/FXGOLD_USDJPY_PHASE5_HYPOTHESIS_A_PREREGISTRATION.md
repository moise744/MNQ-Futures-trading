# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis A Pre-Registration: 10-Year Treasury Yield Changes as a Leading Indicator for USD/JPY

**Track:** FX & XAU/USD (Kathy-Lien-informed), pair: **USD/JPY**. **Phase:** 5 (first formally pre-registered
hypothesis for this pair — the first hypothesis of any kind for this track, following the RESEARCH_RULES.md
0.15/0.20-mandated Discovery-phase corpus read, `reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`, 262
seeds, complete as of round 88). **Status:** FROZEN before any result is seen. No change to anything below may
be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate

Kathy Lien Research Foundation seed **#29** (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` §5):
"10-year Treasury yield changes as a leading indicator for USD/JPY specifically" — a direct, single-pair
level-and-direction claim ("bond yields is the leading indicator for dollar yen"), attributed to Boris
Schlossberg during a live FOMC/reaction session. Explicitly logged in that report as "testable as a raw-edge
lagged-yield-change → forward-USD/JPY-return regression before any entry-timing layer" — this pre-registration
does exactly that, per RESEARCH_RULES.md 0.2's raw-edge-first sequencing (mechanism tested before any signal/entry
refinement is layered on top).

Chosen as the FIRST hypothesis for this track for three reasons, stated explicitly rather than left implicit:
(1) it is the single most-repeated, most-central mechanism across the entire 262-seed corpus — a version of
the US-rate/dollar-strength relationship appears in some form in dozens of seeds (central-bank divergence #1,
the gold/real-yield family, DXY-driver seed #5, and more) and USD/JPY is the specific pair this session named
it for explicitly; (2) it requires no new external data acquisition beyond what this project already owns —
FRED's DGS10 series is already downloaded and current through 2026-08-06 (`data/external_macro/fred_dgs10.csv`,
originally fetched for MNQ-track Hypotheses SS/ZZZ/FFF), and the raw-edge construction is a direct structural
analog of that already-validated MNQ methodology (`scripts/phase5_hypothesis_zz_2yr_yield.py`), reused rather
than reinvented (RESEARCH_RULES.md 0.11); (3) per RESEARCH_RULES.md §1/0.12's non-transfer principle, the MNQ-track finding for
the *analogous* construction (a nominal/real yield vs. equity-index relationship) is **not** assumed to
transfer here — USD/JPY is a currency pair, not an equity index, and the proposed causal mechanism is entirely
different (rate-differential/carry attractiveness of the dollar vs. yen, not a discount-rate effect on equity
valuations) — this is a fresh hypothesis on fresh evidence, not a reopening or an inherited result.

## 2. Mechanism, named participant, and sign (0.6, 0.7)

**Mechanism**: rising US Treasury yields, holding Japanese yields roughly constant, widen the US-Japan
interest-rate differential, making USD-denominated fixed-income assets relatively more attractive to hold than
JPY-denominated ones. This should draw capital flows toward the dollar and away from the yen, predicting
USD/JPY appreciation following a yield increase (and depreciation following a yield decrease) — a **positive**
relationship between the yield change and the pair's forward return.

**Named participant on the other side of the trade**: an investor or institution holding JPY-funded positions
(or JPY-denominated assets) who does not immediately reprice/rebalance in response to a shift in the US-Japan
rate differential — the classic uncovered-interest-parity-violation / carry-trade counterparty already
extensively documented in this project's own MNQ-track work on the JPY carry-unwind mechanism (Hypothesis QQQ,
`reports/PHASE5_HYPOTHESIS_QQQ_RESULTS.md`) and repeatedly referenced across the Kathy Lien seed corpus (seeds
#61, #58-area carry-trade-funding material). This hypothesis tests the **forward-flow (yield-rising →
dollar-strengthening)** direction of that same broad rate-differential mechanism, not the crisis-unwind
direction QQQ already tested and falsified on MNQ (QQQ found no significant contagion effect on MNQ from sharp
yen strengthening — a different claim, on a different instrument, not reopened or contradicted by this test).

**Sign, stated in advance**: **positive** — a rise in the 10-year yield predicts USD/JPY appreciation over the
following period. This is the plain reading of the source quote ("bond yields is the leading indicator for
dollar yen," stated in a session where a hot CPI print sent yields and USD/JPY higher together) and is
consistent with standard uncovered-interest-parity/carry reasoning. Not assumed to be correct — reported
whichever way the data actually points, per 0.6/0.7.

## 3. Construction — frozen

**Predictor**: `yield_change[t] = DGS10[t] - DGS10[t-1]` — the DAILY change in the 10-Year Treasury Constant
Maturity Rate (FRED series DGS10), a business-day series. `t` and `t-1` are consecutive DGS10 observation dates
(handles US market holidays via the series' own native calendar, no manual holiday list needed).

**Target**: `fwd_return[t+1] = ln(USDJPY_close[t+1]) - ln(USDJPY_close[t])` — the next trading day's
log return of USD/JPY, computed from the **daily close** of the canonical Dukascopy 1-minute corpus, resampled
to daily via `engine/fx_corpus.py`'s `resample(df, "1D")` (RESEARCH_RULES.md 0.3 — never a separate vendor pull for a
coarser timeframe). Daily close is defined as the last available 1-minute bar's close on each UTC calendar day
(the corpus's own native resampling convention, consistent with how this project's XAU/USD daily-frequency
hypotheses are constructed).

**Timing / no-lookahead check, stated explicitly**: `yield_change[t]` is a fact fully knowable by the close of
US Treasury market trading on day `t` (roughly 3:00 PM ET), which is *before* `USDJPY_close[t]` (the FX day's
own UTC-calendar close, which for practical purposes covers activity through the following morning in Asia).
To avoid any ambiguity about same-day contamination, the **primary test uses a full one-day lag**:
`yield_change[t]` (known by the end of day `t`) predicts `fwd_return[t+1]` (day `t` close to day `t+1` close) —
i.e., the change is fully "old news" by the time the predicted return window begins. This mirrors the exact lag
convention already used and defended in the MNQ-track's own ZZ/FFF/GGG family.

**Matching**: inner-join `yield_change` and USD/JPY daily closes on calendar date, dropping any day where either
series has no observation (US market holidays when Treasury doesn't trade but FX markets are thin but still
technically open, and vice versa for Japanese holidays) — the same pragmatic matching convention already used
in `phase5_hypothesis_zz_2yr_yield.py`.

## 4. Sample period and split (RESEARCH_RULES.md 0.8, 0.24 pt.8 — a fresh split for this pair, not inherited from any
other instrument or track)

USD/JPY 1-minute Dukascopy data available for this track spans **2008 → 2026** (2008-2018 already downloaded
and compiled in a prior session as auxiliary data for the XAU/USD track's own Hypothesis H20 lead-lag test;
2019-2026 downloaded fresh this session specifically for this hypothesis). A dedicated Phase 2 corpus audit of
this exact range (`reports/FXGOLD_USDJPY_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md`) is run before this
hypothesis's own test script executes, verifying the compiled data's own integrity independently (RESEARCH_RULES.md
0.7's "purge/embargo actually applied, not just described" discipline, generalized here to basic data-quality
verification) — this pre-registration is written before that audit's numeric results are known, and the split
boundaries below are fixed **by calendar year**, not tuned to whatever the audit happens to find, so nothing
about the split itself can be influenced by a peek at the data.

- **Development block: 2008-01-01 → 2021-12-31** (14 years) — spans multiple genuinely distinct US rate
  regimes (the 2008 GFC/ZIRP transition, the 2015-2018 Fed hiking cycle, 2020 COVID emergency cuts, and the
  start of the 2021 policy pivot), giving this raw-edge test real regime diversity to be tested across, not a
  single trending environment.
- **Validation block: 2022-01-01 → 2024-12-31** (3 years) — genuinely out-of-sample, includes the 2022
  aggressive Fed hiking cycle and the associated large USD/JPY rally, a materially different regime from most
  of the development block's own low-rate years — a real test of whether the relationship generalizes, not
  merely a continuation of the same conditions the development block was fit to.
- **Holdout: 2025-01-01 → 2026-08-17 (most recent available data)** — reserved, untouched by this or any
  future USD/JPY hypothesis until a full assembled strategy is ready for its own one-shot final check, per this
  project's own standing one-shot-holdout discipline (0.8). **Not used anywhere in this pre-registration or its
  own test script.**

## 5. Statistical test and decision rule

**Gate 1** (primary, development block only): `block_bootstrap_correlation(yield_change, fwd_return_1d,
block_size=1, n_bootstrap=5000, seed=0)` (`engine/features/significance.py`, the same tool already used for the
MNQ-track's ZZ/FFF/GGG family) — correlation between the lagged yield change and the next-day USD/JPY log
return, development block only.

- **α = 0.05, one-tailed in the pre-registered direction (positive)** — a positive, significant correlation is
  required; a negative or null correlation FALSIFIES the hypothesis regardless of significance level, per 0.7's
  discipline against re-specifying the sign after seeing the result.

**Gate 2** (only if Gate 1 passes): the same correlation re-computed on the **validation block** (2022-2024),
independently, with the exact same construction, sign requirement, and α — no threshold, filter, or parameter
may be adjusted between Gate 1 and Gate 2 (0.7, 0.20).

- **Gate 1 fails (p ≥ 0.05, or correctly-signed-but-not-significant, or wrong-signed) → NOT SUPPORTED.**
- **Gate 1 passes, Gate 2 fails → NOT SUPPORTED** (a genuine near-miss is disclosed as such, not treated as a
  partial success, matching this project's own standing precedent for this exact failure pattern, e.g. MNQ
  Hypothesis FFF).
- **Gate 1 and Gate 2 both pass → SUPPORTED at the raw-edge level.** This is explicitly **not** a trading
  strategy or a profitability claim (0.2's raw-edge/signal-entry/execution separation) — a supported raw edge
  only licenses proceeding to signal/entry-layer research (RESEARCH_RULES.md 0.2's entry-earns-its-place checklist),
  never a direct jump to Stage 2 strategy assembly.

**Secondary horizons (5-day, 10-day forward returns) are computed and reported for descriptive context
alongside the primary 1-day result, exactly as the ZZ/FFF template already does, but play no role in the
decision rule** — only the 1-day horizon is pre-registered as primary, avoiding any temptation to pick
whichever horizon happens to look best after the fact (0.7, 0.19).

## 6. Variant-budget logging

**A fresh variant budget is declared for USD/JPY, per RESEARCH_RULES.md 0.24 pt.8**: `fxgold_usdjpy_track` budget =
**40** trials, a deliberate, modest, explicitly-declared starting number (smaller than MNQ's original 45 and
XAU/USD's 50, reflecting that this is a brand-new instrument within an already-mature framework, not a
claim about how promising it will turn out to be) — logged in `config/project_config.yaml`. Raising this number
later follows the same explicit-disclosure discipline already established for MNQ (v17.3/17.4/17.6/17.7) and
XAU/USD, restated here for this pair specifically.

`hypothesis_id="FXGOLD_USDJPY_A_dgs10_yield_change"`, phase 5, trial 1 of the declared 40 — logged via the new,
dedicated `engine/fxgold_usdjpy_variant_budget.py` ledger (never pooled with MNQ's, XAU/USD's, or any other FX
pair's own ledger, per 0.24 pt.8).

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different yield series (DGS2, DFII10 real yield, the 2s10s slope), a different lag structure, a different
target horizon promoted to primary, or a different currency pair would each be a new, separately-logged
variant/hypothesis, not a re-run of this one under a different name.

## 8. What this pre-registration explicitly does not claim

This tests the **raw edge only** (0.2) — whether the yield-change/USD-JPY relationship exists at all, at daily
resolution, with no entry timing, no execution modeling, no cost analysis, and no position sizing. A SUPPORTED
result here is the necessary first step before any signal/entry research (0.2's own checklist) or any Stage 2
strategy-engineering work (0.14) — it is not itself a strategy, a profitability claim, or a deployment
candidate.
