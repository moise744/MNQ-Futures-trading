# MNQ — Exhaustion After an Extreme Move (OHLC+volume) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.2+)
**Data layer:** `OHLC+volume` (Part I §3)
**Status:** Discovery-phase screen, third ACTIVE-list mechanism under v21.2. Not a formal pre-registered hypothesis; consumes no variant budget (MNQ-OHLC ledger, 0/60 used).
**Script:** `scripts/mnq_exhaustion_after_extreme_move_evidence_gathering.py`

## 1. Motivation

Deliberately not a re-test of Phase A screen 1 (extreme-move z-score reversal, RESEARCH_RULES.md v19.1, MARGINAL — dev decisively significant, validation fades), which tested magnitude alone with no MICROSTRUCTURE REACTION confirmation step. This adds a genuine volume-exhaustion confirmation: MARKET STATE (normal trading) → EVENT (extreme 5-minute move, same z-score construction reused verbatim) → MICROSTRUCTURE REACTION (exhaustion — does the move's own supporting volume fall off, and does price fail to extend further, over the next 2 bars?) → ENTRY (fade once confirmed).

**Mechanism / named loser (Part II §II.6):** an extreme move whose own supporting volume fades quickly, without further price progress, plausibly reflects a short-lived burst of forced/aggressive participation (stop cascades, momentum-chasing) that has already exhausted itself — late entrants expecting continuation are the structurally forced counterparty once the move fails to sustain.

## 2. Construction

Extreme 5-minute z-score (top/bottom decile, reused from Phase A screen 1). Exhaustion confirmation: over the next 2 bars, volume falls into the bottom tercile relative to the move's own supporting volume, AND price makes no further progress in the move's own direction. Entry: fade at the confirmation point. Real point-value MAE/MFE over 15 forward minutes, built in from the start. Standard dev 2020–2022 / validation 2023–2025 split.

## 3. Results

**Development** (59,565 extreme-move bars, 12,143 exhaustion events):

| Horizon | mean signed ret | p |
|---|---|---|
| 5m | +0.000022 | 0.2320 |
| 10m | +0.000025 | 0.3380 |
| 15m | +0.000026 | 0.3767 |

MAE/MFE: MFE mean=27.748, MAE mean=27.504, ratio **1.009**, favorable-trade rate 3.2%.

**Validation** (59,424 extreme-move bars, 11,737 exhaustion events):

| Horizon | mean signed ret | p |
|---|---|---|
| 5m | +0.000019 | 0.2760 |
| 10m | -0.000001 | 0.9420 |
| 15m | -0.000008 | 0.7467 |

MAE/MFE: MFE mean=29.355, MAE mean=29.447, ratio **0.997**, favorable-trade rate 2.6%.

## 4. Interpretation

**A clean null on every measure, in both blocks.** No cell reaches significance anywhere (best p=0.232). Both blocks lean the same weak direction at 5m (positive, confirming the fade) without any statistical support, and both MAE/MFE ratios sit essentially at exact parity. Notably, *development itself* is null here — unlike the original unconditioned magnitude screen (v19.1), which had a decisively significant development block (p=0.0000). The volume-exhaustion confirmation filter did not isolate a stronger subset of the original signal; if anything, it appears to have diluted whatever fragile development-block effect existed in the unconditioned version, rather than sharpening it.

**Classification: NULL.**

## 5. Session status

Third ACTIVE-list mechanism screen. Tally so far: liquidity sweep (NULL), breakout-absorption (MARGINAL, exact-parity validation fade), exhaustion-after-extreme-move (NULL). All three genuinely well-powered with full 2020–2025 coverage. Remaining ACTIVE-list candidates: failed breakout at overnight high/low, absorption near objectively defined levels (a genuinely distinct construction from breakout-absorption-failure, focused on levels rather than range breaks).
