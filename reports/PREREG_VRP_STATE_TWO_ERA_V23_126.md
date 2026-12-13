# PREREG v23.126: volatility risk premium (VIX − realised vol) → next Nasdaq RTH session (two-era)

**Written 2026-10-17, before running.** Information layer E (options); a new state for this project. Earlier tests used the VIX level, z-scores, term structure, VVIX and VIX1D, never implied minus realised.

## State (PIT)
VRP = the prior-day VIX close − the annualised realised volatility of the index's close-to-close returns over the prior 20 sessions (closes up to the prior day).
- Era A: USATECH CFD sessions, frozen-quote sessions dropped.
- Era B: MNQ, with windows crossing a year boundary dropped (roll adjustment).

**Mechanism (Bollerslev-Tauchen-Zhou 2009):** a high premium compensates for risk, so prices drift higher afterwards. **Staleness:** a published monthly-horizon effect; next-session translation is untested here.

## Tests (Holm across 2)
| Test | Measure | Pass |
|---|---|---|
| T1 | Spearman rho(VRP, next RTH open → close return) > 0 | Positive in all 4 sub-periods (12-15 / 16-19 / 20-22 / 23-25) |
| T2 | Long on days with VRP in the causal top tercile (prior 250 sessions), net (CFD 0.942 bp / MNQ 1.5 pt), MINUS the all-days long baseline | The excess > 0 in all 4 sub-periods |

Both tests also need a Holm one-sided p < .05.

**No rescue.**
