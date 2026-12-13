# MNQ Multi-Day High-Volume Candidate: Monthly Consistency Check and Three-Way Portfolio Test

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.138)
**Status:** Direct owner-requested follow-up ("dive into it to know it more well") on the v22.128-135 leading candidate — specifically checking whether it shares the same monthly-correlation/consistency problem as `MNQ_CAA1` and `XAUUSD_ARLB1`. `scripts/mnq_multiday_highvol_daily_weekly_monthly_pnl.py`, `scripts/portfolio_three_way_diversification_analysis.py`. Not a new hypothesis test — a calendarized demonstration of the already-published Discovery-phase record (v22.133-135), needed specifically for this monthly-consistency question.

## 1. Does it have the same problem on its own? Yes — comparable, not better

Full historical simulation (1 MNQ Micro contract, $2/point, net of the disclosed 1.5-point cost, 3-day hold, HIGH-volume tercile only):

- **100 trades over 6 years** (86 long, 14 short), total net P&L **+$25,210.00**, win rate 60.0%.
- **Monthly**: 35 of 72 possible months had at least one signal (a much rarer signal than `MNQ_CAA1`'s own 72/72 or `XAUUSD_ARLB1`'s own 72/72). Of those 35 active months, **21 winning (60.0%), 14 losing (40.0%)** — essentially the SAME losing-month fraction as `MNQ_CAA1` (38.9%) and `XAUUSD_ARLB1` (38.9%), not an improvement in isolation.
- **Yearly**: 5 of 6 years net-positive (only 2023 negative, −$816.00 on 10 trades) — a strong yearly record, consistent with the already-published year-by-year check (v22.133).
- **Daily**: 60/100 active days winning (60.0%). Max drawdown on the daily curve: −$4,607.00 (1 contract).

**Honest answer to the direct question**: on its own, this candidate does NOT solve the monthly-consistency problem — it has essentially the same ~39-40% losing-month rate as the other two candidates, just achieved with far fewer, larger trades (100 trades in 35 active months vs. ~1,400-1,900 trades in 72 active months for the other two).

## 2. Does it help when COMBINED with the existing two? Yes — genuinely, though not completely

Monthly P&L correlation (in dollar terms, at each candidate's own already-published position-sizing convention):

| | MNQ_CAA1 | XAUUSD_ARLB1 | HIGH-VOL |
|---|---|---|---|
| MNQ_CAA1 | 1.000 | 0.248 | **0.076** |
| XAUUSD_ARLB1 | 0.248 | 1.000 | 0.231 |
| HIGH-VOL | 0.076 | 0.231 | 1.000 |

**The high-volume candidate is essentially uncorrelated with `MNQ_CAA1`** (r=0.076, near zero) and only modestly correlated with `XAUUSD_ARLB1` (r=0.231) — both notably LOWER than the 0.248 correlation between the two existing candidates that limited the original two-way diversification attempt (v22.117). (Disclosed caveat: the high-volume candidate only trades in 35 of 72 months, and the 37 silent months contribute exact zeros to the correlation calculation on both sides, which can mechanically depress a correlation coefficient — a real but partial contributor to the low reading, not the sole explanation, since the candidate's own directional P&L pattern in its 35 active months is also genuinely different in character.)

**Three-way portfolio result** (risk-parity, $50,000 notional per strategy):

| Portfolio | Active months | Losing months | Total P&L |
|---|---|---|---|
| `MNQ_CAA1` alone | 72 | 28 (38.9%) | $6,474 |
| `XAUUSD_ARLB1` alone | 72 | 28 (38.9%) | $16,143 |
| HIGH-VOL alone | 35 | 14 (40.0%) | $8,135 |
| Two-way (`MNQ_CAA1` + `XAUUSD_ARLB1`) | 72 | 27 (37.5%) | $22,617 |
| **Three-way (+ HIGH-VOL)** | 72 | **24 (33.3%)** | **$30,752** |

Adding the high-volume candidate as a third leg improves losing months from 27 to 24 (5 months rescued, 2 newly hurt, net +3) — a genuinely larger improvement than the original two-way combination achieved on its own (which only improved 28→27), consistent with its own lower correlation to the other two. Total portfolio P&L also improves meaningfully (+36% over the two-way total).

## 3. Honest conclusion

**Progress, not a solution.** The high-volume candidate does not clear the monthly-consistency bar on its own (40% losing months, comparable to the other two), but it IS a genuinely more diversifying addition than anything tried before in this search — its own near-zero correlation with `MNQ_CAA1` is the most encouraging cross-candidate relationship found in this program to date, and combining all three reduces losing months further than any prior combination (33.3% vs. 37.5% two-way vs. ~39% either alone). **This is still a one-in-three losing-month rate, well short of the owner's own stated bar** ("we can allow to lose days but at the end on the month make profits") — the search for either a fourth, still-more-diversifying leg, or a fundamentally more consistent primary candidate, should continue.

A disclosed capital note: the high-volume candidate's own empirical worst single-trade loss (1 contract, no stop, per its own already-established finding that no stop size works cleanly, v22.129/131) is $1,549.50 — implying a materially larger required capital base ($154,950 at 1% risk) than either existing candidate, a genuine cost of this candidate's own larger point-value trades that any future capital-scaling discussion should account for.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — calendarization/portfolio diagnostic on Discovery-phase and already-registered candidates, not a new hypothesis test.
