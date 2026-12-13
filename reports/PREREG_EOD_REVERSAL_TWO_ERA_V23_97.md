# PREREG v23.97: End-of-day pressure → next-day reversal, two-era

**Written 2026-10-11, before running.** New to this project (no prior test in the Null Ledger or the revision logs).

**Source and mechanism:**
- Baltussen, Da and Soebhag, "End-of-Day Reversal" (EFMA 2024), working paper.
- **Mechanism:** last-half-hour price pressure from options-hedging and leveraged-ETF rebalancing flows is temporary and reverts the next day.
- Related: Baltussen, Da, Lammers and Martens (JFE 2021) report futures intraday momentum into the close that "reverts over the next days".
- **Staleness flag:** published 2021-2024, so the effect may already be priced.

## Signal and outcomes
- **E** = the last-half-hour return, close 15:29 → close 15:59 (bp).
- **Control** = the rest-of-day return, open 09:30 → close 15:29.

**Outcomes (next session):**
- **R1:** the overnight gap, prior 15:59 close → next 09:30 open. Descriptive only: it can't be traded intraday.
- **R2:** next session, first half hour: 09:31 open → 09:59 close.
- **R3:** next session, full RTH: 09:31 open → 15:59 close.

**Prediction:** rho(E, outcome) < 0 (reversal).

## Data and costs
- Era A: USATECH CFD 2012-2019.
- Era B: MNQ 2020-2025.
- Consecutive trading sessions only (the next session in the same file sequence).
- Sub-periods: 2012-15, 2016-19, 2020-22, 2023-25.
- Costs: 0.942 bp (era A); 1.5 MNQ points (era B).

## Pass criteria
- **R2 and R3 (Holm across the 2):** Spearman rho < 0 in all 4 sub-periods, and Holm-adjusted one-sided p < .05.
- **Incremental check:** the E coefficient stays negative (HAC p < .10) in a regression of the outcome on E plus the control.
- **Trade check:** fade next-day when E is in the causal top/bottom tercile (cut-offs from the prior 250 sessions). It must be net > 0 in all 4 sub-periods.
- **Falsification:** the placebo signal E' = the 14:59 → 15:29 half hour (not the closing window) should be weaker. If E' is as strong, the effect is not end-of-day specific.

**No rescue:** no other windows or thresholds are tried after the results.
