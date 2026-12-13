# XAU/USD Inside Day Breakout — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.268)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

The classical "Inside Day" setup just tested on MNQ (v22.268, NULL — a full sign flip between blocks, both individually significant, opposite directions), applied fresh to XAU/USD. Built and parameterized entirely independently, per Part I §2/22's own cross-asset-independence requirement — no assumption the MNQ result transfers.

**Mechanism, both tested equally**: CONTINUATION (an inside day's own tight, contained range resolves via a following genuine directional break) vs. REVERSAL (the breakout overextends on still-thin, indecisive liquidity). Staleness-gate expectation disclosed up front.

## 2. Construction

`scripts/xauusd_inside_day_breakout_evidence_gathering.py`. NY-session-only, pure OHLC, daily bars. Inside day = today's own NY-session high < prior day's own high AND today's own low > prior day's own low. Following day's own first bar closing beyond the inside day's own high/low defines a breakout event; forward return signed onto direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

481 inside days flagged out of 1,879 trading days.

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 285 | −0.000090 | **0.0180 (SIG, reversal)** |
| Development | 10m | 285 | −0.000087 | 0.2940 (ns, reversal) |
| Development | 15m | 285 | +0.000012 | 0.9047 (ns, continuation) |
| Development | 30m | 285 | −0.000129 | 0.5347 (ns, reversal) |
| Development | 60m | 285 | +0.000043 | 0.7500 (ns, continuation) |
| Validation | 5m | 273 | +0.000057 | 0.3147 (ns, continuation) |
| Validation | 10m | 273 | +0.000014 | 1.0000 (ns, continuation) |
| Validation | 15m | 273 | +0.000090 | 0.4047 (ns, continuation) |
| Validation | 30m | 273 | −0.000029 | 0.5167 (ns, reversal) |
| Validation | 60m | 273 | +0.000056 | 0.9533 (ns, continuation) |

Development shows one significant cell (5m, reversal-leaning) that does not hold at any other horizon within the same block; validation shows no significant cell anywhere and leans continuation at 4 of 5 horizons — a fade of the one development-block near-effect, not a replication, and does not match MNQ's own dramatic sign-flip pattern either. Independently null.

## 4. Classification

**NULL** — no significant, replicated directional tendency on either instrument. Combined with MNQ's own NULL result (a full sign-flip pattern, v22.268), the classical Inside Day setup shows no detectable, stable edge on either instrument this program covers.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
