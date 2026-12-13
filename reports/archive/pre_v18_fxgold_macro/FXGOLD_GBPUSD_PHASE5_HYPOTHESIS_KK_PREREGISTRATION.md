# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis KK Pre-Registration: Weekly Own-Return Time-Series Momentum

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 37 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new MECHANISM TYPE for this track — **the pair's own
prior-week return predicting its own next-week return** (time-series momentum/trend continuation), distinct in
kind from every predictor already tested this track, all of which have been either macro-economic releases
(rates, activity indices, labor data), cross-asset signals (VIX, gold, oil, the dollar index), or positioning
data (CFTC) — none has tested the instrument's own raw price history as a predictor of its own forward return
at this horizon. **Tested on GBP/USD first**, continuing this session's own established practice of weighting
new work toward the least-depleted pair given USD/JPY's fully exhausted budget and EUR/USD's own tighter
remaining budget (3 of 40).

## 1. Candidate and mechanism family — a classic, well-documented academic anomaly, no new data needed

**Mechanism**: time-series momentum — a genuinely persistent, extensively documented empirical finding across
asset classes including currencies (Moskowitz, Ooi & Pedersen, "Time Series Momentum," *Journal of Financial
Economics*, 2012, and a large subsequent literature) — an asset's own recent return tends to predict the
continuation of that return's own direction over a subsequent horizon, plausibly reflecting gradual information
diffusion, herding/trend-following flows (a mechanism directly consistent with this track's own Kathy Lien
seed corpus, which repeatedly documents practitioner trend-following systems — BFF, "Breakout Bandit,"
"rocket"/"dumpster fire," and similar — built on exactly this premise, though none of those constructions have
themselves been formally tested on this track). **No new data acquisition needed** — this predictor is
constructed entirely from the pair's own already-owned Dukascopy M1 corpus, resampled to weekly bars.

**Predicted sign: positive, and — unlike every macro-predictor tested on this track — the SAME sign for all
three pairs**, since this is a within-instrument momentum effect using the pair's own return series directly,
not a US-centric macro series whose sign must be flipped for pairs with an opposite quoting convention. A
prior week's positive return is predicted to be followed by a next week's positive return, and vice versa.

**Named participant**: momentum-driven and trend-following capital (systematic CTAs, trend-following
discretionary traders, and slower-reacting participants gradually incorporating information already reflected
in the prior week's price action) — a structurally different class of flow from every macro-repricing or
positioning-based mechanism already tested this track.

## 2. Construction — frozen

Weekly bars resampled from the canonical M1 corpus using pandas' own `"W-FRI"` rule (weeks ending Friday,
matching FX markets' own weekend closure — Friday close to Friday close). `week_ret[t] = ln(close[t]) −
ln(close[t−1])` — the already-realized return of week `t` (fully known by the end of week `t`, no lookahead).
`fwd_ret[t] = ln(close[t+1]) − ln(close[t])` — the return realized during week `t+1`, the week immediately
following. Pearson correlation between `week_ret[t]` and `fwd_ret[t]`.

**Statistical tool**: Pearson correlation, matching this track's own already-established convention for
calendar-cadence predictors, adapted to weekly rather than monthly resolution.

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

`hypothesis_id="FXGOLD_GBPUSD_KK_weekly_momentum"`, phase 5, trial 37 of the declared 40. Whether to replicate
on EUR/USD (3 of 40 remaining) will be decided after this result. USD/JPY's own fully exhausted budget means
no further USD/JPY-specific trial is possible without the owner's own explicit authorization to raise the
ceiling.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. This
predictor's own academic precedent (time-series momentum has been documented in currency markets specifically,
not only equities/commodities) is disclosed as motivation only, not treated as evidence this specific pair,
horizon, and sample period will replicate it (RESEARCH_RULES.md 0.12) — a genuinely fresh, independent test.
