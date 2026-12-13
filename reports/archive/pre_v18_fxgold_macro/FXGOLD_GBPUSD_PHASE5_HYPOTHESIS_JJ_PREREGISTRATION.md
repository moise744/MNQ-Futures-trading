# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis JJ Pre-Registration: Chicago Fed National Activity Index (CFNAI) — Broad Composite Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 36 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor and CONSTRUCTION TYPE for this track's
own discount-rate-channel family — a broad **composite/diffusion index** built from 85 individual monthly
indicators spanning production, employment, consumption/housing, and sales/orders/inventories, distinct from
every single-series predictor already tested this track (RSAFS, INDPRO, HOUST, UMCSENT, JTSQUR, ICSA, BOPGSTB
— each a single, narrow economic release). **Tested on GBP/USD first**, continuing this session's own
established practice of weighting new work toward the least-depleted pair (GBP/USD 5 of 40 remaining, vs.
EUR/USD 4 and USD/JPY 2, critical).

## 1. Candidate and mechanism family — a broad composite, not a single narrow release

New data source: `data/external_macro/fred_cfnai.csv` (Chicago Fed National Activity Index, FRED series
`CFNAI`, monthly, history from 1967-03 to present, downloaded via `scripts/download_fred_cfnai.py`, the same
reliable public FRED CSV endpoint pattern used throughout this track). CFNAI is explicitly designed by the
Federal Reserve Bank of Chicago as a broad summary measure of overall US economic activity and inflationary
pressure, standardized so that zero represents trend growth and positive/negative values represent above-/
below-trend growth — genuinely different in kind from a single monthly release like retail sales or housing
starts, since it aggregates signal across many indicators simultaneously, reducing the idiosyncratic noise any
single narrow release carries.

**Mechanism**: the same discount-rate/Fed-policy channel already established by this track's own consumer-
spending, labor, sentiment, manufacturing, and housing families — above-trend broad economic activity (CFNAI
rising or positive) implies less urgency for the Fed to cut rates (and some upside inflation risk), supporting
relatively higher US real rates and a stronger dollar; below-trend activity implies the reverse. **Predicted
sign for GBP/USD (USD-per-GBP quoting convention): negative** — CFNAI rising (dollar strengthening per the
above) correlates with GBP/USD *falling*.

**Named participant**: rate-sensitive global capital repricing US Fed-policy expectations off a broad monthly
composite activity release, the same class of flow already invoked by every predictor in this track's own
discount-rate-channel family, now triggered by a composite/diffusion measure rather than a single narrow
series.

## 2. Construction — frozen

CFNAI is already a standardized, zero-centered index (not a strictly-positive level series), so the predictor
is the **raw month-over-month level itself** (not a growth rate or a differenced change — the index's own
level already encodes above/below-trend growth directly, and differencing a standardized diffusion index would
discard, not clarify, its own intended interpretation): `cfnai_level[m] = CFNAI[m]`. This is a genuinely
different normalization choice from every other predictor in this family (all of which used either log-growth
or level-change) — justified explicitly here because CFNAI's own design (a z-scored composite already
representing deviation from trend) makes the level itself, not its change, the economically meaningful
quantity. Monthly GBP/USD closes resampled from the canonical M1 corpus (`resample(minute, "MS")`, the exact
monthly-resample convention already established by Hypotheses Y/HH/II/KK/FF/HH/JJ). `fwd_ret[m] = ln(close[m+1])
− ln(close[m])` — the return realized during month `m+1`, following month `m`'s own already-known CFNAI figure
(the Chicago Fed releases this with a roughly 3-4 week lag, comparable to or shorter than every other
calendar-cadence predictor already handled by this track — using month `m`'s value to predict month `m+1`'s
return remains conservative and lookahead-free), avoiding lookahead.

**Statistical tool**: Pearson correlation between `cfnai_level[m]` and `fwd_ret[m]`, matching this track's own
already-established convention for calendar-cadence predictors.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31 (CFNAI is available for this entire window, well past its 1967
inception). Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01 to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed negative. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_JJ_cfnai_composite_activity"`, phase 5, trial 36 of the declared 40. Whether to
replicate on EUR/USD (4 of 40 remaining) or USD/JPY (2 of 40 remaining, reserved for very-high-confidence
candidates only) will be decided after this result. Note: "Hypothesis JJ" here is distinct from Cross-Pair
Hypothesis JJ (the RSAFS pooled meta-analysis, logged to USD/JPY's own ledger) and from EUR/USD's own
Hypothesis JJ (the trade balance test) — each pair's own ledger runs an independent letter sequence, per
RESEARCH_RULES.md 0.24 pt.8, and this naming overlap is coincidental, not a collision (the full `hypothesis_id` differs
in every case).

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from any other predictor in this track is assumed to transfer here (RESEARCH_RULES.md 0.12) — a genuinely new,
independent test.
