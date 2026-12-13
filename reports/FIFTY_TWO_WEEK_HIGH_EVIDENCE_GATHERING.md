# Evidence-Gathering: 52-Week-High Proximity Momentum — Striking Result Was Largely a Look-Ahead Artifact

**Not a pre-registered hypothesis test.** Found via a genuine academic literature search this session — George &
Hwang (2004), "The 52-Week High and Momentum Investing," *Journal of Finance* — a top-tier, peer-reviewed
source, materially stronger than most sources checked this session. Confirmed via grep to be completely
untested, and genuinely distinct from every prior momentum candidate (Hypotheses A/E/K/N all used past-return-
based signals; this uses an anchoring-based reference point — nearness to the trailing 52-week high — instead).

## 1. The claim and first-pass result

The source paper's finding: proximity to the 52-week high dominates ordinary past-return momentum in
forecasting power. Tested: does MNQ's own nearness to its trailing 252-day high predict forward returns?

**Pooled correlation (all years combined)**: null at every horizon (5d/20d/60d, all p>0.64).

**Year-by-year breakdown revealed a striking Simpson's-paradox pattern**: every individual year showed a
strong, highly significant *negative* relationship (2020 r=−0.70, 2021 r=−0.41, 2022 r=−0.49, 2023 r=−0.29,
all p<0.0001) — the opposite sign from the source paper's claimed mechanism, but remarkably consistent.
Demeaning by calendar year to isolate this within-year relationship gave a striking, clean result: r=−0.398,
p<0.0001, CI=[−0.545, −0.235].

## 2. The catch: calendar-year demeaning is not a real-time-computable signal

Before treating this as a lead, the same discipline applied to every other promising result this session (the
H_R bet-independence check, the CS-spread lookahead check, the OpEx block-bootstrap check) was applied here:
**demeaning by calendar year requires knowing that year's full average — including days that haven't happened
yet.** No real trader could compute "this year's average nearness" mid-year. This is a genuine look-ahead
problem in the verification itself, not a tradeable finding.

## 3. Corrected: causal, trailing-window detrend

Replaced calendar-year demeaning with a fully causal alternative — today's nearness relative to its own
trailing 120-day rolling average (entirely computable from past data only). Result:

- **Pooled correlation**: null again, r=+0.050, p=0.653 — the striking calendar-year-demeaned result does not
  survive a causal construction.
- **Year breakdown (causal version)**: mixed, not clean — 2021 (r=−0.369, p<0.0001) and 2022 (r=−0.362,
  p<0.0001) still negative and significant, but 2023 shows nothing (r=−0.005, p=0.937); 2020 unavailable (the
  120-day trailing window plus 252-day lookback pushes past 2020's own data).
- **Extreme subset (top decile, most above trailing average)**: flips to significantly *positive* — mean
  +283.11 vs. baseline +63.44, p=0.018 — the **opposite sign** from what the year-breakdown suggests, and
  inconsistent with the pooled null.

**These three results (pooled null, year-breakdown negative in 2 of 3 years, extreme-subset significantly
positive) do not tell a coherent story.** This is not a clean disconfirmation and not a clean confirmation —
it is genuinely inconsistent, the signature this project treats as untrustworthy regardless of any individual
check's own p-value.

## 4. Disposition

**Closed at the Discovery stage.** The calendar-year-demeaned result was the most striking-looking finding of
this research pass, and it substantially did not survive being made causally valid — the fifth time this
session a promising result was caught and corrected before being reported as real (after H_R, CS-spread,
VIX9D-slope, and the OpEx directional check). No variant-budget cost.
