# MNQ — Independent-Edge Search: Consolidated Synthesis (v22.25–v22.47)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.47)
**Status:** Consolidated synthesis of Discovery-phase work spanning RESEARCH_RULES.md v22.25–v22.47. Not itself a hypothesis test; this document consumes no variant budget. Mirrors the v20.7/v21.7/v22.14/v22.22/v22.31 synthesis precedent.

## 1. What this covers and why it started

After the daily/weekly/monthly P&L simulation of `MNQ_CAA1` (v22.36) showed a genuine, disclosed problem — a modest standalone return (~2.15%/year) on the capital its own risk convention requires — the owner redirected the program's own strategic goal: stop refining that one candidate, and search explicitly for genuinely **independent** additional edges to eventually combine into a diversified portfolio. This document consolidates every screen run under that explicit goal, plus the Stage 2 refinement work done on `MNQ_CAA1` itself along the way.

## 2. Full tally

| # | Screen | Data type | Result |
|---|---|---|---|
| — | Book-grounded chapter closed (leverage effect + full Knowledge-point coverage) | OHLC | 2 PROMISING/EXPLORATORY (magnitude only), 1 MARGINAL, 2 NULL — see `MNQ_BOOK_GROUNDED_DIRECTIONS_V22_SYNTHESIS.md` §5 |
| v22.37 | Pre-FOMC announcement drift (Lucca & Moench) | OHLC | NULL (power-limited, ~24 obs/block, sign flips) |
| v22.38 | XAU/USD replication of MNQ_CAA1's own hypothesis | OHLC+volume (XAU) | NULL (does not replicate on a different instrument) |
| v22.41 | VIX9D/VIX term-structure CHANGE (velocity) | OHLC+options | NULL |
| v22.42 | CFTC Dealer/Intermediary COT positioning | OHLC+options | NULL (decisive, correlations ≈0) |
| v22.43 | Weekend gap (Fri close→Mon open) vs. weekday gap | OHLC | NULL for weekend specifically; sharpened the existing weekday gap-fill MARGINAL |
| v22.44 | MNQ relative strength vs. S&P 500 | OHLC (cross-index) | NULL (dev shows nothing) |
| v22.45 | ATR-based adaptive stop for `MNQ_CAA1` | OHLC (Stage 2) | No improvement over the existing fixed stop |
| v22.46 | CPI/NFP release-day gap conditioning | OHLC | MARGINAL (strongest single dev effect in the gap-fill family, doesn't replicate) |
| v22.47 | Point of Control (POC) crossing | OHLC+volume | NULL (first volume-weighted, non-extreme level tested) |

**Eleven screens, one Stage 2 refinement. Zero produced a validated, combinable directional edge.** One (the leverage effect, closed in the book-grounded chapter) produced a decisive, fully-replicated *magnitude* confirmation — genuine, valuable knowledge, but explicitly not itself a signed-return-generating strategy.

## 3. What this search has actually established

- **The recurring "real development effect, fails validation" shape continues to appear** regardless of data type (OHLC, OHLC+options, OHLC+volume, cross-index, cross-instrument) — CPI/NFP gaps (v22.46) is the cleanest recent instance: the largest single development effect size in the entire gap-fill family, and it still does not replicate.
- **Two screens were decisive, well-powered nulls with no development signal at all to be skeptical about** (COT Dealer positioning, relative strength vs. SPX) — these are the more informative kind of null, ruling things out rather than leaving open questions.
- **The XAU/USD replication (v22.38) is a genuinely important negative result**: the same mechanism that works on MNQ does not transfer to gold, and if anything hints at the opposite direction — reinforcing that `MNQ_CAA1`'s own edge is specific to MNQ's own market structure, not a generic price-behavior phenomenon.
- **The ATR-based stop test (v22.45) closed out the most natural remaining Stage 2 refinement** on `MNQ_CAA1` — the existing fixed catastrophic stop remains the best-tested design.

## 4. Honest assessment: readily-available data sources for this specific goal are now largely exhausted

Combined with the pre-existing OHLC+MBO/options chapter (v20.x, 9 screens) and the book-grounded chapter (v22.0–v22.24, 5 screens), this program has now tested:
- Every major options/volatility-surface series owned (GEX, DIX, VIX-futures positioning, VIX9D level and velocity) — all NULL/REJECTED for direction.
- All three CFTC COT participant categories for NQ E-mini (Asset Manager, Leveraged Fund, Dealer) — all NULL.
- Every calendar/scheduled-event angle attempted (FOMC, CPI, NFP, day-of-week, turn-of-month, weekend gaps) — all NULL or MARGINAL-non-replicating.
- A cross-index relative-value construction (MNQ vs. SPX) — NULL.
- A cross-instrument replication (MNQ's own best mechanism, tested fresh on XAU/USD) — NULL.
- Every remaining book-grounded theoretical direction — closed.
- A structurally novel, non-price-extreme reference level (Point of Control) — NULL.

## 5. Recommendation (not a decision)

Given the density of genuinely fresh, well-motivated ideas has thinned substantially, four reasonable paths stand, not decided here: (a) continue generating individual screens at a slower, more selective pace, prioritizing genuinely orthogonal constructions over incremental variants; (b) resume the XAU/USD track's own independent research order (Part I §25) from scratch — not replicating MNQ ideas, but developing fresh XAU/USD-native candidates the way `MNQ_CAA1` itself was developed, which failed once (v22.38) as a direct replication attempt but was never tried as its own from-scratch discovery process; (c) revisit whether new data acquisition (e.g., extending the MBO corpus, if Databento access ever becomes available) would open a genuinely different search space rather than continuing to work the same OHLC+volume+options data already exhausted; (d) accept the current state — one validated candidate (`MNQ_CAA1`, PROMISING/EXPLORATORY) and one decisively-confirmed magnitude finding (the leverage effect) — as this cycle's own honest deliverable, and shift focus to operational readiness (broker cost verification, live-data parity, paper trading) rather than continued Discovery-phase search.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — consolidation document, not a hypothesis test.
