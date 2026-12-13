# CAA1 forward kill-switch rule (fixed 2026-10-02, BEFORE any forward/live trade; v23.48)

Applies to the CAA1 rule card (`reports/CAA1_FINAL_RULE_CARD.md`), counting every forward (paper or live) CAA1 trade in order, net of actual costs, in MNQ points per contract.


# Kill-switch calibration (bootstrap of per-trade outcomes, 20,000 paths)
| Checkpoint (trades) | STOP if cumulative mean net below | P(false stop) if the edge is real (+3.0) | P(stop) if the edge is ZERO | P(stop) if the edge is -1.5 |
|---|---|---|---|---|
| 40 | -7.12 pt | 5.0% (cumulative 5.0%) | 12.7% (cum 12.7%) | 18.0% (cum 18.0%) |
| 80 | -4.02 pt | 3.1% (cumulative 8.1%) | 9.8% (cum 22.4%) | 15.1% (cum 33.1%) |
| 120 | -2.82 pt | 2.1% (cumulative 10.2%) | 7.6% (cum 30.0%) | 11.1% (cum 44.2%) |
| 200 | -1.49 pt | 2.1% (cumulative 12.3%) | 10.7% (cum 40.7%) | 15.7% (cum 59.9%) |

Interpretation: the kill switch is deliberately lenient early (a +3 pt edge with sd about 39 pt per trade is noisy), so a dead edge is usually caught by 120-200 trades (about 1.5-2.5 years at about 80 trades/yr), not by 40.
Trades needed to confirm a +3.04 pt edge vs 0 (one-sided alpha .05, power 80%): about 1,010 (about 12.6 years at 80 trades/yr)
Trades needed to confirm a +5.68 pt edge vs 0 (one-sided alpha .05, power 80%): about 289 (about 3.6 years at 80 trades/yr)

**Rule:** at each checkpoint, if the cumulative mean net per trade is below the threshold, STOP trading CAA1 (classification -> REJECTED on forward data). Thresholds are fixed now and never moved. Between checkpoints no decision is made (no optional stopping). Additional hard stop: any single-day loss beyond the worst historical day x 2, pending review.
