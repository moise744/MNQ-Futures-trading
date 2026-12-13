# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis JJ Pre-Registration: US Trade Balance — Trade-Flow/Capital-Account Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 36 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor AND mechanism TYPE for this track — a
**trade-flow/capital-account channel**, distinct from every discount-rate/Fed-policy predictor already tested
(DGS10, DGS2, DFII10, ICSA, UMCSENT, RSAFS, INDPRO, HOUST, JTSQUR). Explicitly named alongside CPI as one of
Kathy Lien's own core "heat map" calendar-watch inputs (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`,
§2o — a session dominated by "PMIs" and trade-adjacent data commentary). **Tested on EUR/USD first**, continuing
this session's own established practice given USD/JPY's now-critical budget scarcity (2 of 40 remaining,
reserved for very-high-confidence candidates only).

## 1. Candidate and mechanism family — a genuinely different channel from this track's own discount-rate family

New data source acquired this round: `data/external_macro/fred_bopgstb.csv` (US International Trade in Goods
and Services, Balance, FRED series `BOPGSTB`, monthly, history from 1992-01 to present, downloaded via
`scripts/download_fred_bopgstb.py`, the same reliable single-request public FRED CSV endpoint already used
throughout this track).

**Mechanism, stated honestly with its own classic theoretical ambiguity, per the same disclosure standard
already applied to this track's own contested calendar/seasonality candidates**: the classic textbook view
holds that a widening trade deficit (more negative BOPGSTB) is currency-bearish — a larger deficit requires
more domestic-currency selling to purchase imports, and a persistently wide deficit can signal a
competitiveness or terms-of-trade problem. **This textbook view is genuinely contested in the international-
finance literature** (the "twin deficits"/Feldstein-Horioka tradition): a widening deficit can equally reflect
*strong* domestic demand pulling in imports, financed by capital inflows attracted to a *strong*, not weak,
currency and economy — the empirical sign of the trade-balance/currency relationship is famously unstable
across periods and specifications in the academic literature. This hypothesis tests the classic textbook
direction directly, disclosing this ambiguity in advance rather than picking a convenient story after seeing
a result (RESEARCH_RULES.md 0.7). **Predicted sign for EUR/USD (USD-per-EUR quoting convention): positive** — an
improving/narrowing US trade balance (BOPGSTB rising, i.e., less negative) implies dollar strength, so EUR/USD
falls; conversely a narrowing balance's own predictor value (a positive month-over-month change) should
correlate with a *negative* forward EUR/USD return — **restated precisely: predictor rising (balance
improving) → EUR/USD forward return predicted to be negative → correlation predicted negative.**

**Named participant**: FX-market participants and capital allocators repricing relative external-balance
sustainability and financing-flow requirements off a monthly hard trade-flow release — a genuinely different
class of flow from the discount-rate/Fed-policy-expectations repricing already invoked by every predictor in
this track's own rate/labor/sentiment/manufacturing/housing family.

## 2. Construction — frozen

BOPGSTB is a level series in millions of dollars with no simple secular percentage trend suitable for log-
growth treatment (it can cross zero and swing in sign over history, though not within this track's own
2008-2024 window) — the predictor is the **month-over-month level change**, the same normalization already
used for the JTSQUR quits-rate predictor (Hypothesis HH) for the identical reason (a level/flow series rather
than a strictly-positive growth series): `trade_chg[m] = BOPGSTB[m] − BOPGSTB[m−1]`. Monthly EUR/USD closes
resampled from the canonical M1 corpus (`resample(minute, "MS")`, the exact monthly-resample convention
already established by Hypotheses Y/HH/II/KK/FF/HH). `fwd_ret[m] = ln(close[m+1]) − ln(close[m])` — the return
realized during month `m+1`, following month `m`'s own already-known trade-balance figure (BEA releases this
data with a roughly 5–6 week lag, comparable to or longer than every other calendar-cadence predictor already
handled by this track — using month `m`'s value to predict month `m+1`'s return remains conservative and
lookahead-free under this reporting lag), avoiding lookahead.

**Statistical tool**: Pearson correlation between `trade_chg[m]` and `fwd_ret[m]`, matching this track's own
already-established convention for calendar-cadence predictors.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31 (BOPGSTB is available for this entire window, well past its
1992-01 inception). Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01 to present, reserved,
untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed **negative** (per the sign restatement above:
predictor rising, i.e., the balance improving, predicts a negative forward return). Gate 2 (validation block):
identical construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_JJ_trade_balance"`, phase 5, trial 36 of the declared 40. Whether to replicate on
GBP/USD (6 of 40 remaining) will be decided after this result. USD/JPY's own critical scarcity (2 remaining)
means a USD/JPY replication will only be pursued if this result is genuinely compelling.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from any other predictor in this track is assumed to transfer here (RESEARCH_RULES.md 0.12) — a genuinely new,
independent test, and the theoretical sign itself is explicitly disclosed as contested in advance, not
resolved by fiat.
