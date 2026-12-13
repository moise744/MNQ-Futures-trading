# XAU/USD — Liquidity Sweep at the Prior NY-Session Day's High/Low: Failure and Reclaim

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.52)
**Status:** Discovery-phase screen, resuming this track's own independent research order (Part I §25) from scratch. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used). This track's own seventh screen.
**Script:** `scripts/xauusd_liquidity_sweep_failure_reclaim_evidence_gathering.py`

## 1. Motivation

Following the owner's own choice, after MNQ-only ideas were confirmed genuinely exhausted (the book's own testable content fully closed, the non-book independent-edge search thinning), to resume XAU/USD's own from-scratch research order rather than replicate MNQ constructions onto it (the one such attempt, v22.38, failed to transfer). This is the next unexplored family per Part I §25's own XAU/USD order ("failed breakouts, support/resistance"), built and parameterized entirely fresh on gold's own data.

## 2. Mechanism and named loser (Part II §II.6)

A liquidity sweep beyond the prior NY-session day's own high/low — a natural, widely-watched reference level — plausibly triggers a cluster of stop-loss and breakout-chasing orders that provide the very liquidity for a reversal once the initial aggressive push exhausts. Breakout-chasers entering at or just after the sweep are the structurally wrong-footed counterparty once price reclaims the level. This mirrors MNQ's own liquidity-sweep-failure-reclaim family (v21.3, prior-day level, clean NULL on MNQ) — no result is assumed here in either direction.

## 3. Construction

"Prior day" = the immediately preceding NY-session trading day, reusing the already-verified NY-session infrastructure (v22.38). Sweep = the first bar per day whose own high/low penetrates beyond the prior day's own high/low. Reclaim = within a 15-minute window, the first bar closing back on the origin side. Entry = fade at the reclaim bar's own close. Real point-value MAE/MFE computed from the start. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | 5m | 10m | 15m | MAE/MFE ratio |
|---|---|---|---|---|---|
| Dev | 392 (200 long/192 short) | −0.000014 (0.89) | +0.000033 (0.59) | −0.000021 (0.98) | 0.977 |
| Val | 393 (200 long/193 short) | −0.000027 (0.28) | −0.000028 (0.62) | −0.000027 (0.41) | 0.937 |

## 5. Interpretation

**A clean, decisive null.** No cell approaches significance at any horizon in either block. Development shows an inconsistent sign (reversal at 5m/15m, continuation at 10m — essentially noise); validation leans reversal at all three horizons but far from significant. Both MAE/MFE ratios sit at or slightly below parity (0.977 dev, 0.937 validation) — no favorable excursion profile in either block, consistent with the absence of any significant directional signal.

**Classified NULL.** This mirrors MNQ's own version of this exact mechanism (v21.3, prior-day-level sweep-failure-reclaim, also a clean NULL) — the "stop-hunt fade" story does not show a detectable edge on gold either, using an independently-built, XAU-native construction. This is not evidence the two instruments share a common null mechanism (Part I §22 — never inferred without independent testing on each), simply two separately-earned null results for the same general idea.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
