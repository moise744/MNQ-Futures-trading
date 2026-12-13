# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis E Pre-Registration: FOMC Meeting-Tier Volatility Impact (SEP vs. Intermeeting Decisions)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 5 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to USD/JPY Hypothesis I — a genuine cross-pair replication

**A direct cross-pair replication of USD/JPY Hypothesis I** (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_I_
RESULTS.md`, **SUPPORTED** — the track's first supported hypothesis: SEP quarterly FOMC meetings produce
significantly larger 2-day price reactions than intermeeting decisions, dev p=0.0276, validation p=0.0448),
applied fresh to EUR/USD. **No new data pipeline needed**: FOMC meeting dates are a single, US-market-wide
calendar event — the same `data/external_macro/fomc_meeting_dates.csv` (now extended to 2008-2020, this
session) applies identically to every pair in this track, unlike the CFTC positioning data which required a
separate download per currency's own futures contract.

**Explicitly pre-registered before seeing this pair's own result, per RESEARCH_RULES.md 0.12's non-transfer
principle**: USD/JPY-I's own SUPPORTED result is not assumed to predict EUR/USD's own result. A plausible
reason this mechanism *might* generalize: FOMC decisions are a genuinely US-market-wide informational event
(new Fed information affects dollar valuation broadly, not just one bilateral pair), unlike several of this
track's own already-tested predictors whose effects turned out to be pair-specific (e.g. the COT-positioning
three-pair replication, `reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_D_RESULTS.md`, found no two pairs behaving
alike). This is stated as a reasonable prior for *why this specific mechanism might replicate more readily
than others*, not a claim — tested fresh regardless.

## 2. Mechanism, named participant, and sign — identical to USD/JPY-I, magnitude-only (no direction, no quoting-convention sign flip needed)

Mechanism and named participant are identical to USD/JPY-I's own §2 (SEP meetings carry updated economic
projections and a press conference, providing more new information than an intermeeting decision, predicting a
larger aggregate absolute repricing) — not restated in full, cross-referenced instead. **Because this is a
magnitude comparison (mean |reaction| for SEP vs. intermeeting), not a directional correlation, there is no
quoting-convention sign flip to work through here** — unlike every directional hypothesis in this track (where
EUR/USD and USD/JPY require opposite predicted signs), an absolute-value magnitude claim is identical in form
regardless of which currency is being measured.

**Sign, stated in advance**: this hypothesis predicts a magnitude comparison, not a direction: mean
|EUR/USD reaction| around SEP meetings > mean |EUR/USD reaction| around intermeeting decisions.

## 3. Construction — frozen, identical template to USD/JPY-I except the pair

Identical to USD/JPY-I's own §3: SEP months = {3,6,9,12} (same disclosed proxy); `reaction_ret =
ln(EURUSD_close[meeting_date+1]) − ln(EURUSD_close[meeting_date−1])`; `|reaction_ret|` compared via
`block_bootstrap_difference(SEP_reactions, intermeeting_reactions, block_size_a=1, block_size_b=1)` (each
meeting an independent block, matching USD/JPY-I's own construction).

## 4. Sample period and split — identical to USD/JPY-I's own data-availability-driven boundary (RESEARCH_RULES.md 0.19 consistency)

Development: 2008-01-01 → 2016-12-31 (72 meetings, same set of dates as USD/JPY-I, applied to EUR/USD's own
price series). Validation: 2017-01-01 → 2020-12-31 (31 meetings). **No holdout available**, identical disclosed
limitation to USD/JPY-I (§4 of that pre-registration) — the FOMC-date source used does not currently extend
past 2020.

## 5. Statistical test and decision rule — identical structure to USD/JPY-I

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (SEP mean > intermeeting mean).
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — a volatility/impact-magnitude finding, not a directional
  trading signal, identical scope limitation to USD/JPY-I).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_E_fomc_meeting_tier_impact"`, phase 5, trial 5 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, no
directional prediction. The month-based SEP proxy is disclosed as an approximation, not the Fed's own official
designation (identical caveat to USD/JPY-I).
