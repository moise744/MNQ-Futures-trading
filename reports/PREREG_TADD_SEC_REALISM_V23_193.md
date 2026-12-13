# PRE-REGISTRATION v23.193: ODM1-T-ADD at second resolution (execution realism)

Written 2026-10-19, before any second-level T-ADD number.

**Question.** Is the protected add's 1-minute backtest optimistic once fills are simulated on real trade prices? Two things could differ: the price of the add's fill, and the stops after the add.

**Data.** The owned MBO 1-second trade-price panels (`reports/_mbo_cache/sec_panel/`):
- 2020: ODM1-T era-B trades in 2020, as in v23.138;
- 2026 Jan-May: the v23.157 construction.

Trade prices only. No order-book field is used, and no MBO signal family is opened.

**Second-level rule.** The same logic as `scripts/odm1t_study.sec_sim`:
- entry at the first trade at or after 09:35:00;
- stop checked every second, filled at the next second's trade;
- trail updated at each minute end;
- the add triggers at a minute end whose last trade is ≥ entry + 1R, and fills at the first trade at or after the next minute start + delay (0 / 5 / 30 s);
- both units share the stop and are flattened at the last trade before 16:00.

Results are in R per trade, net of 1.5 pt per unit.

**Test.** The gap = mean(second-level T-ADD R) − mean(1-minute T-ADD R) on trades that have a panel, for 2020 and 2026 separately and pooled.
- **REALISTIC** if the pooled |gap| ≤ 0.035R (about 2 bp of a typical 60 bp R, the same tolerance as v23.138) at delay 0.
- Otherwise **FLAG**.

**Also reported:**
- the same gap for plain ODM1-T (reference);
- the add's fill slippage vs the 1-minute next-open price;
- the add-delay effect at 5 / 30 s.

Descriptive execution check. Small n is disclosed.
