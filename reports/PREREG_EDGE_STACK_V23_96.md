# PREREG v23.96: Stacking the weak two-era signals (owner objective: steady daily income)

**Written 2026-10-11, before running.**

**Question:** individually our consistent signals are far too weak for daily income (daily Sharpe 0.02-0.05 against the 0.15+ target, v23.85). Does trading all of them together, one unit each, reach a useful daily Sharpe? The fundamental law of active management says independent weak signals add up roughly as the square root of their number.

**Honest selection note:** every component was chosen because it was already reported positive in all four sub-periods, on these same 2012-2025 data. The stack result is therefore an **in-sample upper bound**, not evidence of a future edge. Confirmation can only come from forward data (S1).

## Components (fixed now; one unit each; entry at the next bar's open after the signal bar; net of costs)
| ID | Rule | Source |
|---|---|---|
| K1 | Opening drive: sign of 09:30 → 09:59; enter 10:00 open; exit 15:59 | v23.94 rule 4 |
| K2 | Midday range breakout: first close beyond the 11:30-13:29 range (13:30-15:00); exit 15:59 | v23.94 rule 11 |
| K3 | Extreme-day last hour (EDLH): \|open → 15:00\| / its prior 20-day mean above the causal 90th percentile (prior 250 days) → trade in the day's direction; enter 15:01 open; exit 15:59 | v23.65 (here with a 1-minute delay) |
| K4 | Implied correlation (ICOR): COR3M z (prior 250 days; first known 16:15 ET of its date) above the causal top-tercile cut (prior 250 sessions) → long, 09:31 open → 15:59 | v23.80 (long side) |
| K5 | Prior-day reversal: prior RTH open → close return in the causal top tercile (prior 250 sessions) → short today; bottom tercile → long; 09:31 open → 15:59 | v23.61 causal version |

**Costs:** era A (2012-19 CFD) 0.942 bp; era B (MNQ 2020-25) 1.5 points per trade.

## Readout (descriptive feasibility; no pass/fail on edge existence)
- Each component: mean net bp per trade and daily Sharpe, by sub-period.
- Pairwise correlations of the components' daily P&L.
- **The stack:** daily P&L = sum of the components' net bp, 0 on days with no trade.
  - Daily Sharpe by sub-period and pooled.
  - Share of positive days and months.
  - On MNQ (era B): average $ per day at 1 micro per component, worst month, max drawdown.
- **Target check:** does the stack's daily Sharpe reach 0.10 (useful) or 0.15 (the prop/income target) **in all four sub-periods**?

**No weights are fitted** (equal units only), and no component is added or dropped after seeing results.
