# Portfolio Analysis: H_S and Monday-RTH Are Genuinely Uncorrelated — A Real Diversification Benefit

**Not a new hypothesis test.** Stage 2/3 portfolio-construction diagnostic (RESEARCH_RULES.md 0.14), directly responsive
to this project's own explicitly-stated preference for "independent/complementary (not highly correlated)
strategies" (RESEARCH_RULES.md v17.4 revision-log entry). Budget-free — uses only already-collected monthly P&L from
each strategy's own `monthly_performance.csv`, no new backtest logic. Prompted by now having two live
`strategies/` entries on the MNQ track for the first time, making this question askable for the first time.

## 1. Result

Monthly P&L compared over the 48-month period where both strategies have data (2020-01 through 2023-12 — H_S's
own tested window; Monday-RTH's own longer 2020-2025 record is not fully used here since H_S has no data past
2023). H_S uses its only viable design (ATR stop); both strategies compared at 1 contract, no netting or
leverage assumed.

| Metric | H_S alone | Monday-RTH alone | **Combined portfolio** |
|---|---|---|---|
| Total P&L (48 months) | $17,544.13 | $9,582.09 | **$27,126.22** |
| Mean monthly P&L | $365.50 | $199.63 | **$565.13** |
| Profitable months | 60.4% | 70.8% | 66.7% |
| Worst single month | −$2,742.31 | −$955.00 | **−$2,806.91** |
| Monthly std. deviation | $1,549.51 | $577.41 | $1,609.75 |
| Mean/std ratio (monthly consistency) | 0.2359 | 0.3457 | **0.3511** |

**Monthly P&L correlation between the two strategies: r = −0.0800 (p = 0.589, n = 48) — statistically
indistinguishable from zero.** The two mechanisms (a 5-day mean-reversion signal vs. a weekly intraday
directional-drift signal) are genuinely independent in practice, not just in their underlying story.

## 2. Interpretation

**The combined portfolio's risk-adjusted monthly consistency (0.3511) is better than either strategy achieves
alone** (H_S: 0.2359, Monday-RTH: 0.3457) — exactly the outcome expected from combining two genuinely
uncorrelated, individually-positive-expectancy return streams, and a direct, quantified confirmation that these
two strategies are complementary rather than redundant. **The combined worst month (−$2,806.91) is barely worse
than H_S's own worst month alone (−$2,742.31)** — a real, practical sign that the two strategies' bad months
rarely coincide; if they were meaningfully correlated, the combined worst month would be materially worse than
either individual worst month (approaching the sum, −$3,697.31, in the limiting fully-correlated case).

**Why this makes mechanistic sense, not just statistical sense**: H_S is a multi-day mean-reversion signal that
can trigger on any day of the week and holds for 5 trading days; Monday-RTH is a single, once-per-week,
same-day directional signal specific to Monday's own RTH session. Their entry conditions, holding periods, and
underlying theses (reversion to value vs. session-open momentum) share no obvious common driver.

## 2a. An important nuance, checked to prevent a plausible misreading

**"Uncorrelated" does not mean "rarely holding positions at the same time" — it is the opposite, and worth
stating explicitly so the finding above isn't misread.** Checked directly: H_S's 5-trading-day holding window
contains at least one Monday-RTH trade date on **139 of 142 H_S trades (97.9%)** — the two strategies are
simultaneously in the market almost every single time either one has an open position, simply because H_S's
own holding period (5 trading days) is wide enough to span at least one Monday nearly always. **The
diversification benefit found above is real precisely despite this near-universal time overlap, not because
the strategies avoid being in the market together** — their P&L outcomes on days they're both active simply
don't move together (§1's r≈0 finding), which is a stronger, more genuine form of diversification than one that
merely relies on the two strategies rarely both holding a position at once. A margin/capital plan for running
both simultaneously should assume **both strategies' own worst-case single-trade losses are live risks at
essentially any given time**, not events that can be assumed to occur on separate, non-overlapping days — the
protection here comes from outcome independence, not exposure timing.

## 3. What this does and does not establish

**Does**: give a real, quantified answer to "are these two strategies actually diversifying, or secretly
correlated" — genuinely diversifying, not secretly correlated. Directly useful for anyone considering trading
both simultaneously.

**Does not**: constitute a formal joint validation of a "combined portfolio strategy" as a new tradable object
(no new Phase 5 hypothesis, no new pre-registration, no variant-budget trial — correctly, since this is a
descriptive analysis of two already-separately-validated strategies' own joint behavior, not a new signal).

**A reasonable, deliberately conservative starting point for combined capital**, given §2a's finding that both
strategies are almost always simultaneously exposed: **simply add each strategy's own individually-computed
capital requirement** — H_S's own ≈$60,000 (§6 of its own `STRATEGY_DETAILS.md`) plus Monday-RTH's own
≈$58,350 (§5 of its own `STRATEGY_DETAILS.md`), **≈$118,350 combined**, rather than assuming any netting
benefit from non-overlapping exposure. This is deliberately conservative, not a precise optimum — a genuine
joint position-sizing exercise (e.g., sizing each leg down using a shared, correlation-aware risk budget across
a single larger capital pool) could plausibly support both strategies on less than the simple sum, given their
near-zero P&L correlation — but that is a real, more involved risk-modeling exercise, not undertaken here.
The simple-sum figure is offered as a safe, easy-to-reason-about default, not a claim that it is capital-optimal.

## 4. Disposition

Diagnostic, exploratory Stage 2/3 work (RESEARCH_RULES.md 0.20), not logged against the variant budget. A genuinely
positive, decision-relevant finding for anyone evaluating whether to run both `strategies/` entries together —
worth flagging prominently in both strategies' own documentation.
