# Edge stack (v23.96): the five weak two-era signals traded together

Pre-registration: `reports/PREREG_EDGE_STACK_V23_96.md`. Script: `scripts/edge_stack.py`. Daily file: `reports/edge_stack_daily.csv`. In-sample upper bound (components chosen on these data); net of costs; 1-minute entry delay.

| Component | Net bp per trade (pooled) | Daily Sharpe | 2013-15 / 16-19 / 20-22 / 23-25 (bp) |
|---|---|---|---|
| K1 opening drive | +1.81 | 0.020 | +0.99 / +2.30 / +2.37 / +1.37 |
| K2 midday breakout | +1.17 | 0.018 | +0.67 / +1.17 / +2.81 / +0.01 |
| K3 extreme-day last hour | +5.06 | 0.033 | +3.62 / +6.06 / +3.36 / +6.68 |
| K4 implied correlation (long) | +4.79 | 0.023 | +1.87 / +3.40 / +3.57 / +10.85 |
| K5 prior-day reversal | +2.77 | 0.022 | −0.38 / +2.39 / +4.03 / +5.73 |
| **Stack (sum, equal units)** | **+6.51 per day** | **0.039** | daily Sharpe 0.021 / 0.043 / 0.038 / 0.050 |

Component correlations: −0.00 to +0.29 (mostly about 0.1).

**On MNQ 2020-25, 1 micro per component (5 micros):**
- about **$29 per trading day**; positive days 46%; positive months 60% of 72;
- worst month **−$5,483**; max drawdown **−$13,484**; total +$43,777;
- by year: +4,145 / +3,920 / +6,521 / −1,144 / +4,157 / +26,178.

**Reading.**
- Stacking does raise consistency (positive in all 4 periods, daily Sharpe about 2x any single signal). But it reaches only 0.039, about a quarter of the 0.15 target.
- The P&L is dominated by large open-to-close moves, so the risk per dollar earned is high.
- 2025 alone contributes 60% of the total.
- For **$10/day** you would hold about 1.7 micros in total (about one third of the stack), which still carries an expected max drawdown of about −$4,500 in-sample. Capital of about $20k+ would be needed to survive it.
- **Not a daily-income strategy for a small account.** And it is an in-sample upper bound: the components were selected on these data.

**Classification:** MARGINAL as a portfolio (consistent sign, too weak and too lumpy). Its value is as a benchmark: any new idea must add meaningfully to this stack.
