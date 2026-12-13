# Medium-frequency (MF) hunt plan, MNQ, started 2026-11-12 (owner: "keep hunting for medium frequency trading ... research everywhere")

Medium frequency here = several trades a day, held minutes to a few hours, flat by the day's end. Databento MNQ only (RTH cache `reports/_intraday_cache/rth_days.pkl`, 24-hour cache `reports/_intraday_cache/mnq_1m_24h.pkl`; MBO 1-second panels 2020 + 2026). Discovery 2020-22, one-shot validation 2023-25, S2 2026 only after both pass. §37 block in every pre-registration.

## Already closed (do not repeat)
Session maps (v23.137 522 cells, v24.12 432 volume cells), 24 classic intraday rules (v23.94), MBO scalps (v23.130-131), hot-day breakout scalps (v23.203), convex-exit entry scan (v24.17), exhaustion/absorption (v24.25), volume and dollar bars (v22.307-312), session-open momentum (v23.104).

## Done
| ID | Study | Result |
|---|---|---|
| MF-1 | VWAP fade on quiet-open days (v24.30) | NULL: −0.06 to −0.13R per trade in every tier and year, losing before costs |
| MF-2 | Overnight Asia-hours VWAP fade (v24.31) | NULL: −0.17R per trade, every year negative; mirror −0.11R |

## Queue
| ID | Study | Why new | Counterparty |
|---|---|---|---|
| ~~MF-2~~ (done) | **Overnight (Asia hours) range fade**: 20:00-02:00 NY, fade 1-minute closes beyond the overnight range's running mean by a band, target the mean, stop by the same band, 2.0 pt cost | Overnight MNQ never tested as an intraday-style mean-reversion trade; liquidity is thin and two-sided | Thin-market liquidity takers whose orders move price more than information justifies |
| MF-3 | **Small sequence model** (1-D CNN, about 10^4 parameters) reading the last 60 one-minute bars, predicting the sign of the next 30 minutes; trade only the top-confidence 10% of minutes, at most 4 trades a day; train 2020-22, test 2023-25 | §36 Phase 4: sequence models were never tried on Databento bars | Must be translated into a counterparty story if anything survives (§37 rule 4) |
| MF-4 | **Trend-day pullback re-entries**: on TOP opening-move days, after ODM1-T is stopped, re-enter in the opening direction at the next new session high (low), max 2 re-entries, same 1R trail | ODM1-T's stopped trades are 25% of days, and the trend often resumes; L5 tested one re-entry only (v23.134, A-era) | Faders who closed late; trend followers re-engaging |
| MF-5 | Final §30 review of the MF hunt | | |

## Status 2026-11-12
Paused after MF-2 on the owner's direction ("go to fx for medium frequency trading"). MF-3 and MF-4 stay queued, not run. The FX medium-frequency hunt is in `../FX-Majors-trading/reports/FXE_MF_PLAN.md`.
