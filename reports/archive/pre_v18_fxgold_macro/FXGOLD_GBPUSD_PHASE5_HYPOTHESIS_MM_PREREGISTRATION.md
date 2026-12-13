# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis MM Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7).
**Trial:** 39th of GBP/USD's declared 40-trial variant budget (38/40 used before this trial; **1 remaining after — the very last trial for this pair unless the owner authorizes raising the ceiling**).
**Note on ledger home**: this is a genuinely **cross-pair** construction (uses both EUR/USD and GBP/USD data jointly) — logged to GBP/USD's own ledger since it retains more remaining budget than EUR/USD (1 remaining) at the time of this pre-registration, matching this track's own established practice of choosing a "home" ledger for constructions that don't belong exclusively to one pair (e.g. the cross-pair pooled meta-analyses, logged to USD/JPY's ledger by disclosed convention). This is NOT a pooled meta-analysis of two already-separate results (unlike T/DD/JJ/LL/NN) — it is a single, standalone, genuinely new raw-edge test on the *relationship between* the two pairs, never tested in this form before.

---

## 1. Mechanism and motivation — a genuinely new mechanism CLASS for this track

Every hypothesis tested on this track so far has been a **single pair vs. an external or within-pair predictor** (a macro series, VIX, oil, positioning data, a calendar effect, the pair's own lagged return). **This hypothesis is structurally different: a cross-pair relative-value / statistical-arbitrage construction**, testing the relationship *between* EUR/USD and GBP/USD directly — a mechanism class never yet tested on this track.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: EUR/USD and GBP/USD are both USD-quoted pairs that share a large common factor (broad dollar strength/weakness) while also carrying their own idiosyncratic EUR- or GBP-specific drivers. When one currency's own idiosyncratic factor causes it to diverge unusually far from the other over a short window — a temporary, event-driven, or liquidity-driven dislocation rather than a genuine, lasting change in relative fundamentals — participants who chase the diverging leg (momentum-following flow, stop-loss cascades, or simple inattention to the relative-value anomaly) are the structural losers once the dislocation reverts, a well-established mechanism in the classic pairs-trading/statistical-arbitrage literature (e.g. Gatev, Goetzmann & Rouwenhorst 2006, applied here to FX rather than equities). This is a genuinely different, independently citable mechanism from every within-pair momentum or macro-predictor construction already tested.

**Data**: EUR/USD and GBP/USD 1-minute Dukascopy corpora, both already owned — no new data needed (RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Relative performance**: `rel_ret[t]` = 20-trading-day rolling sum of (EUR/USD daily log return − GBP/USD daily log return) — a rolling window capturing sustained, not single-day, relative divergence, matching the general spirit (though not the identical parameters) of the already-established rolling-z-score convention used for the CFTC-positioning family.
- **Z-score**: `rel_ret[t]` standardized via its own 252-trading-day (approximately 1-year) rolling mean and standard deviation, computed causally (no lookahead).
- **Predictor**: the z-scored relative-performance measure as of day t.
- **Target**: the **forward** 20-trading-day relative return, `fwd_rel_ret[t]` = (EUR/USD 20-day forward log return) − (GBP/USD 20-day forward log return) — does an extreme divergence *reverse* over the following month?
- **Test**: `block_bootstrap_correlation` (block_size=5, matching this track's own convention for overlapping-window constructions elsewhere), n_bootstrap=5000, seed=0.
- **Predicted sign**: **negative** (mean reversion — an unusually large positive divergence, EUR outperforming GBP, predicts EUR *underperforming* GBP over the following month, and vice versa).
- **Splits**: this track's own standard dev (2008-01-01 to 2021-12-31) / validation (2022-01-01 to 2024-12-31) two-gate design. No holdout used — this track's own one-shot holdout has already been permanently spent on an unrelated Stage 2 test.

## 3. Decision rule

**Gate 1**: PASS requires `p < 0.05` AND correctly signed (negative). Gate 1 failure means NOT SUPPORTED regardless of Gate 2 (still reported for transparency).

**Gate 2**: PASS requires `p < 0.05` AND correctly signed (negative). Both gates must pass for SUPPORTED.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7). The lookback window (20 days), z-score window (252 days), forward window (20 days), test method, predicted sign, and split boundaries are all frozen as of this document. This is the last trial for GBP/USD absent an owner-authorized budget raise — no follow-up variant of this same construction will be tested this session regardless of outcome.
