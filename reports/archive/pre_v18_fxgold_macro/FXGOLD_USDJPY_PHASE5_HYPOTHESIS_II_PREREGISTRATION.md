# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis II Pre-Registration: Retail Sales Growth — Consumer-Spending/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 34 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor and data TYPE for this track — a hard,
backward-looking consumer-spending data release, distinct from UMCSENT's own forward-looking survey (Hypothesis
HH) and from ICSA's own labor-market print (Hypothesis EE). Retail sales is explicitly named alongside jobs,
inflation, consumer confidence, PMIs, and housing as one of Kathy Lien's own core weekly fundamental "heat map"
inputs (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`, §2/§4).

## 1. Candidate and mechanism family

New data source acquired this round: `data/external_macro/fred_rsafs.csv` (Advance Retail Sales: Retail Trade
and Food Services, FRED series `RSAFS`, monthly, 1992-present, downloaded via `scripts/download_fred_rsafs.py`,
the same reliable public FRED CSV endpoint already used for UMCSENT/DGS10/DGS2/DFII10/VIXCLS/DTWEXBGS/ICSA).

**Mechanism**: unchanged discount-rate/Fed-policy channel already established by this track's own rate-
differential, ICSA, and UMCSENT families — stronger-than-trend retail sales growth signals robust US consumer
spending and a resilient domestic economy, implying less urgency for the Fed to cut rates (or more room to
hike/hold), supporting relatively higher US real rates and a stronger dollar. **Predicted sign for USD/JPY:
positive** — accelerating retail sales growth correlates with USD/JPY rising (dollar strengthening).

**Named participant**: rate-sensitive global capital repricing US Fed-policy expectations off a monthly hard
consumer-spending data release — the same class of flow already invoked by every predictor in this track's own
discount-rate-channel family, now triggered by a backward-looking hard print rather than a forward-looking
survey (UMCSENT) or a labor-market release (ICSA/NFP).

## 2. Construction — frozen

Retail sales carries a strong secular nominal trend (growth + inflation), so the predictor is the
**month-over-month log growth rate**, not the raw level change (which would be dominated by trend, not
surprise) — the same normalization already used for DTWEXBGS's own momentum construction (Hypotheses FF/BB/CC):
`rsafs_growth[m] = ln(RSAFS[m]) − ln(RSAFS[m−1])`. Monthly USD/JPY closes resampled from the canonical M1
corpus (`resample(minute, "MS")`, reusing the exact monthly-resample convention already established by
Hypotheses Y and HH). `fwd_ret[m] = ln(close[m+1]) − ln(close[m])` — the return realized during month `m+1`,
following month `m`'s own already-known retail-sales growth figure, avoiding lookahead.

**Statistical tool**: Pearson correlation between `rsafs_growth[m]` and `fwd_ret[m]`, matching this track's own
already-established convention for calendar-cadence predictors (Hypotheses Z, EE, HH).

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

`hypothesis_id="FXGOLD_USDJPY_II_retail_sales_growth"`, phase 5, trial 34 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from any other predictor in this track (including UMCSENT or ICSA) is assumed to transfer here (RESEARCH_RULES.md
0.12) — a genuinely new, independent test.
