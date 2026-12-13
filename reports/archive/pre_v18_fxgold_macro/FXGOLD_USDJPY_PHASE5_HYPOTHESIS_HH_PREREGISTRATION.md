# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis HH Pre-Registration: University of Michigan Consumer Sentiment — Growth-Expectations/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 33 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor and data TYPE for this track — a
survey-based consumer-confidence/growth-expectations leading indicator, distinct from AAII's own investor-
sentiment survey (Hypotheses Z/CC/BB) and from every already-tested hard-data release (CPI — currently
blocked per `reports/FXGOLD_CPI_CALENDAR_EXTENSION_DATA_BLOCKER.md`, NFP, ICSA).

## 1. Candidate and mechanism family

New data source acquired this round: `data/external_macro/fred_umcsent.csv` (University of Michigan: Consumer
Sentiment, FRED series `UMCSENT`, monthly, 1952-present, downloaded via `scripts/download_fred_umcsent.py`, a
public no-API-key FRED CSV endpoint — the same reliable download pattern already used for DGS10/DGS2/DFII10/
VIXCLS/DTWEXBGS/ICSA, in contrast to the currently-blocked BLS-archive-scraping approach used for the CPI
calendar).

**Mechanism**: rising consumer sentiment signals stronger expected US consumption growth and a more resilient
domestic economy, which — via the same discount-rate/Fed-policy channel already established by this track's
own rate-differential family (Hypotheses A, B, CC, W) — implies less urgency for the Fed to cut rates (or more
room to hike/hold), supporting relatively higher US real rates and a stronger dollar. **Predicted sign for
USD/JPY: positive** — rising consumer sentiment correlates with USD/JPY rising (dollar strengthening).

**Named participant**: rate-sensitive global capital repricing US Fed-policy expectations off a monthly
survey-based leading indicator, rather than a hard economic-data release — the same class of flow already
invoked by the rate-differential and NFP/ICSA-adjacent families, now triggered by a forward-looking survey
rather than a backward-looking hard print.

## 2. Construction — frozen

`umcsent_change[m] = UMCSENT[m] − UMCSENT[m−1]` (month-over-month change in the monthly-reported index level,
using FRED's own final observation for each month — by the time month `m+1` begins, month `m`'s own final
reading is already public). Monthly USD/JPY closes resampled from the canonical M1 corpus (`resample(minute,
"MS")`, RESEARCH_RULES.md 0.3, reusing the exact monthly-resample convention already established by Hypothesis Y).
`fwd_ret[m] = ln(close[m+1]) − ln(close[m])` — the return realized during month `m+1`, following month `m`'s
own already-known sentiment change, avoiding any lookahead.

**Statistical tool**: Pearson correlation between `umcsent_change[m]` and `fwd_ret[m]`, matching this track's
own already-established convention for calendar-cadence predictors (Hypotheses Z, EE).

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed positive. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_HH_umcsent_consumer_sentiment"`, phase 5, trial 33 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No claim
that UMCSENT's own monthly-resolution construction (n≈167 dev months, matching Hypothesis Y's own sample size)
is anything but a genuinely new, independent test — no result from any other predictor in this track is
assumed to transfer here (RESEARCH_RULES.md 0.12).
