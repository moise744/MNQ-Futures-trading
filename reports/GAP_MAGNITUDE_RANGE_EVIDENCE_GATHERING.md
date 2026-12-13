# Evidence-Gathering: Overnight Gap Magnitude Predicts Same-Day Range — Real, Robust, Stable (But Not a Directional Edge)

**Not a pre-registered hypothesis test.** Genuinely new to this project (confirmed via grep) — distinct from
every already-tested gap-*direction* candidate (overnight reversal, weekend gap), this tests gap *magnitude*
predicting range, a volatility-regime claim, not a directional one. Own-data-only.

## 1. The claim

Mechanism (0.6): volatility clustering (GARCH-family, one of the most robust stylized facts in finance) — a
large overnight gap reflects significant new information that needs digesting through active trading, which
should widen the day's realized range beyond typical. MNQ 1-minute OHLCV, 2020-2023, cash session, 1031 days.

## 2. Results — the strongest, most stable result of this entire session outside H_S

**Check 1 (gap magnitude vs. same-day range)**: **r=+0.3645, p=0.0000**, CI=[+0.274, +0.451] — comfortably
excludes zero.

**Check 2 (extreme-gap subset, top decile)**: range=318.21pt vs. baseline 225.08pt, **p=0.0000**.

**Check 3 (does it generalize to the NEXT day too)**: r=+0.2888, p=0.0000 — genuine volatility persistence,
not a same-day mechanical artifact.

**Check 4 (year breakdown)** — **all four years individually significant, same sign, no exceptions**: 2020
r=+0.490 (p<0.0001), 2021 r=+0.298 (p<0.0001), 2022 r=+0.275 (p<0.0001), 2023 r=+0.131 (p=0.036). This is
the first candidate all session to show this level of year-to-year stability — every other "hit" this
session eventually showed sign flips, single-year domination, or non-monotonic gradients under scrutiny; this
one doesn't.

## 3. Why this is not reported as a trading edge, despite being the session's strongest result

**This is genuine, robust confirmation of well-documented volatility clustering — but it is a magnitude/range
claim, not a directional one.** Gap size predicts how *much* the day is likely to move, not which *way*. It
cannot by itself generate a long/short P&L rule the way H_S or any directional candidate can. Per RESEARCH_RULES.md
§0.17's edge classification, this clears Category A→B easily on statistical grounds, but there is no
Category C/D question to ask (economically tradable / scalable) because there is no directional bet to cost-
test in the first place. It is also, honestly, the least *novel* finding of the session — GARCH-style
volatility clustering is about as well-established a fact as exists in quantitative finance, so its strength
here is expected, not surprising (per 0.7's staleness gate, applied here to a descriptive fact rather than a
tradeable pattern).

**What this IS useful for**: a genuinely promising **regime/context signal**, distinct from and more stable
than the ADX and VIX regime signals already tested as gates for the ORB and momentum mechanisms this session
(both of which failed to rescue either mechanism). See the companion follow-up,
`GAP_MAGNITUDE_REGIME_CONDITIONED_ORB_EVIDENCE_GATHERING.md`, which tests whether this specific, much more
robust regime signal succeeds where ADX/VIX did not.

## 4. Disposition

**Closed as a descriptive fact, not elevated to a trading edge — but flagged and immediately reused as a
regime-conditioning input**, consistent with this session's multi-timeframe research direction. No
variant-budget cost.
