# XAU/USD Phase 5 — Hypothesis H63 Pre-Registration: US Presidential Election-Year Seasonality

**Track:** XAU/USD. **Phase:** 5 — a pure calendar/seasonality mechanism, sourced from the Kathy Lien Research
Foundation corpus (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` seed #88), never before tested on
this track. **Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** This is the LAST remaining trial
under the current 65-trial XAU/USD variant-budget ceiling (64 of 65 used) — spent deliberately on a candidate
that reuses already-verified infrastructure and requires no new data acquisition, per this project's own
established discipline for a final-trial spend (matching the MNQ track's own recent Hypothesis DDDDDDD
precedent).

## 1. Candidate and novelty check

Seed #88 (v17.76 revision-log entry, `2024 Market Preview` transcript): "US presidential *reelection*-year
seasonality, a pure calendar/political-cycle claim (S&P has not declined in a reelection year since 1952; the
dollar rallied in 9 of 11 election years)." This exact construction (election-year vs. non-election-year daily
returns, via `block_bootstrap_difference`, a two-block dev/validation design) was already tested on all three
FX pairs this track has (Hypothesis X/USD-JPY, W/EUR-USD, W/GBP-USD — all NOT SUPPORTED, a genuine 3-way
divergence, no two pairs sharing the same failure shape). **A full-text search of every `XAUUSD_PHASE5_
HYPOTHESIS_H*` report confirms election-year seasonality has never been tested for XAU/USD** — H13 tested a
different calendar mechanism entirely (Indian/Chinese wedding-season and Lunar New Year physical-demand
seasonality, a specific-months claim, not a year-identity claim). This is a genuinely new hypothesis for this
instrument, reusing an already-established construction (RESEARCH_RULES.md 0.11) on a genuinely untested target.

## 2. Mechanism and predicted sign

The seed's own stated mechanism is dollar-strength-driven (a reelection-year policy/political-continuity
effect predicted to support the incumbent-country's own currency and broad risk assets). Since XAU/USD is
USD-per-ounce priced, a stronger dollar in election years would predict a **NEGATIVE** relationship (gold
falls when the dollar is seasonally supported) — the same logic already applied on the FX-pairs track when
translating this seed's own dollar-centric claim to a non-USD-numeraire instrument. **Predicted sign:
NEGATIVE.** Named loser (RESEARCH_RULES.md 0.6): a trader assuming gold's own seasonal pattern is independent of the
US political calendar, missing a real (if speculative) political-cycle liquidity/policy-continuity effect on
the dollar that would show up as a gold headwind in election years specifically.

**Honestly disclosed in advance**: this is one of the weaker-mechanism calendar candidates already tested on
this project (matching the same caveat already applied to the FX pairs' own versions and to XAU/USD's own H59
seasonality test) — no crisp, individually-falsifiable causal chain, a plausible political/behavioral claim
at best. Tested anyway per RESEARCH_RULES.md 0.15's explicit non-auto-rejection of calendar-pattern claims, held to the
identical two-gate bar as every other hypothesis.

## 3. Construction (frozen)

- **Data**: XAU/USD daily closes (resampled from the canonical M1 Dukascopy corpus, RESEARCH_RULES.md 0.11 — no new
  data acquisition).
- **Predictor**: a fixed, historically-defined set of US presidential election years: {2004, 2008, 2012, 2016}
  in the development block; {2020} in the validation block (the only election year 2019-2022 contains — a
  disclosed, unavoidable small-sample caveat for Gate 2, exactly as already disclosed for the FX-pairs'
  versions of this test).
- **Target**: daily log return, `election-year days` vs. `non-election-year days`.
- **Test**: `block_bootstrap_difference` (block_size=5), two-sided construction, gated on the predicted
  negative sign.
- **Development block**: 2003-05-05 to 2018-12-31 (XAU/USD's own standard dev window). **Validation block**:
  2019-01-01 to 2022-12-31 (XAU/USD's own standard validation window). **The 2023-2026 one-shot holdout is
  NOT touched by this trial.**

## 4. Decision rule (frozen)

- **Gate 1 (dev)**: PASS iff the election-vs-non-election difference is correctly signed (negative) AND
  p < 0.05.
- **Gate 2 (validation, reached only if Gate 1 passes)**: PASS iff correctly signed (negative) AND p < 0.05,
  reported for transparency regardless.
- **Overall SUPPORTED** iff both gates pass. No threshold, year list, or split boundary may be adjusted after
  seeing any result (RESEARCH_RULES.md 0.7/0.20).

## 5. What this does and does not affect

Does not reopen or touch any of the three FX pairs' own already-closed election-year hypotheses (Hypothesis
X/USD-JPY, W/EUR-USD, W/GBP-USD) — this is a fresh, independent test on a different instrument (RESEARCH_RULES.md
0.12's non-transfer principle). Does not touch H13's own already-closed physical-demand-seasonality
disposition — a structurally distinct calendar mechanism. **This is the final trial under the current 65-trial
XAU/USD ceiling — after this result, the XAU/USD track's Discovery-phase budget will be fully exhausted (65 of
65 used, 0 remaining), matching the FX pairs' own already-exhausted state (40/40 each), unless the owner
explicitly authorizes a further raise.**
