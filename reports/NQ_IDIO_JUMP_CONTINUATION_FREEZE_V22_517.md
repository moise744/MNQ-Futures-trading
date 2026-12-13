# FREEZE NOTE: NQ idiosyncratic 1-minute jump continuation (v22.517, 2026-09-28)

Written **before** any 2023-2026 (validation) data was examined. At the time of writing, the Dukascopy USA500 download covered 2020-01 to 2024-01. Only the 2020-01 to 2022-09 portion had been run (`reports/nq_spx_relative_scalp_trades.csv`, DEV only).

## Where it came from (disclosed as post-hoc)
- The pre-registered v22.513 test (NQ vs S&P relative gap, **reversion**) was wrong in sign: on DEV the gap **continues**, but only by +0.65 pt over 5 min for 1-minute gaps (|z|>2), below the 1.5-pt cost.
- A size split on DEV (after seeing the unconditional result) showed a dose-response in |z|:

  | Condition | Gross | Net | n | p |
  |---|---|---|---|---|
  | |z|>2 | +0.65 | | | |
  | |z|>3 | +2.45 | +0.95 | 1,125 | .001 |
  | |z|>4 | +3.44 | | 280 | .035 |
  | prior-day VIX>20 & |z|>3 | +3.81 | +2.31 | 742 | <.001 |

## Frozen rules (no changes allowed after this note)
- **Signal** (minute t, 09:45-15:30 ET):
  - rel = 1-minute log return of MNQ minus beta × 1-minute log return of USA500 (Dukascopy CFD, BID).
  - beta = OLS slope on the prior 5 RTH sessions' 1-minute returns.
  - z = rel / sd(rel over the prior 5 sessions).
- **PRIMARY (P1):** |z| > 3 → trade MNQ in the direction of sign(z), entry at the close of minute t, exit at the close of t+5. No overlapping trades; cost 1.5 pt.
- **SECONDARY (S1):** P1 plus prior-day FRED VIX close > 20.
- **Execution check (reported, not a separate test):** P1 with entry at the close of t+1 (one-minute delay).
- **Validation = 2023-01-01 → 2026-05-29.** Pass only if:
  - mean net > 0 with p < .05 (t-test on trades), for P1;
  - and positive in at least 2 of 3 individual years 2023, 2024, 2025.
- **Mechanism (named loser):** an MNQ-specific 1-minute shock not matched by the S&P is usually information about Nasdaq-heavy names (mega-cap news, sector flow). It is incorporated over several minutes, not instantly. Liquidity providers and slow traders who quote MNQ against the broad index lose to followers.

## Known caveats
- The DEV result was selected after a failed pre-registered hypothesis, so DEV p-values are flattered.
- The USA500 CFD is broker-quoted; its minute timing may differ slightly from ES.
- Entry at the signal minute's close assumes near-instant automated execution.

## CORRECTION (added 2026-09-28, still before any validation data was examined)
Two errors in the "Where it came from" section above:
1. **Wrong p-values.** The p-values in the dose-response table tested GROSS != 0, not NET > 0. Tested against zero AFTER cost:
   - the |z|>3 subset shown: +0.95 net, **p .20** (by year 2020 +1.65, 2021 -0.08, 2022 +1.77);
   - it is not significant net.
2. **Wrong subset.** That subset was the |z|>3 slice of trades sampled non-overlapping at |z|>2, which drops jumps that follow another signal within 5 minutes. The frozen P1 as written (non-overlapping at |z|>3) gives on DEV only **+0.28 net, p .66**:
   - by year 2020 +0.82, 2021 -0.08, 2022 +0.18;
   - delayed entry -0.47;
   - long -0.69 vs short +1.13.
   - Grid of threshold 2.5/3/3.5/4 × hold 2/3/5/10 min: all nets between -1.2 and +0.9, none significant.

The gross continuation effect is real; net profitability was never established on DEV. The frozen rules and the pass criteria are unchanged and will still be run on validation, but the prior expectation is now low.
