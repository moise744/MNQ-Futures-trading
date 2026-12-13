# PREREG v23.113: NQES1 one-shot independent-era test (2012-2019)

**Written 2026-10-12, before any 2012-19 S&P data exists on this machine.** The data is being fetched now (Dukascopy USA500IDXUSD 1-minute, free; queued after the breadth panel's 20th stock).

## Rule
The frozen NQES1 rule (v23.112), unchanged:
- **Signal:** R = Nasdaq-leg return (09:30 open → 09:34 close) − S&P-leg return, in bp.
- **Filter:** |R| above the causal top tercile of the prior 250 sessions (warm-up inside the era; the first ~120 sessions give no trades).
- **Trade:** pair in R's direction, equal notional; entry at the 09:35 opens, exit at the 15:59 closes.

## Data
- **Nasdaq leg:** Dukascopy USATECHIDXUSD.
- **S&P leg:** Dukascopy USA500IDXUSD.
- **Period:** 2012-01-01..2019-12-31.
- Both legs are broker CFD quotes (weaker evidence, labelled as such).
- **Session filter:** only sessions where both legs have every needed minute within 3 minutes.

## Costs
0.942 bp (the project's USATECH CFD cost) + 1.0 bp (S&P CFD), i.e. about 1.94 bp per pair (≈ the MNQ-era 1.97).

## Pass (one shot)
- Mean net > 0 with one-sided t-test p < .05.

**Also reported, not gates:**
- rho(R, spread);
- the two sub-periods 2012-15 / 2016-19;
- by-year results;
- random-direction 95th percentile.

**Power (stated now):** about 650 trades; sd about 43 bp; true effect +2.8 bp → about 50% power. A fail may be a power fail. It is still a fail: no rescue, no re-run with changed choices.

## Evidence status
NQES1's mechanism is unresolved, so it needs two independent confirmations (or α ≤ .01 on one). A pass here counts as **one**; S1 forward data gives the second. S2 2026 was a sign check only.

## Contamination check
No 2012-19 S&P intraday data has been loaded or computed on by any script in this project (the S&P CFD folder holds 2020-01-01 onward only).

## Addendum v23.122 (2026-10-16): data-quality artifact found after the one-shot run, written before any corrected run
- **Found:** while checking another test, frozen CFD quotes (2 or fewer distinct RTH closes in a session) affect 6-9% of 2012-13 sessions (USATECH 8.8% / 6.5%; USA500 6.1% / 3.1%) and about 1% per year from 2014.
- **Why it matters:** on a session where one leg is frozen, R and the spread measure only the other leg, so the "pair" becomes an outright index trade. This breaks the pre-registered intent ("both legs have valid quotes"). The minute-existence check could not catch it.
- **Mechanical fix, fixed now:** a session is valid only if BOTH legs have at least 50 distinct RTH closing prices (09:30-15:59). Everything else is unchanged.
- **Reporting:** the original result (+2.69 bp, p .0527, FAIL) stays on record. The corrected run is reported beside it and labelled "after a post-hoc data-quality correction". Because the correction came after seeing a near-miss, a corrected pass counts as weaker evidence: it would make NQES1 PROMISING again, but **not** confirmed. A corrected fail confirms MARGINAL or worse.
