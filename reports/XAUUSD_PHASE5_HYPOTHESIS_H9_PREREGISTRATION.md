# XAU/USD Phase 5 — Hypothesis H9 Pre-Registration: Turn-of-Month / Quarter-End Return Effect

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate

Phase 1 candidate **#17** (month/quarter-end rebalancing), ranked #9 in the Phase 4 queue — fully data-ready, no new acquisition.

## 2. Mechanism, named loser, and sign (0.6, 0.7) — two-sided by design, direction not assumed from equity literature

Passive index/portfolio rebalancing and calendar-driven institutional flows (fund rebalancing to target weights, commodity-index roll/rebalancing schedules, payroll-linked equity flows in the broader "turn-of-month" literature) concentrate around month-end and quarter-end. **Named loser**: the passive rebalancer, trading at a predictable calendar time for structural/mandate reasons rather than a price view, whom an informed counterparty can trade ahead of or against.

**This test is deliberately two-sided.** The turn-of-month effect is well-documented for **equities** (Lakonishok & Smidt 1988 and a substantial following literature, typically finding *positive* abnormal returns around the turn of the month) — but that literature's specific mechanism (payroll-cycle-linked equity purchases, 401(k)-style flows) does not straightforwardly transfer to gold, which is not a typical target of payroll-cycle retail equity flows. Per RESEARCH_RULES.md §1/0.12, an equity-market finding is at most a *reasonable hypothesis* for gold, never inherited evidence — this pre-registration does **not** assume gold's turn-of-month effect, if any, has the same sign as equities' well-documented one.

## 3. Construction — frozen, a standard literature convention, not fit to this data

**Turn-of-month (TOM) window**: the last trading day of a calendar month through the first three trading days of the following month (Lakonishok & Smidt's own definition) — a citable, standard convention chosen specifically to avoid the appearance of a window fitted to this data. All other days are non-TOM. Quarter-end months (March, June, September, December) are automatically included in the TOM windows that already cover every month-end — no separate quarter-specific test is run (keeping this a single, disciplined test rather than two, per 0.19's variant-proliferation caution).

`daily_return[t] = gold_close[t] - gold_close[t-1]` (bid-close-based daily returns), computed via `engine/features/xauusd_sessions.py`'s calendar utilities (`is_month_end`, extended here to the TOM window definition above).

## 4. Sample period

**2008-01-01 → 2018-12-31** — a daily-granularity mechanism, same liquidity-conscious restriction as this track's other daily/sub-monthly hypotheses (H1, H4, H7, H8); monthly-cadence macro hypotheses (H3, H5, H6) used the full range instead — a consistent, stated rule (daily-or-finer → 2008+; monthly-or-coarser → full range), not an ad hoc choice per hypothesis.

## 5. Statistical test and decision rule

**Gate 1**: `block_bootstrap_difference(TOM_returns, non_TOM_returns, block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0)` — two-sided, H0: mean(TOM) = mean(non-TOM). **No sign requirement** (Section 2's honest two-sided framing) — the finding's sign, whichever it is, is reported in full.

**Gate 2** (only if Gate 1 passes): `signed_TOM_return = sign(point_estimate) * TOM_returns` (the mechanically implied rule: trade in whichever direction TOM days actually outperformed/underperformed). Mean tested against mean worst-case round-trip spread cost on TOM days specifically (their own entry/exit-day spread, same worst-case inflation as prior hypotheses, 1-day hold).

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 p < 0.05, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H9_turn_of_month"`, phase 5, trial 9 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different TOM window definition (e.g., last 2 days + first 5), a quarter-end-only subset test, or a different sample period would each be a new, separately-logged variant.
