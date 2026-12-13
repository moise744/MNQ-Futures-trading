# MNQ — Breakout → Absorption → Failure (OHLC+volume) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.2+)
**Data layer:** `OHLC+volume` (Part I §3 — MNQ volume, genuinely exchange-reported, used freely but explicitly labeled)
**Status:** Discovery-phase screen, second ACTIVE-list mechanism under v21.2. Not a formal pre-registered hypothesis; consumes no variant budget (MNQ-OHLC ledger, 0/60 used).
**Script:** `scripts/mnq_breakout_absorption_failure_evidence_gathering.py`

## 1. Motivation

MARKET STATE (a recent 20-bar trading range exists) → EVENT (price breaks out of it) → MICROSTRUCTURE REACTION (absorption — the breakout occurs on unusually high volume yet fails to extend within a few bars, the OHLC-volume analogue of an order-flow absorption signature since MBO data is deprioritized, §3) → ENTRY (fade once absorption is confirmed) → STOP (beyond the breakout's own extreme) → SCALP.

**Mechanism / named loser (Part II §II.6):** a breakout on genuinely heavy volume that nonetheless fails to extend plausibly reflects a large passive counterparty absorbing the breakout's own aggressive flow — breakout-chasers expecting continuation are the structurally forced counterparty once the absorption becomes evident and price reverts.

## 2. Construction

20-bar rolling high/low range; breakout = first bar closing beyond it. Causal volume ratio (vs. trailing 20-day average, shifted). High-volume breakouts = top tercile of volume ratio. Absorption = high-volume breakout with signed follow-through ≤ 0 over the next 3 bars (no further progress). Entry: fade at the 3-bar confirmation point. Real point-value MAE/MFE over 15 forward minutes, built in from the start. Standard dev 2020–2022 / validation 2023–2025 split.

## 3. Results

**Development** (n=24,638 breakouts, 8,213 high-volume, 4,142 absorption events):

| Horizon | mean signed ret | p |
|---|---|---|
| 5m | +0.000095 | **0.0053** |
| 10m | +0.000139 | **0.0020** |
| 15m | +0.000152 | **0.0047** |

MAE/MFE (15min from confirmation): MFE mean=31.159, MAE mean=29.363, ratio **1.061**, favorable-trade rate 2.9%.

**Validation** (n=23,101 breakouts, 7,701 high-volume, 4,042 absorption events):

| Horizon | mean signed ret | p |
|---|---|---|
| 5m | +0.000020 | 0.4327 |
| 10m | +0.000013 | 0.7253 |
| 15m | +0.000001 | 0.9707 |

MAE/MFE: MFE mean=32.513, MAE mean=32.498, ratio **1.000** (exact parity), favorable-trade rate 2.6%.

## 4. Interpretation

**Development is decisively significant at all three horizons** (p=0.0053/0.0020/0.0047) on a large, well-powered sample (n=4,142) — the fade direction is confirmed, with a modestly favorable MAE/MFE ratio (1.061). **Validation shows literally no effect** — significance clears nowhere, and the MAE/MFE ratio sits at *exact* parity (1.000), among the cleanest possible "complete fade" results this session has produced, on a comparably large validation sample (n=4,042).

This is the same recurring shape documented extensively throughout this program: a real, well-powered development-block effect that does not survive validation. Per this session's own established practice, a candidate that fails to pass both gates does not trigger the year-by-year replication check (reserved for candidates that clear both gates initially) — this one clears only development.

**Classification: MARGINAL.**

## 5. Session status

Second ACTIVE-list mechanism screen, genuinely well-powered with full 2020–2025 coverage. Combined with the liquidity-sweep screen (NULL), two ACTIVE-list mechanisms now tested since MBO was deprioritized — one clean null, one real-but-unreplicated development effect, both benefiting from the full statistical power the MBO screens could never achieve. Natural next steps: exhaustion after an extreme move, or failed breakout at overnight high/low, per the remaining ACTIVE list (RESEARCH_RULES.md §25).
