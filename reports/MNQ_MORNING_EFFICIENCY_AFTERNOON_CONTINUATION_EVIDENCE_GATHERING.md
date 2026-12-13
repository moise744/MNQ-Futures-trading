# MNQ Morning Trend Efficiency → Afternoon Continuation — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.201)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A fresh intraday application of Kaufman's Efficiency Ratio concept (already used for the overnight session, v22.187/200), now applied *within* the RTH session itself: does the morning session's own trend efficiency (net move ÷ total path length traveled — how smooth vs. choppy the trend was) predict afternoon continuation? Genuinely distinct from the already-tested Initial Balance screen (v22.52, NULL), which classified bias purely by which side of the first-60-minute range's own midpoint price sat on, never examining *how* that morning move was achieved.

**Mechanism, named loser, both tested equally**: HIGH-EFFICIENCY/TREND-DAY (a smooth, low-noise morning trend reflects genuine, broadly-shared conviction — the classical "trend day" signature — favoring continuation) vs. LOW-EFFICIENCY/CHOPPY-MORNING (indecision that resolves independently of the morning's own noisy direction).

## 2. Construction

`scripts/mnq_morning_efficiency_afternoon_continuation_evidence_gathering.py`. RTH-only, pure OHLC. Morning window = 09:30-10:30 ET (matching the Initial Balance screen's own window); ER = |net move| ÷ path length (sum of absolute 1-min moves); target = afternoon return (16:00 vs. 10:30), signed onto the morning's own net direction, terciled by ER.

## 3. Result

| Block | Group | n | mean | p | Lean |
|---|---|---|---|---|---|
| Development | High efficiency | 258 | +0.000521 | 0.278 | Continuation (ns) |
| Development | Low efficiency | 258 | −0.000057 | 0.863 | Reversal (ns) |
| Validation | High efficiency | 258 | +0.000455 | 0.266 | Continuation (ns) |
| Validation | Low efficiency | 258 | −0.000187 | 0.661 | Reversal (ns) |

All 4 cells lean the same direction within their own group across both blocks (High: continuation both blocks; Low: reversal both blocks) — no sign flip anywhere — but no cell individually clears significance.

## 4. Classification

**NULL.** Does not meet this program's own bar for MARGINAL (no significant cell in either block), though the sign consistency across all 4 cells is disclosed honestly as a texture, not escalated into a claim.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
