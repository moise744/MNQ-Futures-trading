# FREEZE ICOR1 (v23.80, 2026-10-02)

**Origin:** pre-registered two-era family `reports/PREREG_IMPLIED_CORRELATION_TWO_ERA_V23_80.md` (3 tests; C1 passed). Discovery-family size for DSR: 3 (plus the 4-cut threshold check, all done after C1 passed). Code `scripts/implied_correlation_two_era.py` (sha256 prefix f70ba2a85dc7bfbd); diligence `scripts/implied_correlation_diligence.py`, `scripts/implied_correlation_threshold_check.py`.

## Rule (frozen)
- **State:** CBOE COR3M daily close of the prior session d-1 (first-known 16:15 ET). z = (COR3M_{d-1} - mean of the prior 250 closes) / sd of the prior 250 closes.
- **Condition:** z above the causal rolling 2/3 quantile of z over the prior 250 sessions (minimum 120).
- **Trade:** long 1 MNQ at the RTH open (09:30 bar open), exit at the 15:59 bar close. No stop. Intraday only.
- **Costs:** 1.5 pt per round trip (market orders).
- **Data layers:** OHLC + options (implied correlation, daily).

## Discovery evidence (inspected; exploratory)
- C1 rho(z, next RTH) +0.045 (p .007, Holm .011); same sign in 2012-15 / 2016-19 / 2020-22 / 2023-25 (+0.061 / +0.030 / +0.063 / +0.028). S3 = Dukascopy USATECH CFD (broker quotes).
- Survives the VIX z control (corr with VIX z 0.79; z coef +4.9 bp/SD, p .045; VIX coef about 0) and prior-day/overnight returns (+5.2, p .039). With controls, 2016-19 is about 0 (disclosed).
- Trade: top tercile +6.4 bp net (p .08), median +10.6, win 55%, positive in all 4 sub-periods and 12/14 years; top minus bottom positive in all 4. All cut-offs (top 50/33/25/10%) positive in all 4 sub-periods.
- MNQ 2020-25: about 92 trades a year, +14.5 pt net mean (median +31.7), about +$2,700 a year per contract, max DD -$5,039, win 56%.
- Long-only bias: all-days long is +2.2 bp; the conditional excess is about +4 bp.

## Mechanism
Theory-guided: Pollet & Wilson (2010), the correlation risk premium (high implied correlation = high priced systematic risk, followed by higher index returns). Credible but not demonstrated here; the overnight version (C3) failed in 2020-22.

## Caveats
- **PIT:** COR3M history before its launch (date not verified) is probably back-calculated from then-available option prices: no future information, but not published live.
- **Staleness gate:** a published effect (monthly horizon); the daily next-session form is less known.

## Sealed sets and power
- Per-trade sd about 126 bp vs effect about 6.4 bp (d = 0.05): **about 2,400 trades are needed for 80% power**. S2 (2026 Jan-May, about 35 qualifying sessions) has about 5% power, so **it is NOT spent**; it stays sealed.
- S1 forward: about 90 trades a year, so confirmation by statistics alone would take decades. Forward monitoring can only catch gross failure.
- **Status: PROMISING / UNRESOLVED (UNDERPOWERED, VALIDATION PENDING), Level 1.**

## Falsification (stated now)
- Bottom-tercile days must not beat top-tercile days in forward data.
- The effect should not depend on VIX (it must survive a VIX control in any new data).
- A forward top-tercile mean below -5 bp after 200 trades kills it.

## Update v23.81
2007-2011 independent mechanism check (close-to-close, one shot): rho +0.039, one-sided p .082 -> FAIL; top tercile -0.02 bp vs all days +3.57. **Status: MARGINAL (UNDERPOWERED).** S2 remains sealed.
