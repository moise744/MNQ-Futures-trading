# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis FF Pre-Registration: Housing Starts — Housing-Sector-Activity/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 32 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor and data TYPE for this track — a hard,
forward-looking measure of US housing-sector activity, explicitly named alongside jobs/inflation/retail-sales/
consumer-confidence/PMIs as one of Kathy Lien's own core "heat map" inputs
(`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`, §2/§4), genuinely distinct from every economic-data
predictor already tested on this track (consumer spending/RSAFS, labor/ICSA, sentiment/UMCSENT,
manufacturing/INDPRO). **Tested on EUR/USD first this round, a deliberate departure from this session's own
usual USD/JPY-first sequencing**, explicitly because USD/JPY's own variant budget is now critically scarce (4
of 40 remaining) — disclosed here rather than silently defaulted into; the underlying mechanism, construction,
and decision rule are otherwise unaffected by which pair goes first.

## 1. Candidate and mechanism family

New data source acquired this round: `data/external_macro/fred_houst.csv` (Housing Starts: Total New Privately
Owned, FRED series `HOUST`, monthly, long public history back to 1959, downloaded via
`scripts/download_fred_houst.py`, the same reliable single-request public FRED CSV endpoint already used for
UMCSENT/RSAFS/INDPRO/DGS10/DGS2/DFII10/VIXCLS/DTWEXBGS/ICSA).

**Mechanism**: unchanged discount-rate/Fed-policy channel already established by this track's own consumer-
spending, labor-market, sentiment, and manufacturing families — stronger-than-trend housing starts signal a
resilient housing sector (itself a classic leading indicator of broader economic activity, historically
included in composite leading-indicator indices), implying less urgency for the Fed to cut rates, supporting
relatively higher US real rates and a stronger dollar. **Predicted sign for EUR/USD (USD-per-EUR convention):
negative** — accelerating US housing-starts growth (dollar strengthening) correlates with EUR/USD *falling*.

**Named participant**: rate-sensitive global capital repricing US Fed-policy expectations off a monthly hard
housing-sector release — the same class of flow already invoked by every predictor in this track's own
discount-rate-channel family, now triggered by a housing-sector measure rather than consumption, labor,
sentiment, or manufacturing data.

## 2. Construction — frozen

Housing starts is a volatile, seasonally-adjusted series with no strong secular nominal trend the way retail
sales or industrial production has, but the predictor is still the **month-over-month log growth rate**, for
consistency with this track's own already-established normalization convention (RSAFS, INDPRO, DTWEXBGS
momentum) and to handle the series' own scale cleanly: `houst_growth[m] = ln(HOUST[m]) − ln(HOUST[m−1])`.
Monthly EUR/USD closes resampled from the canonical M1 corpus (`resample(minute, "MS")`, reusing the exact
monthly-resample convention already established by Hypotheses Y/HH/II/KK). `fwd_ret[m] = ln(close[m+1]) −
ln(close[m])` — the return realized during month `m+1`, following month `m`'s own already-known housing-starts
figure, avoiding lookahead.

**Statistical tool**: Pearson correlation between `houst_growth[m]` and `fwd_ret[m]`, matching this track's own
already-established convention for calendar-cadence predictors (Hypotheses Z, EE, HH, II, KK).

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed negative. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_FF_housing_starts_growth"`, phase 5, trial 32 of the declared 40. Whether to
replicate on USD/JPY and/or GBP/USD will be decided after this result, weighing its own strength against each
pair's remaining budget — USD/JPY's own critical scarcity (4 remaining) means a USD/JPY replication will only
be pursued if this result is genuinely compelling.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from any other predictor in this track (RSAFS, ICSA, UMCSENT, INDPRO) is assumed to transfer here (RESEARCH_RULES.md
0.12) — a genuinely new, independent test.
