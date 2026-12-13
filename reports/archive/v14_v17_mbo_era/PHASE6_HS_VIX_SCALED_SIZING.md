# MNQ — Phase 6 — Stage 2 Engineering: VIX-Scaled Position Sizing for H_S

**Date:** 2026-08-23
**Status:** Stage 2 engineering exploration (RESEARCH_RULES.md 0.14) on an already-validated strategy — not a new
Stage 1 hypothesis, not logged against the MNQ variant budget (matching this project's own established
precedent for Stage 2 work on an already-validated mechanism). Significance tests run immediately alongside
the point estimate, not as a separate follow-up (a discipline adopted directly from the same-day lesson
learned on Monday-RTH's own version of this exploration, `reports/PHASE6_MONDAY_RTH_VIX_SCALED_SIZING.md`).

---

## 1. Motivation

Direct extension of the just-completed Monday-RTH VIX-scaled-sizing exploration to H_S — the MNQ track's
*other* validated strategy, and a genuinely different application. **Monday-RTH's own stop is effectively
inert (<1% of trades bind it) — position sizing was its only real lever.** H_S's own ATR-stop variant, by
contrast, is **meaningfully binding (14.3%-16.0% of trades stopped, depending on the exact sample window)** —
meaning H_S already has a volatility-adaptive risk control of its own (the stop distance is 2.0×14-day ATR,
which widens and narrows with MNQ's own recent realized volatility). This makes H_S a genuinely different,
informative test case: does a VIX-based sizing overlay still help a strategy that already partially adapts to
volatility through its own stop design?

## 2. Construction

- **Entry/exit/stop logic**: reused verbatim from `scripts/hs_corrected_tradelevel_stats.py`'s own ATR-stop
  construction (the sole viable H_S design per `STRATEGY_DETAILS.md` §5), extended only in date range
  (2020-2024, to match VIX data availability and the Monday-RTH comparison window) — no change to entry
  criteria, the 5-day hold, or the 2.0×ATR(14) stop distance.
- **Volatility forecast and sizing rule**: **identical** to the Monday-RTH trial — Hypothesis XXXX's own
  frozen dev-block regression (intercept=224.32, coefficient=49.21, target_range=224.48 — the exact same
  numbers as the Monday-RTH trial, confirming the identical model was reused, not refit or retuned for this
  new strategy), fed the last available VIX close strictly before each trade's own entry date, producing
  `size_multiplier = clip(target_range / predicted_range, 0.25, 4.0)`.

## 3. Result

**175 H_S trades, 2020-2024** (14.3% stopped). Size multiplier: mean 1.094, range [0.440, 1.383] — a similar,
modest range to Monday-RTH's own (mean 1.084).

| Metric | Original (1x) | VIX-scaled |
|---|---|---|
| Mean net pts/trade | +65.83 | +70.56 |
| Sharpe (per-trade) | 0.1605 | **0.1572** (slightly lower) |
| Total net P&L | +11,520.20pt | +12,347.23pt |
| Max drawdown | −6,376.55pt | **−6,588.65pt** (slightly larger) |
| Win rate | 58.9% | 58.9% (unchanged, by construction) |

**Paired significance tests** (identical methodology to the Monday-RTH trial — a proper paired bootstrap on
the per-trade difference series, plus a custom paired-index Sharpe-difference bootstrap; both `p > 0.4`):

| Test | Point estimate | 95% CI | p-value |
|---|---|---|---|
| Mean P&L improvement | +4.73 pts/trade | [−8.60, +17.67] | 0.484 (not significant) |
| Sharpe-ratio difference | **−0.0035** | [−0.030, +0.022] | 0.790 (not significant) |

## 4. Interpretation — a genuinely different, informative contrast with Monday-RTH

**Unlike Monday-RTH, where VIX-scaled sizing showed a small, non-significant *positive*-leaning point
estimate on both Sharpe and drawdown, H_S shows essentially no directional benefit at all** — Sharpe is
marginally *lower* under VIX-scaled sizing (not significantly, but the sign is the opposite of what was hoped
for), and max drawdown is marginally *larger*, not smaller. Both differences are comfortably within noise
(neither test clears anywhere close to significance).

**A coherent, disclosed-not-established explanation**: H_S's own ATR-based stop is itself already a
volatility-adaptive risk control — when MNQ's own recent realized volatility rises, the stop distance widens
automatically, and vice versa. Overlaying an *additional*, independently-sourced volatility-scaling layer
(VIX-based sizing) on top of a strategy whose own risk per trade already moves with volatility may simply have
less genuine room to add value than it does for Monday-RTH, whose own stop is inert and does not adapt to
volatility in any way. This is a plausible, mechanistically coherent reading — consistent with, though not
independently proven by, Hypothesis BBBBB's own finding that MNQ's own realized-volatility measures (AAAAA's
trailing range) and VIX carry meaningfully overlapping information — but is not established with certainty by
this single exploratory comparison.

**Practical conclusion, combining both strategies' own results**: VIX-conditioned position sizing does **not**
show a statistically significant benefit for either MNQ strategy tested so far — directionally mixed
(marginally positive for Monday-RTH, marginally negative for H_S), and in neither case distinguishable from
noise on the available sample sizes (257 and 175 trades respectively). **Neither strategy's own frozen,
documented design is changed by this exploration.** This Stage 2 engineering thread is closed for now,
honestly, as an explored-but-unconfirmed idea on both of this project's live MNQ strategies — not because the
underlying VIX-volatility-forecast mechanism (Hypotheses XXXX/AAAAA/BBBBB) is doubted, but because translating
a validated *volatility* forecast into a *sizing* edge for an already-existing directional strategy is, on this
evidence, a genuinely harder, less certain step than the raw forecast itself.
