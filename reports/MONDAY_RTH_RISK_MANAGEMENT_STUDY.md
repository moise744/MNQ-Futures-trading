# Monday-RTH risk-management study (v22.436) -- NULL: no lever improves it

Scripts: `scripts/monday_rth_risk_management.py`, `scripts/monday_rth_feature_screen.py`. Entry (long every Monday RTH open) and exit (RTH close) unmodified.
Pre-registered before results; calibration year 2020 (frozen skip threshold / mean vol), evaluated 2021-2025, blocks 2021-22 / 2023-25, cost 1pt/contract, per-contract points.

## Baseline (257 Mondays 2021-25)
Total +5,962pt, mean +23.2pt, win 59.1%, max DD -1,342pt, worst trade -584pt, 19/60 losing months. Edge is small (23pt vs ~225pt RTH range) and lumpy (2021-22 total +668pt, 2023-25 +5,294pt).

## Levers tried (all reported)
| design | total | maxDD | losing months | verdict |
|---|---|---|---|---|
| L2 skip extreme vol (90th pct of 2020) | 4,558 | -1,342 | 19/60 | total down, DD unchanged, worst month worse |
| L3 continuous inverse-vol sizing | 5,482 | -1,063 | 21/60 | DD better, total down, 2021-22 total collapses to +189 |
| L4 skip+size | 4,616 | -1,063 | 21/60 | same trade-off |
| L1 trailing stop, 4 cells (arm/trail 0.25/0.5 x 20d mean RTH range) | 4,271-5,534 | -1,342 to -1,460 | 17-19/60 | win rate up to 64-71% but total down and DD not better |
None passes the fixed adoption rule (total up AND max DD not worse, without either block worse on both). Trailing stops raise win rate but clip the edge, consistent with the earlier finding that stops hurt this strategy.

## Feature screen (7 ex-ante causal features vs unsized Monday P&L, Holm)
gap, Friday return, Friday CLV, 5-day return, extension from 20d SMA, realized vol, Friday range. None passes (best: Friday return pooled p .07, Holm .50; gap flips sign between blocks). Worst-decile Mondays sit near median percentile of every feature, except vol/Friday range slightly high (0.60) -- not significant.

## Conclusion
The H_S recipe (vol filter + trailing stop + inverse-vol sizing) does not transfer: H_S has a large per-trade edge relative to its risk and one dominated loss regime; Monday-RTH is a thin edge over a wide daily range with no identifiable loss regime. Its risk control remains the scheduled RTH close; sizing to the worst trade (about $55-60k per contract) stays the convention. Prior VIX and VIX+overnight sizing (PHASE6) also found no significant benefit. Not a hypothesis test; no classification change; not logged against any variant budget.
