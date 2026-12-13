# MNQ GEX Sign-Flip Transition Event — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.217)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A fresh TRANSITION-EVENT framing of dealer Gamma Exposure (GEX, SqueezeMetrics, already validated as a magnitude predictor — Hypothesis RRRRRR), genuinely distinct from every prior GEX construction this program has tried (a static REGIME split: v20.3 intraday-momentum-by-regime NULL, v22.21 `MNQ_CAA1`-by-regime inconclusive/power-limited, v22.10 order-flow-by-regime NULL). None of those asked about the TRANSITION itself — the specific day GEX crosses zero, the day dealer hedging flow mechanically reverses direction.

**Mechanism, named loser, both tested equally**: FLIP-TO-NEGATIVE account (pro-cyclical hedging begins, favoring CONTINUATION of the flip day's own move) vs. FLIP-TO-POSITIVE account (counter-cyclical/dampening hedging begins, favoring REVERSAL of the flip day's own move).

## 2. Construction

`scripts/mnq_gex_sign_flip_transition_evidence_gathering.py`. Daily; prior-trading-day-only GEX (causal, `prior_value`); a flip event = today's own GEX sign differs from yesterday's own. Forward target = the FOLLOWING day's own full-session return, signed onto the flip day's own realized direction. Both flip types disclosed regardless of outcome.

## 3. Result

| Block | Flip type | n | mean | p | Actual | vs. prediction |
|---|---|---|---|---|---|---|
| Development | To-negative (predict continuation) | 37 | −0.001947 | 0.4180 | reversal | contradicts |
| Development | To-positive (predict reversal) | 37 | −0.000223 | 0.6013 | reversal | matches |
| Validation | To-negative (predict continuation) | 16 | −0.002804 | 0.0520 | reversal | contradicts |
| Validation | To-positive (predict reversal) | 16 | −0.005558 | **0.0333** | reversal | matches |

**Flip-to-negative**: contradicts its own prediction in both blocks (leans reversal, not continuation), neither individually significant.

**Flip-to-positive**: matches its own prediction in both blocks (leans reversal), development not significant (p=0.60), validation significant (p=0.0333) — the dev-insignificant/validation-significant same-sign asymmetry Part I Sec 10 requires escalating before drawing any conclusion.

**Year-by-year check on flip-to-positive (escalated per standing discipline)**: 2020 n=9 (p=0.0000), 2021 n=8 (p=0.879, dissents in sign), 2022 n=20 (p=0.0000, dissents in sign — flips positive), 2023 n=10 (p=0.0000), 2024 n=1 (too few to test), 2025 n=5 (p=0.0000). The p=0.0000 readings on samples as small as n=5-9 are themselves a red flag: at this size the block-bootstrap (block_size=5) can produce degenerate, overconfident p-values from a handful of observations, not genuine statistical reliability. With only 53 flip-to-positive events across the full 6-year sample and one year (2024) offering just a single event, this construction is intrinsically too rare to support a trustworthy year-by-year read in either direction.

## 4. Classification

**Flip-to-negative: NULL** (contradicts its own prediction, not significant in either block).

**Flip-to-positive: BLOCKED** (Part I Sec 23) — the pooled validation-block significance cannot be reliably distinguished from a small-sample artifact once checked against individual years, several of which are too thin to test at all (n=1 in 2024). Not classified NULL (that would overstate confidence there is no effect) nor MARGINAL (that would overstate confidence in the pooled reading) — genuinely blocked by the sign-flip event's own intrinsic rarity on MNQ (~9/year).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
