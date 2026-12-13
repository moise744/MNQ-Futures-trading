# XAU/USD: Three White Soldiers / Three Black Crows (Strong-Close Streaks)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.121)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Construction

The Three White Soldiers/Black Crows strong-close-streak construction just tested on MNQ (v22.120, MARGINAL), applied fresh to XAU/USD — built independently, not assumed to transfer, per Part I §2/§22's own cross-asset-independence requirement. `scripts/xauusd_three_soldiers_crows_evidence_gathering.py`. Identical construction: 3 consecutive bars, each bullish/bearish AND each closing in the outer quartile of its own high-low range; event fires at the 3rd (final) bar, genuinely causal.

## 2. Result — pooled two-block test

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Dev | 17,949 | **p=0.0000** (reversal) | **p=0.0000** (reversal) | **p=0.0000** (reversal) |
| Validation | 18,330 | not sig. (p=0.124, reversal) | not sig., near-miss (p=0.0533, reversal) | not sig. (p=0.241, reversal) |

Development is decisively significant at all 3 horizons. Validation stays correctly (reversal) signed at all 3 horizons — unlike MNQ's own version, which flipped sign at 5m — with the 10-minute horizon landing right at the significance boundary (p=0.0533).

## 3. Deliberate year-by-year replication (exception, per established precedent v19.21/v22.49-50)

Given the closeness of the 10m validation result and the sign consistency across every cell tested on both instruments, a year-by-year check was run before concluding, per this program's own established practice of making this exception for a close/consistent near-miss.

| Year | n | mean | p | Lean |
|---|---|---|---|---|
| 2020 | 5,726 | −0.000077 | **0.0010** | reversal, significant |
| 2021 | 6,111 | −0.000040 | **0.0300** | reversal, significant |
| 2022 | 6,112 | −0.000057 | **0.0040** | reversal, significant |
| 2023 | 6,635 | −0.000015 | 0.294 | reversal |
| 2024 | 6,229 | −0.000011 | 0.560 | reversal |
| 2025 | 5,495 | −0.000046 | 0.078 | reversal, near-miss |

**6 of 6 individual years reversal-signed, no dissenting year** — the same sign-consistency shape this program has repeatedly treated as noteworthy (e.g. `MNQ_CAA1`'s own 6/6-year replication). 3 of 6 years (all in the development block) are individually significant; the 3 validation years are not, though 2025 is itself a near-miss (p=0.078).

## 4. Classification

**MARGINAL** — does not clear the two-gate standard (validation's pooled 10m result stays just short of p<0.05), but this is one of the more encouraging non-two-gate-passing candidates this program has produced: a very high-frequency construction (fires roughly 6-8 times per day on XAU/USD) with full 6/6-year sign consistency and no cross-instrument sign reversal at any horizon on XAU/USD specifically. Effect sizes are small (1-2bp) and have not yet been converted to trade-level/cost-net terms. Flagged as a candidate worth a future realistic-cost check specifically because of its own high frequency — a small, sign-stable, frequent edge is exactly the shape that could plausibly survive costs while producing a smoother monthly P&L than the project's own existing lower-frequency candidates, per the current search motivated by the owner's own monthly-consistency deployment bar.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
