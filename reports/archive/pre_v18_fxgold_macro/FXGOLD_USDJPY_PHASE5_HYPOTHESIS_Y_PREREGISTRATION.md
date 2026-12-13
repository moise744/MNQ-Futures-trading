# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis Y Pre-Registration: Monthly Pivot "Magnet" Effect

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 25 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new class: a calendar-anchored, PRICE-LEVEL "magnet" effect, not a macro-predictor correlation or a calendar-classification difference-of-means

Every mechanism family tested on this track so far has been either a macro predictor (yield differentials,
VIX, oil, DTWEXBGS, COT positioning) correlated against forward returns, or a calendar-classification
difference-of-means test (day-of-week, month-identity, day-of-month-position, year-identity). This hypothesis
tests a structurally distinct claim: that a specific, calendar-anchored **price level** — the classical monthly
floor-trader pivot point — exerts a "magnetic" pull on subsequent price action, distinct from any macro
predictor or pure calendar classification.

Sourced from Kathy Lien Research Foundation seed #158 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` §2ab,
Rob Booker, a named, independently-identifiable practitioner — the "Monthly Pivot Point" system): monthly
pivot = (prior month's high + low + close) / 3; a claimed ~85% same-month touch rate; and, most relevant to
this test, that "missed pivots act as magnetic future price targets" — i.e., price is drawn toward the pivot
level over the following month. Per RESEARCH_RULES.md 0.12/0.15, rank-6 only (though Rob Booker, like Linda Raschke and
Ashraf Laidi elsewhere in this corpus, carries somewhat better independent provenance than an unnamed source),
tested fresh on this project's own independently-verified data.

## 2. Mechanism, named participant, and sign

**Mechanism**: the classical floor-trader-pivot literature offers a plausible, if informal, story — the
monthly pivot is a widely-known, easily-computed reference level (average of the prior month's high, low, and
close) that many discretionary and mechanical traders alike place limit orders and stop-losses around, creating
a self-reinforcing tendency for price to gravitate toward it over the following month purely from the resulting
order-flow concentration — a "named loser" candidate exists in principle (traders who initially push price away
from the pivot before it is later reclaimed), though this project has no order-flow data to verify the
mechanism directly (RESEARCH_RULES.md 0.6's full standard is not met, disclosed explicitly, matching this track's own
established practice for technical/practitioner-sourced levels).

**Named participant**: not directly verifiable with this project's own data (no consolidated order book exists
for this OTC instrument) — an explicit, disclosed departure from RESEARCH_RULES.md 0.6's full standard, consistent with
how this track has already handled every other technical-level candidate.

**Sign, stated in advance**: **positive** — the signed distance from the prior month's close to the newly
computed monthly pivot (`pivot − prior_month_close`) is predicted to correlate positively with that month's own
subsequent return (`month_close − prior_month_close`, scaled). In plain terms: when the pivot sits above the
current price, price is pulled up toward it over the month; when the pivot sits below, price is pulled down.

## 3. Construction — frozen

For calendar month `m`, using the resampled monthly OHLC series (`engine/fx_corpus.py`'s own `resample(df,
"MS")`, applied to the canonical M1 corpus, per RESEARCH_RULES.md 0.3 — never a separately-fetched vendor series):

- **Monthly pivot**: `pivot[m] = (high[m-1] + low[m-1] + close[m-1]) / 3` — computed entirely from month `m-1`'s
  own OHLC, fully known and available before month `m` begins (no lookahead).
- **Predictor (signed distance to pivot, as of the start of month `m`)**: `distance[m] = pivot[m] − close[m-1]`
  (a purely deterministic function of month `m-1`'s own high/low/close, since `pivot[m]` is itself built from
  `close[m-1]`, algebraically `distance[m] = (high[m-1] + low[m-1] − 2·close[m-1]) / 3`).
- **Target (forward monthly return)**: `fwd_ret[m] = ln(close[m]) − ln(close[m-1])` — the standard log return
  over calendar month `m` itself, the same convention already used throughout this track's own daily-return
  tests, applied here at monthly resolution.

**Statistical tool**: Pearson correlation between `distance[m]` and `fwd_ret[m]` across all qualifying months,
identical statistical-test shape to this track's own already-established macro-predictor-vs-forward-return
family (Hypotheses A, B, C, D, F, K, N, U, etc.) — reused deliberately (RESEARCH_RULES.md 0.11), not a new tool.

## 4. Sample period and split — the track's own standard three-way split, at MONTHLY resolution (a genuinely
smaller sample than every daily-resolution hypothesis tested so far, disclosed explicitly in advance)

Development block: 2008-01 to 2021-12 (168 calendar months). Validation block: 2022-01 to 2024-12 (36 calendar
months). Holdout: 2025-01 to present, reserved, untouched. **Disclosed in advance**: this is a genuinely small
sample relative to every daily-resolution hypothesis already tested on this track (168 dev-block observations
vs. thousands for a daily test) — an inherent property of testing a monthly-anchored construction, not a
choice made to inflate significance. Any result here should be read with this sample-size context in mind.

## 5. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation (`distance[m]`, `fwd_ret[m]`), α=0.05, one-tailed positive. Gate 2
(validation block): identical construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2) — the disclosed small-sample caveat (§4) applies to
  any SUPPORTED disposition here, read as weaker evidence than a comparable daily-resolution result.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_Y_monthly_pivot_magnet"`, phase 5, trial 25 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing (the classical pivot system's own trading rules — buy/sell zones,
support/resistance sub-levels — are entirely out of scope here), no execution modeling, no cost analysis, no
position sizing, and no claim about the seed's own separately-stated "~85% same-month touch rate" (a different,
untested claim about touch frequency, not the magnet/directional-pull claim tested here). RESEARCH_RULES.md 0.7's
staleness gate applies with particular force to any widely-known, easily-computed technical level.
