# MNQ Overnight First-Half/Second-Half Direction Alignment — Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.394)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1` remain frozen, entirely untouched.

## 1. Motivation

A genuinely fresh session-transition construction: does the FIRST HALF of the overnight (CME Globex) session — 16:00 ET (RTH close) through midnight — carry directional momentum into the SECOND HALF — midnight through 09:30 ET (RTH open)? Distinct from every prior overnight construction (full-overnight return v19.21 MARGINAL; overnight range v22.185 magnitude; overnight swing-density v22.372/381 magnitude; overnight VWAP deviation/position/slope v22.49/50/338/343; the intraday pre-lull/post-lull alignment v22.392, which splits the RTH midday lull, not the overnight session) — this is the first screen to split the overnight session itself into two sub-windows and test alignment between them.

## 2. Construction

For each RTH trading day: `first_half_direction` = sign of the log return from the first to the last bar in [16:00 ET prior day, 24:00 ET prior day); `second_half_direction` = sign of the log return from the first to the last bar in [00:00 ET today, 09:30 ET today). Primary output: P(second half matches first half's own direction) tested against a null of 0.5 via block-bootstrap on the binary match indicator. CONTINUATION vs. EXHAUSTION/REVERSAL tested with equal seriousness, no direction assumed in advance.

## 3. Result

| Block | n | P(continuation) | 95% CI | p (vs 0.5) | mean signed 2nd-half return | p (return) |
|---|---|---|---|---|---|---|
| Dev (2020-2022) | 770 | 0.479 | [0.444, 0.510] | 0.1973 | -0.000514 | 0.0147 |
| Val (2023-2025) | 771 | 0.506 | [0.468, 0.542] | 0.7767 | +0.000427 | 0.0160 |

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 255 | 0.490 | 0.5780 |
| 2021 | 258 | 0.484 | 0.6287 |
| 2022 | 257 | 0.463 | 0.1813 |
| 2023 | 256 | 0.492 | 0.6793 |
| 2024 | 258 | 0.508 | 0.9900 |
| 2025 | 257 | 0.518 | 0.6500 |

## 4. Classification

**NULL — genuine sign instability on the effect-size metric.** The probability metric itself never clears significance in either block or any individual year (range 0.463-0.518). But the mean signed second-half return DOES clear significance individually in BOTH blocks — with OPPOSITE signs (dev -0.000514, p=0.0147, exhaustion-leaning; validation +0.000427, p=0.0160, continuation-leaning). This is the same shape already documented for the sign-only lag-1 return autocorrelation screen (v19.20) and volume-profile skew (v22.377): a massively significant per-block relationship that reverses sign between blocks is evidence of regime instability, not a real tradable directional tendency, and is correctly classified NULL rather than MARGINAL.

## 5. Interpretation

A genuinely informative probability/magnitude divergence: the binary hit-rate stays essentially at chance throughout (no genuine directional skew ever detected), while the signed-return effect-size metric is unstable in sign — likely reflecting that a small number of large-magnitude days drive the mean-return significance test without corresponding to a genuine, broadly-reproducible directional bias in the majority of days. Illustrates why this program's own new methodology (v22.385) reports both metrics rather than relying on either alone.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
