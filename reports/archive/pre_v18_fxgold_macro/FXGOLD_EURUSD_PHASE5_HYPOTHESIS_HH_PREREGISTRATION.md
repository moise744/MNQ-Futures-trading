# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis HH Pre-Registration: JOLTS Quits Rate — Labor-Market-Confidence/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 34 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor and data TYPE for this track's own
discount-rate-channel family — a *confidence/tightness* labor-market measure, distinct from the headline
unemployment rate, weekly initial jobless claims (ICSA, a layoff-flow measure), and every already-tested
consumer/manufacturing/housing predictor (UMCSENT, RSAFS, INDPRO, HOUST). Sourced from Kathy Lien seed #129
(`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`, §2u): Boris's own stated macro argument that the
quits rate — a proxy for how confident workers feel about their own job security and prospects, since workers
voluntarily leave a job only when they are confident of finding another — sits below its pre-pandemic level
despite a still-benign headline unemployment figure, offered as evidence the labor market is already softening
"beneath the surface" and a reason the Fed may be "behind the curve."

**Tested on EUR/USD first, continuing this session's own deliberate departure from USD/JPY-first sequencing**
(established starting with Hypothesis FF) — USD/JPY's own variant budget remains critically scarce (3 of 40
remaining as of this trial) and is reserved for high-confidence candidates only. The underlying mechanism,
construction, and decision rule are otherwise unaffected by which pair goes first.

## 1. Candidate and mechanism family

New data source acquired this round: `data/external_macro/fred_jtsqur.csv` (JOLTS Quits Rate: Total Nonfarm,
Percent, Seasonally Adjusted, FRED series `JTSQUR`, monthly, history from 2000-12 to present — JOLTS survey
inception — downloaded via `scripts/download_fred_jtsqur.py`, the same reliable single-request public FRED CSV
endpoint already used for UMCSENT/RSAFS/INDPRO/HOUST/ICSA/DGS10/DGS2/DFII10/VIXCLS/DTWEXBGS).

**Mechanism**: this is a variant of the same discount-rate/Fed-policy channel already established by this
track's own consumer-spending, labor-flow, sentiment, manufacturing, and housing families, but operating
through a genuinely distinct *labor-market-confidence* transmission rather than a hard activity or spending
figure: a rising quits rate signals workers confidently leaving jobs for better opportunities — a sign of a
*tight*, wage-pressuring labor market — implying less urgency for the Fed to cut rates (and, at the margin,
some upside inflation risk via wage growth), supporting relatively higher US real rates and a stronger dollar.
Conversely, a falling quits rate signals workers clinging to jobs out of insecurity — the "quiet" softening
Boris's own commentary specifically highlights as running ahead of the headline unemployment rate — implying
more Fed-cut urgency and a weaker dollar. **Predicted sign for EUR/USD (USD-per-EUR quoting convention):
negative** — a rising US quits rate (dollar strengthening, per the above) correlates with EUR/USD *falling*.

**Named participant**: rate-sensitive global capital repricing US Fed-policy expectations off a monthly labor-
market-confidence release, the same class of flow already invoked by every predictor in this track's own
discount-rate-channel family, now triggered by a labor-flow/confidence measure rather than consumption, claims,
sentiment, manufacturing, or housing data. This predictor is explicitly disclosed as a genuinely different
*kind* of labor signal from ICSA (already tested, Hypothesis CC/EE-family precedent) — ICSA measures involuntary
layoffs (a stress/weakness signal), while the quits rate measures voluntary departures (a confidence/tightness
signal) — the two need not, and are not assumed to, carry the same forward-predictive content.

## 2. Construction — frozen

The quits rate is already expressed as a percentage level with a bounded, mean-reverting range (historically
roughly 1.0%–3.0%), unlike RSAFS/INDPRO/HOUST's own strong secular nominal trends — the predictor is the
**month-over-month level change** (not a log-growth ratio, which would be an unusual and less interpretable
transformation for an already-normalized percentage-point series): `quits_chg[m] = JTSQUR[m] − JTSQUR[m−1]`.
Monthly EUR/USD closes resampled from the canonical M1 corpus (`resample(minute, "MS")`, reusing the exact
monthly-resample convention already established by Hypotheses Y/HH/II/KK/FF). `fwd_ret[m] = ln(close[m+1]) −
ln(close[m])` — the return realized during month `m+1`, following month `m`'s own already-known quits-rate
figure (JOLTS data is released with a roughly 5–6 week lag, comparable to or longer than the CPI/PPI lag already
handled by this track's calendar-cadence predictors — using month `m`'s value to predict month `m+1`'s return
is conservative and avoids any lookahead even under this reporting lag), avoiding lookahead.

**Statistical tool**: Pearson correlation between `quits_chg[m]` and `fwd_ret[m]`, matching this track's own
already-established convention for calendar-cadence predictors (Hypotheses Z, EE, HH, II, KK, FF).

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31 (JOLTS data is available for this entire window, well past its
2000-12 inception). Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01 to present, reserved,
untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed negative. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_HH_jolts_quits_rate"`, phase 5, trial 34 of the declared 40. Whether to
replicate on USD/JPY and/or GBP/USD will be decided after this result, weighing its own strength against each
pair's remaining budget — USD/JPY's own critical scarcity (3 remaining) means a USD/JPY replication will only
be pursued if this result is genuinely compelling.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No result
from any other predictor in this track (RSAFS, ICSA, UMCSENT, INDPRO, HOUST) is assumed to transfer here
(RESEARCH_RULES.md 0.12) — a genuinely new, independent test.
