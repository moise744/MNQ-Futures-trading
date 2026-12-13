# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis OO Pre-Registration: Housing Starts Growth (HOUST) — Housing-Sector-Activity/Discount-Rate Channel

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_fxgold_usdjpy_oo_housing_starts_growth.py` is run. Neither the development nor the
validation block has been examined.

## Background

Directly following the resumption of USD/JPY work (owner-authorized budget raise, 40→50, 2026-09-01). Housing
Starts (HOUST) month-over-month log growth was already tested on EUR/USD (Hypothesis FF, **NOT SUPPORTED**,
Gate 2 fails) and considered but explicitly deferred for USD/JPY at the time due to that pair's own
then-critically-scarce budget (disclosed in `FXGOLD_EURUSD_PHASE5_HYPOTHESIS_FF_PREREGISTRATION.md`: "tested
EUR/USD-first given USD/JPY's own critically scarce budget"). This is the natural, already-anticipated
completion of that deferred step, not a fresh idea invented for this round — confirmed via a full-text search
of `reports/fxgold_usdjpy_variant_budget_log.jsonl` that HOUST has never been tested for this pair, alongside
several other real-economy discount-rate-channel predictors already tested on EUR/USD and/or GBP/USD but not
USD/JPY (durable goods orders, JOLTS quits/openings, trade balance, money supply) — HOUST chosen first as the
most directly comparable to USD/JPY's own already-tested real-economy family (EE/II/KK/HH/MM), a hard,
forward-looking release genuinely distinct from every already-tested USD/JPY predictor.

**Per RESEARCH_RULES.md 0.12's non-transfer principle, EUR/USD-FF's own NOT SUPPORTED disposition is not assumed to
carry over** — this is tested fresh on USD/JPY's own data, on its own merits, not reopened or pre-judged by
the EUR/USD result.

## Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Housing starts are a hard, forward-looking release reflecting real construction-sector activity — a leading
indicator of broader economic momentum and, via the standard discount-rate channel, of the Fed's own
policy-path urgency (stronger housing activity → less rate-cut urgency → dollar strength → USD/JPY rises,
since USD/JPY is quoted as JPY-per-USD, the opposite convention from EUR/USD and GBP/USD). Named loser: a
trader ignoring housing-sector activity data who is structurally slower to reprice USD/JPY's own path than one
incorporating this genuinely forward-looking release.

## Data

`data/external_macro/fred_houst.csv` (already owned, used previously for EUR/USD-FF, MNQ, and the XAU/USD
track — RESEARCH_RULES.md 0.11 data reuse, never a result-transfer per 0.12). Monthly resolution, matching this
track's own already-established monthly-resample convention (Hypotheses Y/HH/II/KK/MM).

## Construction

Mirrors EUR/USD-FF's own exact construction (RESEARCH_RULES.md 0.11), substituting `symbol="usdjpy"` and flipping the
predicted sign to POSITIVE (USD/JPY's own JPY-per-USD quoting convention — the mirror-opposite of EUR/USD's
own USD-per-EUR convention, exactly as this track has done for every other cross-pair predictor reuse):
month-over-month log growth of HOUST in calendar month *m*, vs. USD/JPY's own forward monthly log return
(month *m* → month *m+1*), Pearson correlation.

## Decision Rule (frozen, two gates)

- **Gate 1** (dev block, 2008-2021): correlation POSITIVE and p < 0.05.
- **Gate 2** (validation block, 2022-2024, reported regardless of Gate 1 for transparency): correlation
  POSITIVE and p < 0.05.
- **Overall**: SUPPORTED only if both gates pass. If Gate 1 fails, Gate 2 is still computed and reported (this
  track's own established convention for full transparency), but the hypothesis is NOT SUPPORTED regardless.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

Genuinely new for USD/JPY — first test of this predictor for this pair (confirmed via full-text log search).
Not a reopening of EUR/USD-FF (a different pair, tested on its own merits per 0.12).
