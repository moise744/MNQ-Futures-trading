# XAU/USD Phase 5 — Hypothesis H3 Pre-Registration: 12-Month Time-Series Momentum

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen, per the same discipline as H1/H2. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate

Phase 1 candidate **#13** (multi-week/multi-month momentum), ranked #3 in the Phase 4 prioritized queue — the candidate that most directly exploits this track's structural advantage over the MNQ track: a ~23-year history spanning multiple full secular regimes, empirically confirmed in Phase 2's own annual return table (`reports/XAUUSD_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md` §1.5).

## 2. Mechanism and named loser (0.6)

**Time-series momentum**: an asset's own trailing return predicts the sign of its subsequent return. This is one of the most extensively documented cross-asset findings in the empirical finance literature (Moskowitz, Ooi & Pedersen 2012 and a large following body of work, spanning commodities, equities, currencies, and bonds over multi-decade samples) — **not a folklore claim subject to the same staleness suspicion as, e.g., day-of-week or seasonal effects (0.7)**, but a mechanism with a specific, well-articulated causal story: slow-reacting fundamental holders and hedgers under-react to new trend-relevant information, and systematic trend-following capital (CTAs, momentum funds) extends an initial move as it gets confirmed, until the trend eventually exhausts. **Named loser**: under-reacting fundamental/hedging participants who are slow to reprice, on the other side of the trend as momentum capital extends it.

**This is, however, a fresh XAU/USD-specific test, not inherited evidence.** The general TSM literature's cross-asset results are, at most, a *reasonable hypothesis* for gold specifically (RESEARCH_RULES.md 0.6/0.12) — gold's own momentum behavior must be measured on gold's own data. This is also explicitly distinct from the MNQ track's own short-horizon, own-price-action momentum nulls (multiple MNQ candidates tested intraday/multi-day continuation and found nothing) — a 12-month/1-month TSM design operates on a completely different timescale and was never testable on MNQ's 6-year corpus in the first place.

## 3. Design choice, stated explicitly to avoid parameter mining (0.5, 0.19)

**Lookback = 12 months, holding = 1 month** — the literature's own canonical, most-cited convention (Moskowitz-Ooi-Pedersen's headline specification), chosen specifically *because* it is the standard convention and not a value tuned to this data. No other lookback/holding combination is tested in this pre-registration; testing additional combinations later would each be a new, separately-logged variant (0.19), not a free search conducted now.

## 4. Price construction and data (0.3)

Bid-close-based OHLC. Monthly returns computed from calendar-month-end closes on the M1 corpus (no separate monthly-data pull — resampled from the canonical corpus per 0.3).

## 5. Sample period — deliberately the FULL development block, a different choice from H1/H2, justified

**2003-05-05 → 2018-12-31 (the entire development block, unlike H1/H2's 2008+ restriction).** This is a considered, mechanism-specific choice, not an inconsistency: H1 and H2 were liquidity-sensitive, minute-resolution mechanisms, for which Phase 2's measured 2003–2007 flat-bar elevation was a genuine reason for caution. A 12-month/1-month momentum signal is not sensitive to minute-level quoting behavior in the same way, and 2003–2007 is precisely the period covering the clearest, most textbook secular gold bull market in the sample — excluding it would discard the single regime where trend-following is most expected to have worked, for no good reason specific to this mechanism. This is the exact "match the sample period to the mechanism" principle RESEARCH_RULES.md 0.3 requires, applied to a case where the answer differs from H1/H2's.

## 6. Test construction — frozen, no parameter search

1. Resample the canonical M1 corpus to calendar-month-end closes.
2. For each month-end `t` (starting from the 13th available month, once a full 12-month lookback exists): `lookback_return[t] = close[t] - close[t-12]`.
3. `holding_return[t] = close[t+1] - close[t]` (the next calendar month's return — non-overlapping across observations, since each specific month is used as exactly one observation's holding return).
4. Pairs `(lookback_return[t], holding_return[t])` across all valid `t` form the test sample. `t` runs monthly, so these overlap in their *lookback* windows (expected and fine — lookback windows are inputs, not labels) but **not** in their *holding* windows (the actual return being predicted), avoiding the overlapping-label problem RESEARCH_RULES.md 0.5 requires handling explicitly.

## 7. Statistical test — same two-gate structure as H1/H2, for comparability across this track's reports

**Gate 1 (statistical, decision-determining)**: `block_bootstrap_correlation` between `lookback_return` and `holding_return`, block_size=3 (monthly data — a small block to absorb any residual quarter-scale serial correlation, not the primary source of dependence since holding windows don't overlap), n_bootstrap=2000, seed=0, two-sided, H0: correlation = 0.

**Gate 2 (economic, only evaluated if Gate 1 passes)**: implied rule `trade_side = sign(correlation) * sign(lookback_return[t])`, applied to `holding_return[t]`. Mean of `trade_side * holding_return` tested for cost-net survival against the mean worst-case round-trip spread cost (entry = month-end `t` bar's spread, exit = month-end `t+1` bar's spread, same worst-case inflation factor as H1/H2: best-case × (1 + 1.0)).

## 8. Decision rule — frozen, applies exactly as stated regardless of outcome

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean ≤ mean worst-case round-trip cost → Category B.**
- **Gate 1 p < 0.05, Gate 2 mean > mean worst-case round-trip cost → Category C.**

The correlation's sign is reported in full regardless of outcome (positive = momentum/continuation, the literature's own expected sign; negative would be an unexpected mean-reversion finding, reported honestly either way per 0.7's confirmation-bias check).

## 9. Variant-budget logging

`hypothesis_id="XAU_H3_12m1m_time_series_momentum"`, phase 5, trial 3 of the declared 50.

## 10. What would make this a new hypothesis rather than a variant of this one (0.19)

A different lookback/holding combination, a different sample period, or a different rebalancing cadence (e.g., weekly instead of monthly) would each be a new, separately-logged variant — none of that is explored here.
