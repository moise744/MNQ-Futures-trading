# XAU/USD London Efficiency → NY Continuation — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.202)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

Cross-instrument test of the morning trend-efficiency continuation idea just tested on MNQ (v22.201, sign-consistent between groups but NULL). XAU/USD has no single "RTH morning"; the natural analogue is the London session (gold's own historical primary hub) as the trend-forming window, testing continuation into the following NY session.

**Mechanism, named loser, both tested equally**: identical framing to the MNQ screen — HIGH-EFFICIENCY/TREND-DAY vs. LOW-EFFICIENCY/CHOPPY.

## 2. Construction

`scripts/xauusd_session_efficiency_continuation_evidence_gathering.py`. ER = |net London move| ÷ path length over the London session; target = NY-session return (NY close vs. London close), signed onto the London session's own net direction, terciled by ER.

## 3. Result

| Block | Group | n | mean | p | Lean |
|---|---|---|---|---|---|
| Development | High efficiency | 258 | +0.000376 | 0.479 | Continuation (ns) |
| Development | Low efficiency | 258 | +0.000191 | 0.655 | Continuation (ns) |
| Validation | High efficiency | 258 | +0.000319 | 0.382 | Continuation (ns) |
| Validation | Low efficiency | 258 | +0.000000 | 0.931 | Continuation (ns) |

Unlike MNQ's own version (where high- and low-efficiency groups leaned *opposite* directions, a genuine discrimination texture even without significance), here both groups lean the same direction (continuation) in both blocks — essentially a generic, undifferentiated mild-continuation texture with no efficiency-based discrimination at all.

## 4. Classification

**NULL for the discrimination hypothesis.** Does not replicate MNQ's own sign-differentiated texture — efficiency does not discriminate London-to-NY continuation on XAU/USD in any way. Does not alter MNQ's own v22.201 classification.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
