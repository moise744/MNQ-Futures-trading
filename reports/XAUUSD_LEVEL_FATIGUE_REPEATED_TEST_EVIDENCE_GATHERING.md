# XAU/USD: Level Fatigue — Repeated Same-Day Prior-Level Tests

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.110)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Construction

The level-fatigue construction just tested on MNQ (v22.109, NULL discrimination), applied fresh to XAU/USD — built independently, not assumed to transfer, per Part I §2/§22's own cross-asset-independence requirement. `scripts/xauusd_level_fatigue_repeated_test_evidence_gathering.py`. Identical logic to the MNQ version: prior NY-session day's own high/low, tests bucketed by same-day touch number (1st/2nd/3rd+, 5-minute debounce), fade-direction forward return at 5/10/15-minute horizons compared across buckets. Standard dev 2020-2022/validation 2023-2025 split.

## 2. Result

| Bucket | Dev (n) | Dev result | Validation (n) | Validation result |
|---|---|---|---|---|
| 1st | 580 | not significant, near-zero | 593 | **significant at 5m** (p=0.006), but not 10m/15m |
| 2nd | 515 | not significant | 528 | not significant (10m/15m near-miss) |
| 3rd+ | 9,232 | not significant, near-zero | 9,646 | not significant, near-zero |

Development shows essentially no effect anywhere across all three buckets — tiny point estimates, no cell close to significance. Validation shows one isolated significant cell (1st bucket, 5m only) that does not hold at 10m/15m within the same block and has no supporting development-block signal.

## 3. Classification

**NULL** — a decisively cleaner null than MNQ's own version of this construction (which at least showed real, if non-generalizing, effects in both blocks). No development signal to be skeptical about, and validation's single significant cell does not replicate across horizons even within its own block. Consistent with the "resting liquidity is finite" intuition not being reliably captured by this operationalization on either instrument tested so far.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
