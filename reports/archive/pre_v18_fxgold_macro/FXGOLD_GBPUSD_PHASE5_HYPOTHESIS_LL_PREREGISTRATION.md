# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis LL Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7).
**Trial:** 38th of GBP/USD's declared 40-trial variant budget (37/40 used before this trial; 2 remaining after).

---

## 1. Mechanism and motivation — a genuinely fresh hypothesis, NOT a re-specification of EUR/USD-MM

EUR/USD Hypothesis MM (`FXGOLD_EURUSD_PHASE5_HYPOTHESIS_MM_RESULTS.md`) tested CFTC Dealer/Intermediary positioning with a **continuation** (positive) predicted sign, motivated by a mechanical-hedging-flow story — and found **NOT SUPPORTED**, with both gates wrong-signed and internally consistent (dev r=−0.0597 p=0.1220, a genuine near-miss in magnitude; validation r=−0.0914 p=0.3036, same direction, weaker).

**This hypothesis is explicitly NOT a re-opening or re-signing of MM** (RESEARCH_RULES.md 0.7/0.22) — MM remains closed, NOT SUPPORTED, exactly as tested. This is a **freshly, independently pre-registered hypothesis**, tested on a **different pair's own data** (GBP/USD, never before examined for Dealer/Intermediary positioning), with a **contrarian** (negative) predicted sign chosen for a stated, independent reason below — not merely "the opposite of what MM found," which alone would not be an adequate justification.

**Independent mechanism justification for the contrarian sign**: Dealer/Intermediary positioning is officially described by the CFTC as substantially a byproduct of client-facing business — dealers absorb client order flow and manage the resulting inventory risk. A well-established alternative reading of this same participant class (distinct from the passive-continuation story MM was built on) is a **dealer-inventory/gamma-hedging** story: once dealers have absorbed a large one-sided position from clients, their own subsequent hedging activity (laying off risk by trading the underlying) can push price in the direction that *unwinds* their own net exposure — i.e., extreme dealer positioning predicts a **reversal**, not a continuation, the same directional logic already used (and found weak/heterogeneous) for the unrelated Leveraged Money family, but via a genuinely different causal story (mechanical inventory-hedging pressure specific to dealers/market-makers, not informed positioning by leveraged speculators). This is a standard, independently citable market-microstructure story (dealer/market-maker inventory models, e.g. Ho & Stoll-style frameworks), not invented to match MM's own observed sign — MM's own result is disclosed as the *motivation* for testing this construction now, not as evidence for it.

**Data**: `data/cftc_cot/gbpusd_tff_weekly_dealer.csv`, already extracted this session (no new download, RESEARCH_RULES.md 0.11) via the same `scripts/extend_cftc_dealer_corpus.py` used for EUR/USD.

## 2. Construction, fixed in advance

Identical methodology to EUR/USD-MM in every respect **except the predicted sign**:

- **Predictor**: `net_dealer_position` (dealer long − dealer short), 52-week rolling z-score.
- **Publish lag**: 3 days. **Forward window**: 7 days (1-week forward GBP/USD log return).
- **Test**: `block_bootstrap_correlation`, block_size=4, n_bootstrap=5000, seed=0.
- **Predicted sign**: **negative** (contrarian/reversal) — the sign difference from MM is the entire point of this hypothesis, justified independently above, not chosen post hoc to match MM's own observed result without justification.
- **Splits**: dev 2011-01-01 to 2021-12-31 / validation 2022-01-01 to 2024-12-31, matching the established CFTC-family convention exactly. No holdout used (already permanently spent on an unrelated Stage 2 test; this track's own CFTC-positioning family has never used it in the first place).

## 3. Decision rule

**Gate 1**: PASS requires `p < 0.05` AND correctly signed (**negative**). Gate 1 failure means NOT SUPPORTED regardless of Gate 2 (still reported for transparency).

**Gate 2**: PASS requires `p < 0.05` AND correctly signed (negative). Both gates must pass for SUPPORTED.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7). This is GBP/USD's own **second-to-last trial** if the budget is not raised — after this, only 1 trial remains, and every subsequent construction choice must be made with that scarcity in mind.
