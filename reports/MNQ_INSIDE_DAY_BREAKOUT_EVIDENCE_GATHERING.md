# MNQ Inside Day Breakout — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.267)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL — a full sign flip between blocks, both individually significant, opposite directions.**

## 1. Motivation

A genuinely fresh, classical, named DAILY-resolution setup never explicitly tested in this program: the "Inside Day" (a day whose own RTH range is fully contained within the immediately preceding day's own range). Distinct from the already-tested 1-minute inside bar (v19.24, NULL, single-preceding-bar containment) and from NR7 (v22.83/84, NULL, "narrowest of 7" — a different definition of compression that does not require containment).

**Mechanism, named loser, both tested equally**: CONTINUATION (an inside day reflects tight, indecisive trading inside an already-established range; the following day's own directional break reflects genuine resolution of accumulated pressure — the same Crabel-family account as NR7) vs. REVERSAL (the breakout overextends on the inside day's own thin, indecisive liquidity and reverts). Staleness-gate expectation disclosed up front — one of the most widely-taught setups in technical-analysis literature.

## 2. Construction

`scripts/mnq_inside_day_breakout_evidence_gathering.py`. RTH-only, pure OHLC, daily bars. Inside day = today's own high < prior day's own high AND today's own low > prior day's own low (strict containment). The following day's own first 1-minute bar closing beyond the inside day's own high/low defines a breakout event; forward return signed onto breakout direction, 5/10/15/30/60-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

171 inside days flagged out of 1,548 trading days (2020-2025).

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 81 | −0.000182 | 0.4260 (ns, reversal) |
| Development | 10m | 81 | +0.000036 | 0.2020 (ns, continuation) |
| Development | 15m | 81 | −0.000131 | 0.3933 (ns, reversal) |
| Development | 30m | 81 | −0.000223 | 0.2407 (ns, reversal) |
| Development | 60m | 81 | −0.001232 | **0.0140 (SIG, reversal)** |
| Validation | 5m | 107 | +0.000210 | **0.0020 (SIG, continuation)** |
| Validation | 10m | 107 | +0.000377 | **0.0000 (SIG, continuation)** |
| Validation | 15m | 107 | +0.000592 | **0.0000 (SIG, continuation)** |
| Validation | 30m | 107 | +0.000600 | **0.0000 (SIG, continuation)** |
| Validation | 60m | 107 | +0.000571 | **0.0127 (SIG, continuation)** |

Development leans REVERSAL, significant only at 60m. Validation leans CONTINUATION, significant at every horizon, decisively so at 10/15/30m (p=0.0000). This is a genuine sign flip between blocks with independently significant results on both sides — not merely a fade of a real effect, and not the same-sign dev-insignificant/validation-significant asymmetry Part I §10 flags for escalation (which requires the SAME sign in both blocks). Given the small event count (inside days occur only ~28×/year on MNQ, n=81/107 breakout events per block), this reads as genuine small-sample instability rather than a reproducible directional tendency — the same non-generalizing shape already documented for the Turtle Channel Breakout (v22.152) and several regime-discrimination attempts this program has tried.

## 4. Classification

**NULL** — no stable direction across the two chronological blocks; the significant cells in each block point opposite ways. Consistent with the staleness gate for a decades-old, widely-taught setup.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
