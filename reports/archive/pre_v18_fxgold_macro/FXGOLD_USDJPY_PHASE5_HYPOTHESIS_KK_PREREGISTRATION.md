# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis KK Pre-Registration: Industrial Production — Manufacturing-Activity/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 36 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor and data TYPE for this track — a hard,
coincident measure of US manufacturing/industrial-sector activity, distinct from consumer retail spending
(Hypothesis II), the labor market (Hypothesis EE/ICSA), and forward-looking consumer sentiment (Hypothesis HH).

## 1. Candidate and mechanism family

New data source acquired this round: `data/external_macro/fred_indpro.csv` (Industrial Production Index, FRED
series `INDPRO`, monthly, long public history back to 1919, downloaded via `scripts/download_fred_indpro.py`,
the same reliable single-request public FRED CSV endpoint already used for UMCSENT/RSAFS/DGS10/DGS2/DFII10/
VIXCLS/DTWEXBGS/ICSA).

**Mechanism**: unchanged discount-rate/Fed-policy channel already established by this track's own consumer-
spending, labor-market, and sentiment families — stronger-than-trend industrial production growth signals a
resilient, expanding US manufacturing sector, implying less urgency for the Fed to cut rates (or more room to
hike/hold), supporting relatively higher US real rates and a stronger dollar. **Predicted sign for USD/JPY:
positive** — accelerating industrial production growth correlates with USD/JPY rising (dollar strengthening).

**Named participant**: rate-sensitive global capital repricing US Fed-policy expectations off a monthly hard
industrial-activity release — the same class of flow already invoked by every predictor in this track's own
discount-rate-channel family, now triggered by a manufacturing/production measure rather than consumption,
labor, or sentiment data.

## 2. Construction — frozen

Industrial production carries a real secular trend, so the predictor is the **month-over-month log growth
rate**, matching the already-established normalization convention for RSAFS/DTWEXBGS momentum:
`indpro_growth[m] = ln(INDPRO[m]) − ln(INDPRO[m−1])`. Monthly USD/JPY closes resampled from the canonical M1
corpus (`resample(minute, "MS")`, reusing the exact monthly-resample convention already established by
Hypotheses Y/HH/II). `fwd_ret[m] = ln(close[m+1]) − ln(close[m])` — the return realized during month `m+1`,
following month `m`'s own already-known industrial-production figure, avoiding lookahead.

**Statistical tool**: Pearson correlation between `indpro_growth[m]` and `fwd_ret[m]`, matching this track's
own already-established convention for calendar-cadence predictors (Hypotheses Z, EE, HH, II).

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

`hypothesis_id="FXGOLD_USDJPY_KK_industrial_production_growth"`, phase 5, trial 36 of the declared 40. **Given
USD/JPY's own now-scarce remaining budget (5 before this trial, 4 after), a cross-pair replication on EUR/USD
and GBP/USD is not automatically assumed — whether to replicate will be decided after this result, weighing
this result's own strength against remaining budget on all three pairs, consistent with this track's own
standing discipline of not manufacturing trials merely to fill headroom.**

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from any other predictor in this track (RSAFS, ICSA, UMCSENT) is assumed to transfer here (RESEARCH_RULES.md 0.12) —
a genuinely new, independent test.
