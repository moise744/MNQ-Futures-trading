# MNQ: Level Fatigue — Does the Fade Reaction at a Prior-Day Level Weaken Across Successive Same-Day Tests?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.109)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Construction

A genuinely novel construction never tested in this program: every prior level-based screen (liquidity sweep, absorption near objective levels, overnight-level sweep, swing-point sweep) counts only the FIRST touch of a level per day. This screen asks whether the market's own reaction to a repeated intraday test of the same prior-day high/low weakens with each successive test. `scripts/mnq_level_fatigue_repeated_test_evidence_gathering.py`.

**Construction**: prior RTH day's own high/low (reused verbatim from v21.3); a "test" = a bar's own high (low) coming within a causal, volatility-scaled tolerance (10% of the prior day's own range, identical to v22.6/v22.7) of the level without breaking it, debounced by a minimum 5-minute gap since the level's own last qualifying test that day (so consecutive bars hovering near the level count as one episode); events bucketed by same-day touch number (1st, 2nd, 3rd+); forward return in the fade direction (away from the level) at 5/10/15-minute horizons, compared across buckets. Standard dev 2020-2022/validation 2023-2025 split.

**Mechanism, named loser**: DIMINISHING-REACTION account — the level's own first test consumes fresh resting liquidity, producing the strongest rejection; each successive test finds less resting liquidity, weakening the reaction. A NO-DIFFERENCE account tested with equal seriousness.

## 2. Result

| Bucket | Dev (n) | Dev result | Validation (n) | Validation result |
|---|---|---|---|---|
| 1st | 734 | not significant (best 5m, p=0.093) | 709 | **significant at 15m** (p=0.012, fade) |
| 2nd | 654 | not significant | 615 | not significant |
| 3rd+ | 6,250 | **significant at 10m/15m** (p=0.048, p=0.013, fade) | 6,154 | not significant |

**The discrimination hypothesis is NOT supported, and the pattern reverses between blocks**: development shows its own strongest, most significant fade reaction at the 3rd+ bucket (the opposite of the diminishing-reaction prediction), while validation shows its own strongest reaction at the 1st bucket (matching the prediction) — an ordering-flip between blocks, the same non-generalizing shape already documented for other regime-discrimination attempts in this program (e.g. v22.2, v22.74).

## 3. Classification

**NULL for the level-fatigue discrimination hypothesis** — no consistent ordering by touch number across both blocks. Does not itself contradict the underlying "resting liquidity is finite" intuition, only that this specific operationalization (same-day touch count, 10% tolerance, 5-minute debounce) fails to isolate it reliably.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
