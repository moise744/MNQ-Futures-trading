# PREREG v23.102: ODM1 (opening first-5-minute momentum) freeze and diligence

**Written 2026-10-11, before running.**

## Frozen rule ODM1 (from v23.101 W1 → 15:59)
- **Signal:** M = 09:34 close ÷ 09:30 open − 1.
- **Filter:** \|M\| above the causal top-tercile cut of \|M\| over the prior 250 sessions.
- **Trade:** follow sign(M); enter at the 09:35 open; exit at the 15:59 close.
- **Costs:** 0.942 bp (era A), 1.5 points (era B).

**Confirmation:** S2 is treated as opened (the v22.503 family printed 2026 results), so ODM1 needs **S1 forward data**. Nothing below changes ODM1.

## Diligence (CFD 2012-19 + MNQ 2020-25)
- **D1 Robustness grid** (144 cells):
  - first window 3 / 5 / 10 / 15 minutes;
  - cut tercile / quartile / quintile;
  - entry delay 0 / 1 / 5 minutes after the window;
  - exit 10:30 / 12:00 / 14:00 / 15:59.

  **Pass:** ≥ 70% of cells net-positive in BOTH eras.
- **D2 Placebos:**
  - random direction on the same days (1,000 runs);
  - the mirror (fade) must lose;
  - later 5-minute windows 09:35-09:39 and 09:40-09:44 (same rule) should be weaker.
- **D3 Overlap and confounds:**
  - the regression net = sign(M) × forward, controlling for the gap sign × forward;
  - the result on days where the first 5 minutes go AGAINST the gap vs WITH it;
  - correlation with the opening-drive rule K1 (v23.96).
- **D4 Path:** MAE/MFE; catastrophe stops 0.5 / 1.0 / 1.5 × the first-5-minute range, and 50 / 100 MNQ points (descriptive).
- **D5 Costs:** era B at 1.5 / 3 / 4.5 points.
- **D6 Money (MNQ era B, 1 micro):** per year; $ per trade and per trading day; win rate; worst trade; max drawdown; monthly distribution; Monte Carlo (10,000 years of whole weeks; backtest and half-edge); capital for p99 DD ≤ 20%.
- **D7 Portfolio:** daily P&L correlation with CAA1 and OER1.

## Decision rule
Fails D1 or D2 → MARGINAL. Passes both → PROMISING / UNRESOLVED (VALIDATION PENDING; mechanism to investigate). Never "validated" without forward data.
