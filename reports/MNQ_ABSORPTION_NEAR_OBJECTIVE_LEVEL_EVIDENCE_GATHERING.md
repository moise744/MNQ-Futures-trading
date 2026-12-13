# MNQ — Absorption Near Objectively Defined Levels (Last Pre-Book ACTIVE-List Item)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.5)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 0/60 used throughout).
**Script:** `scripts/mnq_absorption_near_objective_level_evidence_gathering.py`

## 1. Motivation

The last untested item from the original (pre-book) ACTIVE list, RESEARCH_RULES.md §25: "absorption near objectively defined levels." Genuinely distinct from the already-tested sweep-failure-reclaim (v21.3/v21.6, which requires an actual intrabar penetration *beyond* the level) and the breakout-absorption-failure screen (v21.4, which conditions on a rolling-range breakout, not a fixed reference level).

## 2. Construction

MARKET STATE = prior RTH day's own high/low (reused verbatim from v21.3). EVENT = an RTH bar's own high (low) comes within a causal, volatility-scaled tolerance (10% of the prior day's own range) of the level, on unusually high volume (top tercile of a causal 20-day volume ratio, threshold computed within each block's own distribution separately — no cross-block leakage), **without actually breaking the level** (high stays strictly below for a resistance test, low strictly above for a support test). MICROSTRUCTURE REACTION = absorption, by construction: aggressive volume pressed toward the level and failed to break it. ENTRY = fade away from the level at the test bar's own close. Real point-value MAE/MFE built in from the start (§15). Dev 2020-2022/validation 2023-2025.

## 3. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) | MAE/MFE ratio |
|---|---|---|---|---|---|
| Dev | 712 | −0.000100 (0.135) | −0.000175 (0.121) | **−0.000259 (0.0473)** | 0.876 |
| Val | 696 | −0.000026 (0.521) | −0.000093 (0.053) | **−0.000185 (0.0187)** | 0.921 |

**Both blocks clear significance at 15m, with the same sign — a genuine two-gate pass, one of very few this 45+-screen program has produced.** But the sign is *negative* in the fade direction: **the fade trade loses money on average, significantly, in both development and validation.** The MAE/MFE ratio confirms this independently — unfavorable (below 1.0, adverse excursion exceeds favorable excursion) in *both* blocks (0.876 dev, 0.921 validation), a consistent, not merely non-significant, unfavorable profile.

## 4. Interpretation

This is a genuinely notable result precisely because it is a clean two-gate pass — a rarity in this program's own record — but it **actively contradicts**, rather than fails to confirm, the pre-registered fade mechanism. A level tested with heavy volume and not immediately broken does *not*, on this evidence, reliably hold; if anything, the data leans toward the level eventually giving way in the tested direction over the following 15 minutes, both in development and validation, independently.

**Classified REJECTED for the absorption-implies-fade hypothesis** (Part I §23) — the mechanism is not merely unsupported, the evidence points the opposite way, consistently, at both gates. This is mechanistically plausible in hindsight: heavy volume pressing a level without an immediate breakthrough may more often reflect the *early* stage of an eventual break (participants building into a breakout that hasn't yet triggered) than a successfully defended level — the same kind of "wrong-signed relative to its own naive prediction, but real and replicated" shape already seen once this program (v20.2's own swing-break order-flow screen, which found the opposite sign from its own predicted mechanism and remained MARGINAL after failing a later replication check).

**Natural, independently-motivated follow-up (not run here, to avoid conflating two questions in one screen)**: a genuinely distinct continuation-at-absorption construction — betting that a heavily-tested level *breaks* rather than holds — using this identical event population but the opposite entry direction. This would not be a rescue of the fade hypothesis (which is closed, REJECTED); it would be an independently-motivated test of the mechanism this result itself now suggests.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
