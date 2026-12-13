# PREREG v23.112: Nasdaq vs S&P relative opening momentum (pair trade)

**Written 2026-10-12, before running.**

**Idea:** ODM1 works on the Nasdaq-100 but not the S&P 500 (v23.106). If Nasdaq-specific opening flow persists, the Nasdaq's opening outperformance (or underperformance) vs the S&P should continue through the session. A pair trade (long one, short the other) removes most of the market risk.

## Data and periods
- MNQ 1-minute (2020-2025 discovery; halves 2020-22 / 2023-25).
- Dukascopy USA500IDXUSD CFD 1-minute (broker quotes; S&P leg).
- **Sealed one-shot:** 2026 Jan-May (MNQ `new` + USA500 2026), used once for the frozen rule only. Untouched by this family (the v23.106 2026 S&P check was a different, single-leg rule).
- **No 2012-19 S&P intraday data is owned**, so this is a one-era discovery (disclosed weakness).

## Signal and trade
- **Signal:** R = MNQ return (09:30 open → 09:34 close) − S&P return (same window), in bp.
- **Filter:** \|R\| above the causal top-tercile cut (prior 250 sessions).
- **Trade:** follow. If R > 0: long the Nasdaq leg, short the S&P leg, equal notional; R < 0 is the reverse. Enter at the 09:35 opens; exit at the 15:59 closes.
- **Outcome:** spread return = (Nasdaq leg − S&P leg) in bp.
- **Costs:** MNQ 1.5 points (as bp of price) + S&P CFD 1.0 bp.

## Pass criteria
- rho(R, rest-of-day spread return) > 0 in both halves;
- one-sided p < .05;
- the trade net > 0 in both halves;
- beats the 95th percentile of 1,000 random-direction placebos.

**Also:** spread volatility vs ODM1, and correlation with ODM1.

**If it passes:** freeze it and test once on 2026 Jan-May (roll guard 2026-03-10..20). **No rescue.**

## Discovery result and freeze (written before the 2026 data is loaded)
- **Discovery (MNQ + S&P CFD, 2020-25):** 1,490 sessions, 442 trades.
  - rho +0.076 (one-sided p .002); halves +0.058 / +0.117.
  - Pair trade net +2.79 bp (gross +4.75; cost 1.97); halves +3.38 / +2.22; **positive every year 2020-2025**.
  - Beats random (95th percentile +1.28). Spread sd 42.8 bp vs 117.0 for the Nasdaq leg alone. Correlation with ODM1 0.44.
- **Frozen as NQES1, exactly as specified above.** The one-shot sealed test is 2026 Jan-May (roll guard 2026-03-10..20; causal cut-offs warmed up on 2025).
- **S2 pass:** net > 0 (a sign check; about 30 trades expected, underpowered).
