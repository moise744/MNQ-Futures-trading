# XAU/USD Phase 5 — Hypothesis H21 Pre-Registration: Weekend-Gap Continuation vs. Reversion

**Track:** XAU/USD. **Phase:** 5 — a genuinely new candidate, motivated directly by this track's own Phase 2 audit finding (the corpus's one verified true weekly gap), not by re-reading any corpus. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Why this candidate, and why now

Phase 2's corpus audit (`reports/XAUUSD_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md` §1.2) established, empirically, that this corpus's only true row-level gap is exactly Friday 23:59 UTC → Sunday 00:00 UTC (Saturday) — a precisely defined, data-grounded weekly event, not an assumption. Every prior hypothesis in this track has used sub-weekly or monthly cadence; **none has yet examined the gap itself** — whether the price change across this specific, verified weekly closure predicts the subsequent week's price behavior. This is directly analogous to the well-documented weekend/holiday-gap literature in equities and FX (gap continuation vs. gap-fill/reversion), tested here fresh for XAU/USD's own specific, audited gap structure.

## 2. Mechanism, named loser, and sign — two-sided by design (0.7's confirmation-bias check), matching H2/H5/H9's honest treatment

Two genuinely competing, a priori plausible stories:

- **(a) Continuation**: the gap reflects genuine information (global developments during the closure) that the market continues to price in through the following week as full participation resumes. **Named loser**: participants who fade the gap without justification.
- **(b) Reversion**: the reopening gap is disproportionately a thin-liquidity overreaction (the first reopening bars, before full weekly liquidity returns) that partially corrects once genuine two-sided liquidity is restored. **Named loser**: participants who chase the gap at the open.

**The test itself determines which, if either, the data supports** — sign not presupposed, exactly as H2's and H5's and H9's own pre-registrations were built.

## 3. Construction — frozen, no parameter search

1. **Gap return**: for each week, `gap_return = close(first bar after the weekly gap) - close(last bar before the weekly gap)` — using the corpus's own audited gap boundary (Friday's final bar to Sunday's first bar).
2. **Continuation return**: `continuation_return = close(5 trading days after the reopen bar) - close(reopen bar)` — the rest of that trading week's own move, measured from the reopen bar.
3. Weeks with a data anomaly (e.g., a holiday-shortened week producing fewer than 5 trading days before the next weekly gap) are excluded — reported as a count, not silently dropped.

## 4. Sample period

**2008-01-01 → 2018-12-31** — the reopen bar itself is a liquidity-sensitive moment (thin initial reopen conditions), same liquidity-conscious restriction as this track's other hypotheses depending on realistic spread/fill conditions at a specific bar.

## 5. Statistical test and decision rule — two-sided (Section 2), same two-gate structure as H2/H5/H9

**Gate 1**: `block_bootstrap_correlation(gap_return, continuation_return)`, block_size=3, n_bootstrap=2000, seed=0, two-sided, H0: r=0. No sign predicted in advance.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = sign(correlation) * sign(gap_return)`, applied to `continuation_return`. Mean tested against mean worst-case round-trip spread cost (reopen-bar and exit-bar spreads, same worst-case inflation as prior hypotheses).

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 p < 0.05, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H21_weekend_gap_continuation"`, phase 5, trial 21 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different continuation horizon, or conditioning the gap by size (small vs. large, analogous to H1/H4/H14's magnitude conditioning) would each be a new, separately-logged variant.
