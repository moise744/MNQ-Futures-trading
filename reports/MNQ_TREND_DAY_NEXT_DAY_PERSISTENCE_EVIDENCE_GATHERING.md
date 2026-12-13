# MNQ Trend-Day → Next-Day Persistence (Cross-Day Efficiency Ratio) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.216)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A fresh CROSS-DAY application of Kaufman's Efficiency Ratio (already used same-day for the overnight session, v22.187/200, and for morning→afternoon RTH continuation, v22.201/202) — does yesterday's own full-RTH-session trend efficiency (smooth vs. choppy) predict today's own direction? Distinct from the already-tested "late extreme predicts next day" screen (v22.51, NULL), which used only which extreme came later, never the day's own trend smoothness.

**Mechanism, named loser, both tested equally**: PERSISTENCE/TREND-DAY account (a smooth, low-noise full-session trend day reflects a genuine, still-unfolding directional shift, continuing into the next session) vs. EXHAUSTION account (a smooth trend day consumes the available one-sided buying/selling interest, leaving the next day vulnerable to reversal).

## 2. Construction

`scripts/mnq_trend_day_next_day_persistence_evidence_gathering.py`. RTH-only, pure OHLC. ER(day) = |close−open| / sum(|1-min log return|) over the full RTH session (Kaufman's own standard definition, reused verbatim from the morning-ER screen). Trend-day event = ER in the top quartile of a trailing 60-day rolling distribution (causal, shifted). Target = the following day's own full-session return, signed onto the trend day's own net direction.

## 3. Result

| Block | n trend days | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 199 | −0.000277 | 0.6973 | Exhaustion (ns) |
| Validation (2023-2025) | 198 | −0.000246 | 0.8480 | Exhaustion (ns) |

Both blocks lean the same direction (exhaustion/reversal), no sign flip, but neither approaches significance.

## 4. Classification

**NULL.** Does not clear this program's own bar for MARGINAL (no significant cell in either block).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
