# XAU/USD Phase 7 — H47 Execution Layer Results: Tight Stops Hurt, a Wide Stop Gives a Small Edge

**Result: a wide (2.0x realized-vol) stop gives a small Sharpe improvement over no stop at all; tighter stops
(1.0x, 1.5x) both make the result worse.** Executed exactly as pre-registered in
`reports/XAUUSD_PHASE7_HYPOTHESIS_H47_STOP_LOSS_DESIGN.md`. Script: `scripts/xauusd_phase7_h47_stop_loss.py`.

## 1. Result

Full 2008-2022 combined period, fixed threshold `|breakeven_change| ≥ 0.0300`, n=1,155 qualifying days
(daily OHLC used as an intraday-extremes proxy — the day's own low/high checked against a stop level derived
from `entry_close ± multiple × trailing-20d realized vol`):

| Design | Mean return | p-value | Sharpe | % days stopped out |
|---|---|---|---|---|
| **No stop (baseline)** | +2.4071 | 0.0000 | **+0.1424** | — |
| 1.0x realized-vol stop | +1.8676 | 0.0000 | +0.1213 | 33.5% |
| 1.5x realized-vol stop | +2.0899 | 0.0000 | +0.1282 | 18.0% |
| **2.0x realized-vol stop** | +2.4322 | 0.0000 | **+0.1469** | 9.1% |

## 2. Interpretation

The pattern is consistent, not noisy: Sharpe monotonically improves as the stop widens from 1.0x → 1.5x →
2.0x, converging toward (and marginally exceeding) the no-stop baseline. Tighter stops trigger far more often
(33.5% of days at 1.0x) and evidently cut off trades before the genuine, front-loaded move (confirmed by the
holding-period result) has time to play out — a whipsaw cost that exceeds whatever tail-risk protection the
tight stop provides. The 2.0x stop, triggering on only 9.1% of days, mostly avoids interfering with normal
trades while still capping the worst outliers, producing a small net improvement.

**This directly parallels the MNQ track's own H_S stop-design finding this session**: a naive/tight stop was
found net-negative, while a wider, mechanism-appropriate stop was the only viable design. The same lesson
recurs here on an entirely different instrument and mechanism — do not tighten a stop below what the
underlying signal's own volatility implies merely for the comfort of a smaller loss; it costs more in
prematurely-cut winners than it saves in avoided losses, for a fast-resolving, front-loaded effect like this
one.

## 3. Disposition

**A wide (≥2.0x realized-vol) stop is a legitimate, mildly beneficial addition to this candidate's execution
design** — not required (the improvement is small, +0.1424 → +0.1469 Sharpe), but a reasonable, low-cost risk
control for eventual deployment given it barely interferes with the underlying signal. Tighter stops are
actively counterproductive and should not be used. This uses the daily OHLC bar's own low/high as a proxy for
intraday extremes, not a precise minute-by-minute fill simulation — disclosed in the pre-registration as an
approximation, consistent with RESEARCH_RULES.md 0.4.

## 4. Variant budget

Not logged against the variant budget — Stage 2 execution-structure diagnostic on an already-validated
candidate, matching the H_S, holding-period, and vol-scaling precedents.
