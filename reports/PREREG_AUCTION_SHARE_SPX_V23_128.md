# PREREG v23.128: does auction share carry the opening continuation on the S&P? (independent mechanism check)

**Written 2026-10-17, after v23.127(b)** (Nasdaq ODM1: AUCTION +15.7 vs BUILD +2.0 bp, same sign in 4/4 sub-periods, two-sided p .0527, FAIL as registered) **and BEFORE any S&P auction-share number was computed.**

**Mechanism under test:** an under-absorbed opening-auction imbalance continues. If that is the driver, the S&P's AUCTION-type opening moves should also continue, even though ODM1 as a whole fails on the S&P (v23.106).

## Setup
- **Data:** Dukascopy USA500 CFD:
  - era A 2012-19 (frozen-quote sessions dropped, ≥ 50 distinct RTH closes);
  - era B 2020-25.
  - Never used for an auction-share computation before.
- **Construction:** identical to v23.127(b):
  - ODM1 state on the S&P's own first-5-minute move (causal top tercile, prior 250 sessions);
  - share = first-minute move / 5-minute move;
  - AUCTION = share ≥ the causal median of the prior 120 state days.
- **Trade:** follow from the 09:35 open to the 15:59 close; cost 1.0 bp (CFD).

## Predictions (one-sided, Holm across 2)
| Test | Prediction | Pass |
|---|---|---|
| P1 | AUCTION net > 0 | Positive in all 4 sub-periods |
| P2 | AUCTION − BUILD > 0 | Positive in all 4 sub-periods |

Both also need a Holm one-sided p < .05.

## Reading
- **Both pass:** independent support for the auction mechanism. ODM1 would gain a mechanism; a new candidate "ODM1-AUCTION" would be forward-only.
- **Fail:** the Nasdaq result stays an unexplained near-miss (EXPLORATORY).

**No rescue.**
