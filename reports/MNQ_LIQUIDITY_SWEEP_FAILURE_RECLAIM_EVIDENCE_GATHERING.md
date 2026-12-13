# MNQ — Liquidity Sweep → Failure → Reclaim (Prior-Day High/Low) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.2+)
**Data layer:** pure OHLC (Part I §3), full 2020–2025 coverage — the first ACTIVE-list mechanism under the v21.2 MBO deprioritization, chosen directly per the owner's own explicit "continue with the best option" instruction.
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget (MNQ-OHLC ledger, 0/60 used).
**Script:** `scripts/mnq_liquidity_sweep_failure_reclaim_evidence_gathering.py`

## 1. Motivation

MARKET STATE → EVENT → MICROSTRUCTURE REACTION → ENTRY → STOP → SCALP → EXIT (RESEARCH_RULES.md §16), applied concretely: **MARKET STATE** = an objectively defined level exists (prior RTH day's own high/low). **EVENT** = price sweeps beyond the level intrabar (a wick penetration, using the bar's own high/low, not merely its close). **MICROSTRUCTURE REACTION** = does the sweep fail — price closes back on the origin side within a short window (a reclaim) — or does it hold/extend (a successful breakout, a structurally different, already-separately-tested phenomenon)? **ENTRY** = at the reclaim confirmation bar's own close, betting on continued reversal back into the prior range.

**Mechanism / named loser (Part II §II.6):** a liquidity sweep beyond a well-known level (watched by many participants, a plausible location for resting stop orders) plausibly triggers a cluster of stop-loss and breakout-chasing orders that provide the very liquidity for a reversal once the initial aggressive push exhausts — breakout-chasers entering at or just after the sweep are the structurally forced/wrong-footed counterparty once price reclaims the level.

## 2. Construction

Prior RTH day's own high/low (no lookahead). Sweep event: first bar per day whose own high/low penetrates the level intrabar. Reclaim confirmation: within 15 minutes, the first bar whose close falls back on the origin side. Entry direction: against the sweep (short after an up-sweep reclaim, long after a down-sweep reclaim). Real point-value MAE/MFE over 15 forward minutes, built in from the start per §15's own new standard. Standard dev 2020–2022 / validation 2023–2025 split.

## 3. Results

**Sweeps**: 844 up, 684 down. **Reclaim rate**: 60.0% of sweeps fail within 15 minutes (917 of 1,528).

| Block | Horizon | n | mean signed ret | p |
|---|---|---|---|---|
| Dev | 5m | 474 | -0.000043 | 0.6467 |
| Dev | 10m | 474 | +0.000043 | 0.8573 |
| Dev | 15m | 474 | +0.000094 | 0.5727 |
| Val | 5m | 443 | -0.000027 | 0.7760 |
| Val | 10m | 443 | +0.000005 | 0.9000 |
| Val | 15m | 443 | +0.000046 | 0.7193 |

**MAE/MFE (15-minute horizon, real point values):**

| Block | MFE mean | MAE mean | Ratio | MFE≥2pts & MAE<1pt |
|---|---|---|---|---|
| Dev | 32.520 | 32.934 | 0.987 | 3.4% |
| Val | 35.701 | 34.048 | 1.049 | 1.8% |

## 4. Interpretation

**A clean, well-powered null on every measure.** No cell reaches significance at any horizon in either block. The MAE/MFE ratios sit almost exactly at parity in both blocks (0.987, 1.049) — no meaningfully favorable excursion profile. The illustrative favorable-trade rate is *low* in both blocks (3.4%, 1.8%) — notably lower than either the swing-break-order-flow reconsideration (5.4–5.7%) or the parked order-flow/price-disagreement finding (10.4–12.3%), the two other MAE/MFE analyses run this session.

This is consistent with RESEARCH_RULES.md's own staleness gate (Part II §II.7): "liquidity sweep → failure → reclaim" / "stop-hunt reversal" is a widely taught, widely traded discretionary pattern on a well-known, easily-identified level (prior-day high/low) — exactly the kind of famous public pattern expected to carry little exploitable edge in a modern, algorithmically-competitive market, and the result here is consistent with that expectation.

**Classification: NULL.**

## 5. Session status

First ACTIVE-list (OHLC-native) mechanism screen under v21.2. Genuinely well-powered given full 2020–2025 coverage and a proper two-gate split — a meaningful contrast to the coverage-limited MBO screens earlier this session. Natural next variants, not run here: the same construction on a different objectively-defined level (overnight high/low, a confirmed swing point) — genuinely distinct reference levels, not a rescue of this specific null; or moving to the next ACTIVE-list mechanism (breakout → absorption → failure, exhaustion after an extreme move).
