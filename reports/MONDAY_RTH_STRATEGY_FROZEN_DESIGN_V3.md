# Monday-RTH Minimal Strategy — Frozen Design V3 (fixed-point account-risk stop, written before any result is computed)

**Status**: frozen. V2 established that a conventional volatility-multiple stop cannot be made to bind for this
edge without unprincipled multiplier-tuning (`MONDAY_RTH_STRATEGY_V2_RESULTS.md` §3), and explicitly proposed
the only remaining legitimate alternative: a **fixed-point stop chosen for account-risk reasons, not
market-structure reasons**. This document freezes exactly one such design, chosen by a stated, pre-specified
convention, not by searching for a number that improves the backtest.

## The convention, stated before any result is seen

**Stop distance = 2.0 × the edge's own already-known dev-block mean** (25.8171pt, from
`MONDAY_RTH_STRATEGY_BACKTEST_RESULTS.md` §2 / Hypothesis UU — a number already computed and published *before*
this design, not derived by looking at what this specific stop choice produces). Stop level =
`entry_price − 51.63pt`.

**Why this number and not another**: a stated "risk no more than N× what you expect to make" convention is a
standard, generic risk/reward framing independent of this instrument or this backtest — 2:1 (risk twice the
expected edge to capture it) is a common, unremarkable heuristic, not tuned to MNQ or to this pattern. It is
explicitly **not** derived from the edge's own outcome dispersion (avoiding V1's circularity concern) and
**not** searched across candidate multiples for whichever produces the best result (avoiding V2's temptation).
It is picked once, stated, and run.

## Everything else — unchanged from V1/V2

Signal (every Monday), entry (long at RTH open, unconditional), exit (RTH close if not stopped, no profit
target), max hold (same session only), cost model (LOW/MEDIUM/HIGH, MEDIUM primary), sample (every Monday
2020–2024, 2025 holdout untouched) — all identical, reused, not re-derived.

## What this is and is not

Still descriptive strategy-assembly work, still no new statistical evidence for the underlying raw effect, still
no deployment claim. If this version also fails to produce a materially different or better-risk-managed result,
**that will be reported as such** — this is explicitly the last stop-design variant attempted this pass,
regardless of outcome, to avoid exactly the iterative multi-variant search RESEARCH_RULES.md 0.19 and the owner's own
instruction both warn against.
