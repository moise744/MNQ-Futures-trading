# MNQ Overnight Single-Bar Flash Move — RTH Conditional Directional Probability

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.387)
**Track:** Track B, autonomous continuation, under the owner's own v22.385 refined objective (conditional directional probability as primary output, no thresholds/entries/stops/filters).
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched. A genuinely NEW base mechanism.

## 1. Motivation

A genuinely fresh OHLC-derived condition: the single largest 1-minute "flash move" within the overnight session (the bar with the largest absolute return) — distinct from every prior overnight construction (swing-point count v22.372/381, range v22.185/382, VWAP deviation v22.49/50, VWAP position v22.343 — none isolate the single most extreme individual bar's own direction as the signal).

## 2. Construction

RTH-only entries/exits per Part I §2; overnight session used only to define the signal per Part I §19. `flash_direction` = sign of the single 1-minute bar with the largest |log return| within the overnight window; target = sign of the RTH open-to-close return. CONTINUATION vs. EXHAUSTION/REVERSAL tested with equal seriousness. Primary output: P(RTH direction matches flash_direction) tested against a null of 0.5 via block-bootstrap on the binary match indicator; mean signed RTH return reported alongside as effect-size context.

## 3. Result

| Block | n | P(continuation) | p (vs 0.5) | mean signed return | p (return) |
|---|---|---|---|---|---|
| Dev | 774 | 0.512 | 0.5073 | +0.000323 | 0.3987 |
| Val | 773 | 0.484 | 0.3633 | −0.000192 | 0.5120 |

**Year-by-year:**

| Year | n | P(continuation) | p |
|---|---|---|---|
| 2020 | 258 | 0.496 | 0.9140 |
| 2021 | 258 | 0.461 | 0.2007 |
| 2022 | 258 | 0.578 | **0.0293** |
| 2023 | 257 | 0.490 | 0.5527 |
| 2024 | 259 | 0.479 | 0.4407 |
| 2025 | 257 | 0.482 | 0.5640 |

Development leans weakly toward continuation, validation leans weakly toward exhaustion/reversal — a genuine sign flip at the pooled level, not a fade of a real effect. Only 2022 individually clears significance, isolated with no supporting pattern in adjacent years (2021 and 2023 both lean the opposite direction).

## 4. Classification

**NULL.** No conditional directional probability detected — P(continuation) sits essentially at chance in both blocks (0.512 and 0.484, both well within the 95% CI of 0.5), and the sign instability across years (5 of 6 near 0.48-0.50, one outlier at 0.578) is consistent with pure sampling noise around an uninformative 50% baseline, not a genuine effect obscured by power limitations.

## 5. Interpretation

A single overnight 1-minute spike, isolated from its own surrounding context (unlike the already-validated overnight range and swing-density measures, both of which characterize the WHOLE overnight session), carries no detectable directional information for the following RTH session. Consistent with the account that an isolated flash move is more plausibly a liquidity artifact or noise spike on a single thin print than a genuine, still-unfolding information event.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
