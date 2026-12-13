# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis EE Pre-Registration: Weekly Initial Jobless Claims (ICSA) — "Bad News Is Good News" Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 31 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new predictor for this track, reused data source only, never a result-transfer

The MNQ track's own Hypothesis PPP tested weekly initial jobless claims (FRED ICSA) as a "bad news is good
news" discount-rate signal for MNQ (equities), predicting the *less obvious* of two directions: **rising**
claims (a weakening labor market) → a **positive** equity return, via looser expected Fed policy. That
hypothesis was a genuine near-miss on MNQ (correctly signed, Gate 1 r=+0.1553 p=0.0970; Gate 2 mean
correctly-directioned but not independently significant, p=0.1530). **This hypothesis tests the same underlying
data source (ICSA, already owned, `data/external_macro/fred_icsa.csv`, weekly, 1967-present) on USD/JPY for
the first time on this track** — RESEARCH_RULES.md 0.11 data reuse, 0.12 non-transfer: MNQ-PPP's own near-miss result
is not assumed to carry over, this is independent evidence tested fresh.

**Mechanism, translated to the FX/discount-rate channel already established elsewhere in this track (the
rate-differential family, Hypotheses A/B/CC)**: rising initial claims signal labor-market weakness, which is
expected to shift Fed policy expectations toward easier/lower future rates. Lower expected US rates reduce the
US's own relative real-rate advantage, weakening the dollar broadly, including against JPY. **Predicted sign:
negative** — rising ICSA (claims increasing) correlates with a falling USD/JPY (dollar weaker).

**Named participant**: rate-sensitive global capital repricing US Fed-policy expectations off a weekly labor-
market data print — the same class of flow already invoked by this track's own rate-differential family
(Hypotheses A, B, CC), now triggered by a labor-market surprise rather than a yield-level change directly.

## 2. Construction — frozen

`icsa_change[t] = ICSA[t] − ICSA[t-1]` (week-over-week change in the weekly-reported initial-claims level,
reused conceptually from MNQ-PPP but re-derived fresh on this project's own FX corpus — RESEARCH_RULES.md 0.11).
Initial claims are reported Thursdays for the prior week; `PUBLISH_LAG_DAYS = 1` (available same day/next day).
For each ICSA report date `t`: USD/JPY daily close on or immediately before the predictor-available date
(`close_entry`), and the close 5 trading days later (`close_exit`, matching this track's own already-
established 1-week-forward convention for weekly-cadence predictors, e.g. Hypothesis Z's own AAII
construction). `fwd_ret = ln(close_exit) − ln(close_entry)`.

**Statistical tool**: Pearson correlation between `icsa_change[t]` and `fwd_ret[t]`, matching this track's own
already-established convention for weekly-cadence predictors (Hypothesis Z).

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

`hypothesis_id="FXGOLD_USDJPY_EE_icsa_jobless_claims"`, phase 5, trial 31 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. MNQ-PPP's
own near-miss result is not assumed to transfer to USD/JPY or to any FX pair (RESEARCH_RULES.md 0.12) — this is
independent evidence either way, tested fresh on this project's own FX data.
