# PREREG v23.114: Nasdaq-vs-S&P relative overnight gap → RTH relative return (two-era)

**Written 2026-10-12, before running anything.**

## Idea
The "tug of war" literature (Lou-Polk-Skouras; Della Corte-Kosowski) finds that overnight moves are partly reversed during the regular session. The single-index version is exhausted on MNQ (gap family, Null Ledger). The **relative** version is new: tech-vs-broad rotation that happens overnight is pair-tradable and hedges out the market factor. (The earlier v22.513 NQ-vs-S&P test was minute-scale, a different object.)

## Signal and trade
- **Signal:** G = Nasdaq-leg relative gap minus S&P-leg relative gap, in bp. Each leg's gap = today's 09:30 open / the prior session's 15:59 close − 1. RTH prices only, so both eras use the same construction.
- **Prediction (one-sided): REVERSAL.** rho(G, rest-of-day spread) < 0.
- **Spread** = (Nasdaq-leg return − S&P-leg return), 09:31 open → 15:59 close. Entry is one minute after the signal is known.
- **Trade:** when |G| is above the causal top tercile of the prior 250 sessions, take the pair AGAINST G, equal notional.
- **Costs:**
  - era B: 1.5 MNQ points (as bp) + 1.0 bp;
  - era A: 0.942 + 1.0 bp.

## Eras
- **A:** 2012-2019, USATECH CFD + USA500 CFD. This needs the S&P 2012-19 download (in progress). **The frozen NQES1 era test runs on this data FIRST**, so this family's look at it cannot steer that test.
- **B:** 2020-2025, MNQ + USA500 CFD.
- **2026 stays sealed.**
- Sub-periods: 12-15 / 16-19 / 20-22 / 23-25.

## Pass (two-era bar)
- rho < 0 in all 4 sub-periods;
- pooled one-sided p < .05;
- trade net > 0 in all 4 sub-periods;
- trade net beats the random-direction 95th percentile.

Era B is run now and reported as **interim only**. No claim is made until era A runs. If era B already fails (rho ≥ 0 in either half, or trade net ≤ 0 in either half), the family is closed NULL and era A is not looked at for it.

**No rescue:** no continuation variant, no other windows or thresholds.
