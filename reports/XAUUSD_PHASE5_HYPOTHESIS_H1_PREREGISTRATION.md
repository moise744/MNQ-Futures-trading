# XAU/USD Phase 5 — Hypothesis H1 Pre-Registration: Spread-Spike Reversion

**Track:** XAU/USD. **Phase:** 5 (RESEARCH_RULES.md §4, 0.7, 0.20). **Status:** FROZEN before any result is seen. Written and committed before the test script in this same session is run. Per 0.20, no change to anything below may be made after results are observed — a material change after this point returns the work to Discovery as a new hypothesis or a logged variant (0.19), never a live edit to this document.

## 1. Candidate

Phase 1 candidate **#12** (`reports/XAUUSD_PHASE1_MECHANISM_DISCOVERY.md`), ranked #1 in the Phase 4 prioritized queue (`reports/XAUUSD_PHASE4_PRIORITIZED_RESEARCH_QUEUE.md`).

## 2. Mechanism and named loser (0.6)

When Dukascopy's own quoted bid/ask spread spikes to an unusually wide level relative to its own recent local baseline, that widening reflects a real, feed-specific liquidity contraction at that moment. Price moves that occur on such a bar are more likely to be partly a **liquidity-vacuum artifact** — a forced or urgent liquidity-taking order (a stop-loss trigger, a margin call, a panic market order) transacting into thin, wide-quoted conditions and pushing price further than genuine new information would justify — rather than fully information-driven price discovery. **Named loser**: the forced/urgent liquidity-taker transacting during the spike itself, who does not choose the timing and pays for crossing a wide spread at the worst possible moment. The proposed counterparty profit comes from a **partial reversion** once liquidity normalizes and the artifact-driven portion of the move unwinds.

This mechanism has **no MNQ-track analogue** — the MNQ corpus never had real bid/ask spread data, so this specific liquidity-vacuum-reversion story could never be tested there. It is not inherited from, and does not depend on, any MNQ finding (RESEARCH_RULES.md §1).

## 3. Price construction and data (0.3)

Bid-close-based OHLC (the Dukascopy corpus's primary/first-price-type construction) is used as the reference price throughout — the same construction the corpus's own `close` column already represents; no mid-price or ask-price construction is used, and none is needed since the mechanism itself is stated in terms of the observed bid/ask spread, not a specific side's price level. Cost modeling separately uses each bar's own real `spread` value via `engine/features/xauusd_cost_model.py` — never an assumed constant.

## 4. Sample period (0.3, 0.16) — stated and justified in advance

**2008-01-01 → 2018-12-31**, a sub-range of the already-designed development block (2003-05-05 → 2018-12-31, `reports/XAUUSD_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md`). **2003–2007 is deliberately excluded**: Phase 2's own audit measured a materially higher flat-bar rate in those years (65% in 2003, declining to a stable ~19–22% band only from 2008 onward) — a real, data-grounded reason, not a convenience choice, to treat this specific liquidity-sensitive mechanism's test period as starting where the corpus's own liquidity/quoting behavior stabilizes. The validation block (2019–2022) and the one-shot holdout (2023–2026) are **not touched** by this hypothesis test.

## 5. Signal construction — frozen, no parameter search

1. **Trailing baseline spread**: the median `spread` over the trailing 60 minutes (bars `t-60` to `t-1`), strictly causal — never includes bar `t` itself or any future bar.
2. **Spike event**: bar `t` qualifies if `spread[t] >= 3.0 * trailing_baseline[t]`. `3.0` is a stated, round, pre-chosen multiplier — not fit to this data, not searched over. The first 60 minutes of the sample period are excluded (insufficient baseline history).
3. **Side**: contrarian to the spike bar's own directional move: `side = -sign(close[t] - open[t])`. Bars where `close[t] == open[t]` (no directional move on the spike bar) are dropped — no signal to be contrarian to.
4. **Bet-independence enforcement (0.5's "bets," not raw event count)**: spike events are processed in chronological order; a candidate event is **dropped** if its bar falls within the primary horizon (30 minutes) of an already-accepted event's bar — it is not an independent observation and must not be double-counted. This directly guards against the exact overlapping-bet flaw this project caught once already, on the MNQ track's own Hypothesis H_R.

## 6. Horizons

- **Primary (decision-determining)**: 30 minutes forward from the spike bar's close.
- **Secondary (reported for context and robustness color only — never substituted for the primary in the decision rule)**: 5, 15, and 60 minutes.

## 7. Statistical test

`engine/features/significance.py`'s `block_bootstrap_mean` on the signed markout values at each horizon (via `engine/features/bar_markout.py`, already boundary-verified for this track — `reports/XAUUSD_PHASE3_RESEARCH_ENGINE.md`). Block size = 5 (bets are already non-overlapping by construction per §5.4, so a small block only needs to absorb any residual short-range dependence, not the overlap itself). Two-sided test against a null mean of 0. `n_bootstrap=2000`, `seed=0` (fixed, reproducible).

## 8. Decision rule — frozen, applies exactly as stated regardless of outcome

- **p ≥ 0.05 at the primary (30-minute) horizon → FALSIFIED.** Stop; report as a clean null, honestly, per §6 of RESEARCH_RULES.md.
- **p < 0.05 at the primary horizon, but mean markout does NOT exceed the mean worst-case round-trip spread cost** (entry-bar spread + exit-bar spread, via `xauusd_cost_model.worst_case_fill_price`, on the same event set) **→ Category B** (RESEARCH_RULES.md 0.17): a statistically real signal, not yet shown economically tradable. Reported as "supported, pending further validation" — never as a deployable or profitable finding.
- **p < 0.05 at the primary horizon AND mean markout exceeds the mean worst-case round-trip cost → Category C**: economically tradable at minimum size, cost-net. Still not deployable — Phase 6 (regime conditioning), Phase 7 (execution-method research), and Phase 10 (walk-forward/holdout validation) all remain outstanding before any deployment claim.

No other outcome is possible under this rule; no discretion is reserved for interpreting a borderline result more favorably after the fact.

## 9. Variant-budget logging

Logged as trial `hypothesis_id="XAU_H1_spread_spike_reversion"`, `phase="5"`, in `reports/xauusd_variant_budget_log.jsonl` via `engine/xauusd_variant_budget.py`, against the declared 50-trial XAU/USD budget — at the moment the test is actually run, not deferred.

## 10. What would make this a new hypothesis rather than a variant of this one (0.19)

Changing the multiplier (3.0), the baseline window (60 min), the primary horizon (30 min), or the sample period after seeing results would each be a new, separately-logged variant, not a revision of this document (0.19, 0.20) — none of that is done here; this document is committed as-is before the test script below is executed.
