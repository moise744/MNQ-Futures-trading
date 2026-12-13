# MNQ Pre-Open Window (09:00-09:29 ET) — RTH Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.389)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched. A genuinely NEW base mechanism.

## 1. Motivation

A genuinely fresh OHLC-derived condition: the pre-open window's own net direction — specifically the last 30 minutes immediately before the RTH open (09:00-09:29 ET) — predicting RTH's own direction. Distinct from the already-tested full-overnight-return screen (v19.21, MARGINAL, uses the entire overnight session from the prior RTH close) and the "late overnight extreme" screen (v22.218, NULL, tests WHICH EXTREME occurred later, not the pre-open window's own net return). Motivated by the premarket hour immediately preceding the open being when institutional order flow for the opening auction is most actively forming.

## 2. Construction

RTH-only entries/exits per Part I §2; premarket data used only to define the signal per Part I §19. `pre_open_direction` = sign of the log return from 09:00 ET to 09:29 ET; target = sign of the RTH open-to-close return. CONTINUATION vs. EXHAUSTION/REVERSAL tested with equal seriousness. Primary output: P(RTH direction matches pre_open_direction) vs. null 0.5.

## 3. Result

| Block | n | P(continuation) | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|
| Dev | 766 | 0.504 | 0.7753 | +0.000287 | 0.3847 |
| Val | 767 | 0.497 | 0.8253 | +0.000475 | 0.1060 |

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 252 | 0.452 | 0.1720 |
| 2021 | 257 | 0.529 | 0.4407 |
| 2022 | 257 | 0.529 | 0.3567 |
| 2023 | 255 | 0.482 | 0.6973 |
| 2024 | 256 | 0.531 | 0.2993 |
| 2025 | 256 | 0.477 | 0.3980 |

## 4. Classification

**NULL, decisively.** P(continuation) sits essentially exactly at chance in both blocks (0.504, 0.497), with tight confidence intervals given the well-powered sample (n≈766/block), and every individual year hovers within a narrow 0.45-0.53 band with no year approaching significance. This is a genuinely decisive absence of effect, not merely an underpowered one.

## 5. Interpretation

Unlike the full overnight session (which showed a real, if non-two-gate-passing, tendency in the already-tested v19.21 screen), the final 30 minutes immediately before the RTH open carries no detectable directional information on its own. A plausible, disclosed explanation (reasonable hypothesis, not tested further): the pre-open window's own short duration and thin premarket liquidity may make its net direction more idiosyncratic/noisy than the fuller overnight session's own accumulated move, diluting rather than concentrating whatever signal the longer window carries.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
