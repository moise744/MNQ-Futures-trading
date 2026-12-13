# MNQ Turtle-Channel Held-Breakout Continuation — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.152)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

The natural complementary test to v22.151's own just-closed "Turtle Soup" failed-breakout fade (NULL): the original Turtle Trading System's own actual signal — a breakout of the rolling 20-trading-day Donchian channel that HOLDS (closes beyond the channel, not back inside it), traded for continuation. Reuses the identical channel construction; only the event definition and predicted direction differ. Staleness-gate expectation disclosed up front — possibly the single most famous systematic trading signal in existence.

## 2. Construction

`scripts/mnq_turtle_channel_breakout_continuation_evidence_gathering.py`. RTH-only, pure OHLC, daily bars. Channel = trailing 20-day high/low, shifted 1 day (causal). Held-breakout-up: today's close exceeds the channel high. Held-breakout-down is the mirror. Entry at today's close; forward return over 1/3/5/10 trading days signed onto the breakout's own direction (positive = continuation).

## 3. Result

278 total held-breakout days across 1,548 trading days (2020-2025).

| Block | Horizon | n | mean | p | Lean |
|---|---|---|---|---|---|
| Dev (2020-2022) | 1d | 158 | −0.001629 | 0.0913 | reversal (ns) |
| Dev | 3d | 157 | −0.000315 | 0.7820 | reversal (ns) |
| Dev | 5d | 157 | +0.001249 | 0.6247 | continuation (ns) |
| Dev | 10d | 155 | +0.002516 | 0.3627 | continuation (ns) |
| Validation (2023-2025) | 1d | 120 | +0.001038 | 0.1060 | continuation (ns) |
| Validation | 3d | 120 | +0.001334 | **0.0193** | **continuation (SIGNIFICANT)** |
| Validation | 5d | 120 | −0.000758 | 0.8027 | reversal (ns) |
| Validation | 10d | 120 | −0.002057 | 0.6420 | reversal (ns) |

No consistent pattern: sign flips between blocks at every horizon (1d, 3d, 5d, 10d all disagree in sign between dev and validation), and within each block the sign also flips across horizons. Only one of 8 cells (validation 3d) clears significance, with no supporting development-block signal at that same horizon (dev 3d is reversal-leaning, the opposite sign) — this is a genuine sign flip, not the same-sign dev-insignificant/validation-significant asymmetry Part I §10 requires escalating to a year-by-year check; it reads as noise consistent with roughly one nominally-significant cell expected by chance across 8 tests at α=0.05.

## 4. Classification

**NULL.** No detectable, consistent directional relationship following a held 20-day channel breakout on MNQ — a genuinely inconsistent result across horizons and blocks, not a fading-but-real effect. Consistent with the staleness gate (Part II §II.7).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
