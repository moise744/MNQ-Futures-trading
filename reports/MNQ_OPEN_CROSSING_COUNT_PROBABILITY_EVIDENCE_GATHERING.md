# MNQ First-Hour Open-Crossing Count — Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.386)
**Track:** Track B, autonomous continuation — **first screen conducted under the owner's own v22.385 refined objective** (measure conditional directional probability, effect size, stability, OOS validation — not a trading strategy; no thresholds/entries/stops/filters engineered).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched. A genuinely NEW base mechanism, not a conditioning of an existing candidate.

## 1. Motivation

A genuinely fresh OHLC-derived condition never tested in this program: the number of times price CROSSES the day's own opening price during the first 60 RTH minutes — a "decisiveness" measure, distinct from every prior first-hour construction (Initial Balance midpoint-side bias, v22.52, NULL; Initial Balance false breakout, v22.222, NULL; opening-bar direction, v22.256, MARGINAL — none count back-and-forth crossings around the open itself).

## 2. Construction

RTH-only, pure OHLC. `crossing_count` = number of sign changes in sign(bar_close − day_open) across the first 60 one-minute bars; `first_hour_bias` = sign of the 60th bar's own close relative to the open; target = sign of the remainder-of-session return (10:30 ET to RTH close). Terciled by crossing count within each block. **Primary output**: P(remainder-of-session direction matches the first-hour bias) — "P(continuation)" — tested against a null of 0.5 via a moving-block bootstrap directly on the binary match indicator. Mean signed return reported alongside as effect-size context, not as the primary test. LOW-crossing (decisive first hour) vs. HIGH-crossing (contested first hour) both tested with equal seriousness, no direction assumed in advance.

## 3. Result

| Block | Tercile | n | P(continuation) | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|---|
| Dev | LOW-crossing | 289 | **0.602** | **0.0013** | +0.000325 | 0.5193 |
| Dev | HIGH-crossing | 234 | 0.483 | 0.6233 | +0.000251 | 0.6813 |
| Val | LOW-crossing | 290 | 0.541 | 0.1893 | +0.000976 | **0.0233** |
| Val | HIGH-crossing | 234 | 0.543 | 0.1313 | +0.000006 | 0.9867 |

**Year-by-year (LOW-crossing tercile's own P(continuation)):**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 101 | 0.515 | 0.6473 |
| 2021 | 97 | **0.670** | **0.0000** |
| 2022 | 91 | **0.626** | **0.0233** |
| 2023 | 90 | 0.578 | 0.1320 |
| 2024 | 97 | 0.505 | 0.6553 |
| 2025 | 103 | 0.544 | 0.3867 |

**All 6 individual years show P(continuation) above 50% for the LOW-crossing tercile, no dissenting year** — a genuinely consistent, if not uniformly significant, directional-probability texture. 2 of 6 years individually significant (2021, 2022).

## 4. Interpretation — probability vs. magnitude diverge

A notable, honestly-disclosed divergence: development's own LOW-crossing tercile clears significance on the **probability** metric (p=0.0013) but not on mean return (p=0.52); validation's own LOW-crossing tercile clears significance on **mean return** (p=0.0233) but not on probability (p=0.19, a near-miss). Neither metric individually passes the full two-gate standard in both blocks simultaneously — but both metrics lean the same direction in both blocks, and the year-by-year probability record shows 6/6 years above 50% with no dissent. The HIGH-crossing (contested) tercile behaves closer to the predicted contrast case — no significant tendency in development, only a similarly-sized near-miss in validation — consistent with, though not a decisive confirmation of, the account that a genuinely contested first hour carries less forward directional information than a decisive one.

## 5. Classification

**MARGINAL for the LOW-crossing/continuation directional-probability finding.** Real, sign-consistent evidence (6/6 years, both blocks lean the same direction on both metrics) that does not clear a full two-gate standard on either single metric. Genuinely informative as the first screen run under the new probability-first framing: illustrates concretely why reporting BOTH the hit-rate and the mean-return test matters — a candidate can show a real probability skew without a correspondingly significant mean-return effect (and vice versa), which a mean-return-only test would have missed or mischaracterized.

## 6. What was deliberately NOT done

Per the v22.385 standing instruction: no threshold was tuned, no entry timing was engineered beyond the natural 10:30 ET session split already implied by the construction, no stop or exit was derived, and no filter was added post-hoc. This screen stops at characterizing the conditional probability itself.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
