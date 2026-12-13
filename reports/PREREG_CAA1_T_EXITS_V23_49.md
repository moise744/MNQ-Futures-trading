# CAA1-T: path anatomy + a small pre-registered family of trailing / time-dependent exits (2026-10-02, before computing rule results)

**Owner request:** "let winners win more, losers lose less".
- **CAA1 stays frozen** (`reports/CAA1_FINAL_RULE_CARD.md`). Every rule below is a separate research variant, CAA1-T*.
- Earlier exit work (v22.486, about 90 variants) found nothing better. This study differs in three ways:
  - (a) the **path anatomy** is measured first, to explain why;
  - (b) every rule parameter is **derived from 2020-22 paths only** and the rule is **judged on 2023-25**;
  - (c) it includes the owner's specific idea: cut losers early and extend winners.

**Execution model (CAA1 limit entry).**
- Entry L = the signal-bar close; filled if the next minute trades through by ≥ 1 tick.
- Bars 1..k after the fill are used for stop checks. Within the fill bar, the order of moves is unknown, so no stop is checked there.
- **Stop fill:** the worse of the stop price and the previous bar's close (the gap-through-aware fix from v22.486).
- **Conservative intrabar ordering:** a bar's stop is checked against the trail level set by PRIOR bars, before that bar's own favourable extreme updates the trail.
- Cost 1.10 pt per trade. Paths shorter than the hold exit at their last bar.

**Part A, anatomy (descriptive, all years):**
- MAE/MFE over minutes 1-15 for winners vs losers;
- the share of winners that first dipped by X;
- time-to-MFE and time-to-MAE;
- the outcome conditional on the open P&L at minute 5;
- what happens over minutes 15-45 to trades that are positive at minute 15.

**Part B, rules (parameters from 2020-22 paths: MAEp90, MAEmed, MFEmed of the 1-15 minute window):**
| ID | Rule | Economic reason |
|---|---|---|
| T0 | Baseline: hold 15 (frozen CAA1) | — |
| T1 | Catastrophe stop at −MAEp90; time exit 15 | Cap tail losses only |
| T2 | Breakeven: once MFE ≥ MFEmed, stop at entry; exit 15 | Protect trades that worked |
| T3 | Activated trail: once MFE ≥ MFEmed, trail at peak − MAEmed; exit 15 | Lock in part of big moves |
| T4 | Extend winners: at minute 15, if open P&L > 0, keep holding with a trail at peak − MAEmed, max minute 45 | "Let winners run" |
| T5 | Cut losers early: at minute 5, if open P&L ≤ −MAEmed, exit; else hold 15 | "Lose less" |
| T6 | T5 + T4 combined | The owner's full idea |
| T7 | Reference: hold 30 for all | Is the horizon simply too short? |

**Adoption bar (all required):**
- 2023-25 total > T0's 2023-25 total;
- 2020-22 total ≥ T0's (in-sample for the parameters, so a sanity check);
- 2023-25 max drawdown not worse than T0's.
- Reported for each: totals, mean, win rate, average win/loss, max drawdown, losing months, by year.

**Honest limits:**
- 2023-25 has been inspected before (the v22.486 study used the same split), so a pass is still only discovery evidence.
- S2 (2026) is already used for CAA1, so **any adopted variant needs forward data** before it could replace the frozen rule.
- 8 rules → multiplicity disclosed (DSR family 8).


## RESULT (2026-10-02, `scripts/caa1_t_exits.py`; full output `reports/CAA1_T_EXITS_RESULTS.md`): no rule adopted. The anatomy explains why.
- **Paths are noisy in both directions:**
  - 51% of winners first go 10+ pt against (26% go 20+);
  - 60% of losers are first 10+ pt in profit.
  - MAE median -19 (winners -10, losers -35); MFE median +26.
- **The edge peaks mid-window and is spent by about minute 15:**
  - the best point comes at median minute 9;
  - the 15-minute exit keeps a median 68% of a winner's best point;
  - trades positive at minute 15 then GIVE BACK -7.6 pt on average over minutes 15-45. So extending winners hurts.
- **Cutting losers early locks in the worst point:**
  - trades <= -10 at minute 5 average -18.5 at minute 15, but -25.7 if exited at minute 5. Losing trades partly recover.
- **Rules** (parameters from 2020-22, judged on 2023-25; frozen T0: +1,104 / +1,396):

| Rule | 2020-22 | 2023-25 |
|---|---|---|
| T1 stop | 1,197 | 1,174 |
| T2 breakeven | 1,195 | 1,238 |
| T3 activated trail | 1,271 | 1,341 (win 65%, 19 losing months) |
| T4 extend | 1,419 | 1,194 |
| T5 cut at minute 5 | 834 | 1,279 |
| T6 cut + extend | 1,141 | 1,096 |
| T7 hold 30 | 1,106 | 554 |

- **None beats T0 on 2023-25.**
- **Closest:** T3 (activated trail) is essentially equivalent. It is better in 2020-22, -4% in 2023-25, same drawdown, a higher win rate (65% vs 56%) with smaller wins. It is **not adopted** (it fails the bar), but it is noted as an equivalent-expectancy alternative, should a higher win rate ever be preferred for execution reasons. It would still need forward data.
