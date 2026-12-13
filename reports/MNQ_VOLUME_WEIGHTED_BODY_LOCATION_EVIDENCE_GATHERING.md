# MNQ — Volume-Weighted Candle-Body-Location Proxy for Queue Imbalance (Book-Grounded ACTIVE Direction #4)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.3)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC ledger, 0/60 used throughout).
**Script:** `scripts/mnq_volume_weighted_body_location_evidence_gathering.py`

## 1. Motivation and book grounding

Directly implements RESEARCH_RULES.md §25's book-grounded ACTIVE direction #4, the last of the four distilled from `books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_DIRECTIONS.md` (§2 item 4, §3.4). The book's own single cleanest directional predictor (Fig. 7.2, "the worst kept secret of high-frequency traders") is the LOB queue-imbalance ratio `I = V_bid/(V_bid+V_ask)` — genuinely message-level (MBO-tier) data, not reopened here (§3/v21.2 deprioritization stands). This screen tests the closest OHLC+volume-native approximation available: where the close sits within a bar's own high-low range (a continuous analogue of "which side won the bar's own tug-of-war"), on high-volume bars specifically (where a genuine imbalance is more plausibly reflected than on a quiet bar). **Explicitly pre-registered, before running, as a degraded approximation likely to replicate the already-NULL v19.3 rejection-candle screen** (which tested the same underlying wick/body geometry as a discrete category rather than this screen's own continuous, volume-weighted framing) — one focused test, not a large allocation.

## 2. Construction

- `body_location_centered_t = (close_t − low_t)/(high_t − low_t) − 0.5`: positive = close nearer the bar's own high (buy-side-imbalance proxy), negative = close nearer the low (sell-side).
- `vol_ratio_t`: causal trailing ~20-day volume baseline (reused pattern, v21.4).
- Two pre-registered sub-tests: (1) unconditioned (all bars) — the direct benchmark to v19.3's own discrete test; (2) volume-weighted — restricted to the top-tercile-volume subset, the genuinely novel "queue imbalance proxy" framing this direction is named for.
- Block-bootstrap correlation between `body_location_centered` and forward return (5/10/15m), RTH only, dev 2020-2022/validation 2023-2025.

## 3. Results

| Block | Test | 5m r (p) | 10m r (p) | 15m r (p) |
|---|---|---|---|---|
| Dev | (1) Unconditioned | −0.0010 (0.566) | −0.0039 (**0.034**) | −0.0030 (0.133) |
| Dev | (2) Volume-weighted | −0.0037 (0.236) | −0.0079 (**0.017**) | −0.0069 (**0.032**) |
| Val | (1) Unconditioned | +0.0009 (0.619) | −0.0005 (0.799) | +0.0012 (0.533) |
| Val | (2) Volume-weighted | +0.0017 (0.589) | −0.0002 (0.949) | +0.0020 (0.580) |

Development shows a small, real, reversal-leaning effect (close near the bar's own high tends to precede *lower* forward returns) that reaches significance at 10m in both tests and additionally at 15m in the volume-weighted version — but the point estimates are tiny (|r| = 0.004–0.008), among the smallest of any screen this program has produced. **Validation shows no significant cell anywhere, in either test, and the sign is inconsistent** (flips to weakly continuation-leaning at 5m/15m in both tests) — not merely a fade to zero, closer to noise around zero with no preserved directional lean.

## 4. Interpretation

This exactly matches the pre-registered expectation: **it replicates the already-NULL v19.3 rejection-candle screen**, this time via a continuous, volume-weighted framing rather than v19.3's own discrete wick/body-ratio categories. Two structurally different operationalizations of the same underlying geometric idea (which side of a bar's own range the close settled toward) both find, independently, that this signal carries no validation-surviving directional information on MNQ — a mutually-reinforcing pair of nulls, not merely two draws from the same underlying test. This is consistent with, and adds a second independent data point to, this synthesis's own disclosed caveat (§3.4 of `books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_DIRECTIONS.md`): the book's own strongest empirical result (queue imbalance) genuinely depends on message-level depth data that a bar-close-location proxy, however constructed, does not adequately recover.

**Classified NULL.**

## 5. Closing out the four book-grounded directions

This closes the last of the four book-grounded ACTIVE directions added in RESEARCH_RULES.md v22.0. Tally: direction #2 (activity-clustering-ratio, magnitude only) PROMISING/EXPLORATORY — the cleanest, most broadly-robust magnitude finding this program has produced, replicated 6/6 individual years; direction #3 (mean-reversion-vs-trend-acceleration regime split) NULL — the discrimination hypothesis was contradicted in validation, though the underlying v21.6 candidate's own MARGINAL status is untouched; direction #1 (surprise-conditioned extreme-move re-test) MARGINAL — the most partially-encouraging of the three directional tests, preserving sign consistency in the theory-predicted direction across both blocks without clearing significance; direction #4 (this screen) NULL, exactly as pre-registered.

A separate, consolidated synthesis of all four (`reports/MNQ_BOOK_GROUNDED_DIRECTIONS_V22_SYNTHESIS.md`) follows this report, mirroring the v21.7 ACTIVE-mechanism-chapter-synthesis precedent.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
