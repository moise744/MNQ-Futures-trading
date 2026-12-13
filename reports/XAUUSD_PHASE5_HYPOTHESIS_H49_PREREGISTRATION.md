# XAU/USD Track — Phase 5 — Hypothesis H49 Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the XAU/USD track's own 50th and final declared trial (49/50 used before this one, per the
disclosed H48 correction — 0 remaining after this trial, regardless of outcome).

---

## 1. Mechanism and motivation

**FOMC decision-day vs. corresponding minutes-release-day price-reaction magnitude.** A genuine policy
decision carries fresh information (the Committee's actual, just-made choice); the minutes release three
weeks later covers the same already-known, already-priced decision, adding only deliberation detail —
predicting a systematically *larger* market reaction on the decision day than on its own minutes day.

**Why this, as the track's own final trial**: this is not a manufactured candidate spent merely to use the
last slot (RESEARCH_RULES.md 0.21) — it is a direct, well-motivated extension of the single most internally
consistent, cross-instrument-replicated finding this whole FX & XAU/USD research effort has produced this
session. On the three FX majors (USD/JPY Hypothesis S, EUR/USD Hypothesis M, GBP/USD Hypothesis M — RESEARCH_RULES.md
v17.186–188), this identical construction was correctly signed on the development block for **all three
pairs**, with a near-miss-or-better result in every case, and a pooled cross-pair Stouffer meta-analysis
(Hypothesis T) independently cleared its own development-block gate at p=0.0108 — the strongest single
mechanism family this project's FX work has found. **It has never been tested on XAU/USD** — this track
already has FOMC-related hypotheses (H11 window drift, H12 pre/post vol regime, H15 initial-reaction
continuation), but none of them test the decision-vs-minutes magnitude *comparison* specifically; this is a
genuinely new construction for this track, reusing already-built, already-verified infrastructure
(`data/external_macro/fomc_meeting_dates.csv`, the Fed's own modern 3-week-fixed minutes-release policy) —
RESEARCH_RULES.md 0.11 reuse, RESEARCH_RULES.md 0.12 non-transfer (an FX-track finding is a hypothesis for gold, never
evidence).

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: participants trading the minutes release as if it carried fresh
decision-grade information (algorithmic headline-scanning flow, retail traders reacting to any FOMC-labeled
release indiscriminately) are the structural source of the smaller, less-informed reaction on minutes days —
the decision day's own reaction reflects the market's first genuine repricing, the minutes day's reflects
comparatively stale deliberation detail.

**Data**: XAU/USD 1-minute Dukascopy corpus, resampled to daily bars, no new data — reuses
`data/external_macro/fomc_meeting_dates.csv` (already built and verified for H11/H12/H15) and the identical
minutes-date-computation convention already used and spot-verified on the FX-majors track (decision date + 21
calendar days, the Fed's own modern fixed-release policy, in effect since 2011).

## 2. Construction, fixed in advance (mirrors the FX-majors Hypothesis S/M/M family exactly, RESEARCH_RULES.md 0.11)

- **Decision dates**: every date in `data/external_macro/fomc_meeting_dates.csv` falling within the sample.
- **Minutes dates**: decision date + 21 calendar days (unchanged from the already-verified FX-majors
  convention, restricted to the 2011-onward era this fixed-schedule policy actually covers — a disclosed
  departure from this track's own usual 2008-2018 development-block start, exactly mirroring the FX-majors
  track's own disclosed 2011-2021 restriction for the identical reason).
- **Predictor/target**: for each qualifying date, the **absolute 2-day log price reaction**
  `|ln(close[t+2]) - ln(open[t])|`, i.e. the log return from that date's own open through two trading days
  later's close (identical construction to the FX-majors family, reused verbatim).
- **Test**: `block_bootstrap_difference` between the decision-day sample and the minutes-day sample
  (block_size=5 for both, matching the FX-majors convention), two-sided.
- **Predicted sign**: **positive** — decision-day reactions average larger than minutes-day reactions.
- **Sample**: **single-gate, development-block-only**, matching every other XAU/USD hypothesis's own
  established testing convention — but restricted to **2011-01-01 to 2018-12-31** specifically (not the
  track's usual full 2008-2018 start), since the 3-week-fixed minutes-release policy this construction relies
  on is not confirmed to hold before 2011 (the identical, already-disclosed restriction the FX-majors track
  applied to this same construction). The validation block (2019-2022) and one-shot holdout (2023-2026)
  remain untouched.

## 3. Decision rule (matching this track's own single-gate convention, e.g. H30, H36)

**PASS requires `p < 0.05` AND correctly signed (positive — decision days react more than minutes days).**
Failure on either count means NOT SUPPORTED (or NOT SUPPORTED, wrong-signed, if significant but the wrong
direction). No Gate 2 cost-net check applies here — this is a magnitude/information-content comparison, not
itself a directional trading rule (identical framing to H11's own decision structure, and to the FX-majors
Hypothesis S/M/M family, all of which were pure statistical/magnitude tests without a Gate-2 cost check).

**Mandatory DSR check**: per this track's own standing requirement, the logged return series (the pooled
decision-day and minutes-day |2-day reaction| values) is deflated-Sharpe-checked against every other trial's
own logged return series before any claim beyond a raw p-value is made.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The minutes-lag convention (21 days), the sample
restriction (2011-2018, for the reason stated), the 2-day reaction window, the test method, the predicted
sign, and the block size are all frozen as of this document. **This is this track's own final trial under the
currently declared 50-trial budget — 0 will remain after this one, regardless of outcome. Any further XAU/USD
hypothesis work beyond this trial requires the owner's own explicit authorization to raise the declared
ceiling**, matching this project's own established precedent for every prior budget increase across both
tracks.
