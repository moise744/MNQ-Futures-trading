# MNQ Weekly Extreme-Return Reversal — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.400)
**Track:** Track B, autonomous continuation, under the v22.385 conditional-directional-probability objective
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

Pivoting deliberately away from the now well-mined "coiled spring" magnitude-persistence chain to a genuinely fresh DIRECTIONAL (Question B) construction: completing the multi-scale extreme-move-reversal family at the one timescale never directly tested — a full ISO calendar week. This family already spans two scales: the 5-minute magnitude z-score (v19.1, MARGINAL — real development-block reversal, fades in validation) and the 3-day cumulative-return extreme (v22.128, MARGINAL — development significant, validation correctly-signed but power-limited). This screen asks the identical question one scale coarser: does an extreme *weekly* return (not merely a week-over-week sign, v22.242, NULL — a magnitude-blind test) predict reversal or continuation the following week?

## 2. Construction

ISO-week grouping (Mon-Sun calendar weeks, degenerate short weeks with <2 trading days dropped, reusing the established convention from v22.397); weekly return = log(week's own last-day close) − log(week's own first-day open); causally z-scored against a trailing 12-week rolling std (shifted one week, no lookahead); top/bottom decile (10%/90%) = extreme week; forward target = the immediately following week's own return, signed onto the extreme week's own direction (reversal prediction = negative sign). Both REVERSAL and CONTINUATION accounts tested with equal seriousness. Standard dev 2020-2022/validation 2023-2025 split.

**Construction verified against a hand-built synthetic boundary case before trusting any real-data result**: a 20-week synthetic series with a single deliberately extreme week (+5% amid a run of small ±0.1% alternating weeks) confirmed the trailing-std's own causal shift (the extreme week's own value never leaks into its own z-score denominator) and the forward-target shift (points to the immediately following week only) — 0 errors.

## 3. Result — genuinely underpowered and inconsistent, not a fading real effect

| Block | n extreme weeks | P(reversal wins) | prob p | mean reversal-signed return | ret p |
|---|---|---|---|---|---|
| Dev (2020–2022) | 30 | 0.6000 | 0.3207 | +77.63bp | 0.0793 |
| Val (2023–2025) | 32 | 0.4062 | 0.2160 | −3.56bp | 0.9173 |

Development shows a near-miss on the *magnitude* metric only (p=0.0793) but not on the probability metric (p=0.3207) — the two metrics disagree on how close to significant this block actually is. Validation shows essentially nothing on either metric, with the probability point estimate drifting to the opposite side of 0.5 (0.406, favoring continuation) while the mean-return point estimate stays negligibly close to zero — not a clean sign flip on both metrics, closer to noise than a genuine opposite lean.

**Year-by-year:**

| Year | n | P(reversal) | p |
|---|---|---|---|
| 2020 | 10 | 0.5000 | 1.000 |
| 2021 | 12 | 0.5000 | 1.000 |
| 2022 | 12 | 0.7500 | **0.0470** |
| 2023 | 12 | 0.5833 | 0.667 |
| 2024 | 12 | 0.5000 | 0.975 |
| 2025 | 12 | 0.4167 | 0.959 |

Only 2022 clears significance, isolated with no supporting pattern in adjacent years — the classic single-year artifact this program's own placebo diagnostic (v19.30) has repeatedly calibrated against, not escalated further.

## 4. Classification

**NULL**, with an explicit power caveat — at 10%/90% decile thresholds and weekly resolution over a 6-year sample, only ~30 events land per block, a genuine sample-size limitation distinct from the cleaner "real dev effect, fades in validation" shape shown by this family's own 5-minute and 3-day cousins. Unlike v19.1/v22.128, this weekly-resolution cut does not show a consistent development-block signal across both metrics to be skeptical about in the first place.

## 5. Interpretation

The multi-scale extreme-move-reversal family (5-minute, 3-day, now weekly) shows its strongest, most internally consistent evidence at the intermediate 3-day scale (v22.128) — the 5-minute scale shows a real but fragile effect, and the weekly scale, tested here, shows no detectable effect at all, plausibly because the event count becomes too thin (≈30/block) to resolve a genuine but modest tendency from sampling noise at this coarsest resolution. This completes the family's own coverage across the three natural scales this program has tested, closing it without a clean win at the coarsest end.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
