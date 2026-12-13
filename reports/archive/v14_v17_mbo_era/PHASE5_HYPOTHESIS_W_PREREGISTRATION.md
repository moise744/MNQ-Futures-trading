# Phase 5 — Hypothesis W: Mechanism Development + Pre-Registration
## Pre/Post-NFP Volatility Regime on MNQ

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Second
new MNQ Phase 5 hypothesis under the v17.3-raised 55-trial budget. A generalization check on Hypothesis V
(pre/post-FOMC volatility regime, SUPPORTED decisively): does the same scheduled-information-arrival
compression-then-expansion mechanism generalize from a central-bank policy decision (FOMC) to a routine
monthly macro-data release (NFP) on MNQ — mirroring exactly how XAU/USD's own H12 (FOMC) generalized cleanly
to H30 (NFP). Reuses already-built infrastructure on both sides: MNQ's own newly-proven vol-regime construction
(Hypothesis V) and the NFP release-date calendar already built for XAU/USD Hypothesis H30
(`data/external_macro/nfp_release_dates.csv`, 180 months 2004–2018, ground-truth BLS archive dates including
the correctly-identified 2013 government-shutdown delay) — no new data acquisition.

## 0. Why this candidate, honestly

Hypothesis V just found MNQ's own FOMC volatility-regime effect decisively (p=0.0000). The natural, disciplined
next question — exactly analogous to how the XAU/USD track handled the same situation (H12 → H30) — is whether
this is a general scheduled-information-arrival phenomenon on MNQ or specific to central-bank policy decisions.
This is not manufactured trial-padding: it is the same, already-validated generalization-check pattern this
project has used before, applied to a newly-discovered MNQ result using data and constructions already fully
built and proven, at essentially zero marginal research-design risk.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Identical in kind to Hypothesis V's own mechanism: participants withdraw from active price discovery ahead of
a known, scheduled information event, compressing realized volatility, then rapidly incorporate the new
information once it resolves, expanding volatility. For NFP specifically (released at a fixed 8:30 ET time on
a scheduled date), a routine but closely-watched macro-data release — for equity index futures, employment
data feeds directly into Fed policy-path expectations and growth expectations, an even more direct channel for
a growth-sensitive index like the Nasdaq-100 than for gold.

**Named loser**: identical to Hypothesis V — participants who maintain active positions through a known,
scheduled information-arrival window at ordinary size, rather than reducing exposure beforehand.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Identical to Hypothesis V — hour-scale scheduled-event mechanism. Data: already-owned MNQ 1-minute continuous
front-month OHLCV + the already-built, already-verified NFP release-date calendar (`data/external_macro/
nfp_release_dates.csv`). No new data required.

## 3. Signal definition — fixed before any result is computed, identical machinery to Hypothesis V with shifted windows

**Data**: `engine.corpus.load_continuous_front_month`, 2020-01-01 to 2023-12-31 (standard MNQ development
block — the NFP calendar's own 2004–2018 coverage extends well past this, so every NFP date in the MNQ sample
window is available). `America/New_York` timestamps.

`pre_vol[day]` = std of 1-minute log returns within **07:30–08:30 ET** (the hour immediately before the 8:30
ET NFP release).
`post_vol[day]` = std of 1-minute log returns within **08:30–09:30 ET** (the hour immediately after).
`diff[day] = post_vol[day] - pre_vol[day]`, computed for every weekday in the sample.
`is_nfp[day]` = whether `day` is in the NFP release calendar, restricted to dates within the 2020–2023 sample.

## 4. Statistical test and decision rule — identical to Hypothesis V

**Gate 1**: difference-in-differences — `block_bootstrap_difference(diff on NFP days, diff on non-NFP
weekdays, block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0)`. Requires **both** p<0.05 **and** a
positive point estimate.

**No Category B/C classification is possible for this hypothesis** — identical reasoning to Hypothesis V and
XAU/USD H12/H30: a volatility-regime fact is not a directional trading edge without options data this project
does not own for MNQ. If Gate 1 passes, disposition is **"supported, descriptive only"** (RESEARCH_RULES.md 0.17).

**DSR note**: identical caveat to Hypothesis V — the logged series is a volatility-difference statistic, not a
return series; any resulting Sharpe/DSR from a future MNQ aggregate batch analysis should be read with that
caveat, not as evidence toward or against a tradeable edge.

## 5. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_W_nfp_vol_regime`. Second trial under the raised
55-trial ceiling — genuine count 47/55 once logged, 8 remaining.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different pre/post window length, testing CPI or another scheduled release instead of NFP, or extending the
sample period would each be a new, separately-logged variant — not pursued here without a fresh, independent
justification.
