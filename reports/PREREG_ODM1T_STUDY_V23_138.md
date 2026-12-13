# PREREG v23.138: ODM1-T deep study (descriptive and realism; no new rule selection)

**Written 2026-10-18, before running.** The rule is frozen: ODM1-T 1R (v23.132 V2). Scan B (v23.137) showed that further tuning overfits, so this study **describes and stress-tests**; it does not choose new settings.

| Part | What | Data |
|---|---|---|
| S1 | **Profit concentration:** share of total P&L from the top 5% and 10% of trades; mean with the best 5 / 10 trades removed; longest stretch without a new equity high (in trades and calendar days) | 2012-19 and 2020-25 separately |
| S2 | **Trade anatomy:** P&L split by how the trade ended. Buckets: stopped within 10 min, 10-30 min, 30-120 min, after 120 min (incl. trail exits), or held to 15:59. Count, mean, win rate and share of total P&L per bucket | Both eras |
| S3 | **Second-resolution realism (2020, MBO 1-second panel):** re-simulate each 2020 ODM1-T trade with the frozen signal days, directions and R (from the bar engine). Entry = the first traded price at or after 09:35:00. The trail updates on each minute's last traded price; the stop triggers on any second's last trade at or through it. Fill two ways: (i) at the trigger second's price; (ii) at the **next** second's price (realistic stop-market slippage). Compared with the 1-minute simulation on the same days | 2020 |
| S4 | **Entry delay (2020, seconds):** entry at 09:35:00 + {0, 1, 5, 15, 30, 60} s, same trail logic as S3 (ii) | 2020 |
| S5 | **2026 Jan-May fresh data:** equal-risk sizing (results in R) vs 1 contract; descriptive only (the ODM1 family touched 2026 before) | 2026 |

**Reading rule (fixed now):** S3 "realistic" if the second-resolution mean (fill ii) is within 2 bp of the 1-minute mean for 2020. Otherwise the 1-minute results are flagged as optimistic and the forward expectation is lowered.

**No rescue; nothing is re-tuned from this study.**
