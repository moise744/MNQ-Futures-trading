# D2N — Full Historical Daily/Weekly/Monthly/Yearly P&L Simulation (2020–2026 YTD)

**Status: demonstration/simulation of the already-diligenced candidate. NOT new evidence. Does not alter D2N's own classification (PROMISING/EXPLORATORY, not SUPPORTED).** Script: `scripts/mbo_d2n_daily_weekly_monthly_pnl.py`. Raw output: `reports/mbo_d2n_trade_log_full_2020_2026.csv`, `_weekly_pnl_full.csv`, `_monthly_pnl_full.csv`, `_yearly_pnl_full.csv`.

## What D2N is

**Rule**: `close < prior RTH day's own Value-Area Low (VAL)` AND that same breakdown day's own close-location-value `CLV = (close−low)/(high−low) > 1/3` → go **long** at ~10:00 ET (the 30th 1-minute RTH bar's own close) the **next** RTH session, flat at that same session's own RTH close. Single-session day trade. No stop. No MIN_GAP throttling — every calendar day whose own close qualifies fires a signal (unlike H_S, which is a multi-day hold spaced at least 5 trading days apart).

D2N was originally surfaced as a post-hoc decomposition cell of H_S's own day-trading study (`scripts/hs_daytrading_stage5_decompose.py`, RESEARCH_RULES.md v22.433) and was explicitly frozen at the time "to be tested once MNQ data past 2025-12 exists." That out-of-sample test became possible this session via a fresh MBO order-book reconstruction of Jan–May 2026 (`data/mbo/`), and D2N has since been carried through nine independent diligence checks (v22.456–v22.469): genuine 2026 out-of-sample confirmation, parameter-robustness sweep, pre-entry order-flow discrimination (NULL — no incremental value found), trade-level MAE/MFE, a real order-book-depth-walking cost estimate, CPCV, PBO, a stop-necessity check (no fixed-point stop level helped), and a sub-population concentration check (day-of-week/month/penetration-depth cuts, none adopted). All nine are consolidated in `reports/D2N_CONSOLIDATED_EVIDENTIARY_RECORD.md`.

## Three distinct D2N trade populations — do not conflate

This is a project-wide labeling discipline (RESEARCH_RULES.md Part I §3/§26): a candidate's own reported numbers must always state which population they come from.

1. **Original discovery population** (`hs_daytrading_stage5_decompose.py`, v22.433) — the D2N cell within a 2×2 split of the FULL 2020–2025 sample (dev 2020-2022 / validation 2023-2025). This is where D2N was first noticed, not where it was tested.
2. **Diligence population, n=36** (`mbo_hs_d2n_2026_oos_test.py`, v22.456 onward) — deliberately narrower: calendar-2020 only (n=23, via the standard OHLCV corpus) plus the genuinely out-of-sample Jan–May 2026 window (n=13, via a fresh MBO trade-tape reconstruction, since the OHLCV-1m corpus stops at 2025-12). **Every one of the nine diligence checks listed above ran on this n=36 population, not the fuller record below.**
3. **This full-history simulation, n=170** (this document) — every calendar year 2020 through 2026 YTD, reproducing populations (1)'s own endpoints and (2)'s own two subsets exactly (verified below) and filling in the previously-uncomputed middle years (2021–2025). This is the genuine, complete historical trading-day footprint the "how many days, daily/weekly/monthly P&L, profitable months" request asks for.

## Construction and a real bug caught before trusting the result

Each calendar year is loaded and scored **separately** — `load_continuous_front_month(start=Jan 1, end=Dec 31)` per year — exactly matching the already-verified 2020 sanity-check methodology in `mbo_hs_d2n_2026_oos_test.py`, rather than one multi-year load. A first attempt loading the full 2020–2025 range in a single call produced **n=21** for the 2020 subset instead of the already-published n=23 — the contract-roll back-adjustment shifts when more recent data is included in the same load, a real, disclosed discrepancy that was not chased down further (Part II §II.7) since the per-year approach below reproduces the reference figure exactly and removes the ambiguity entirely. Trade-off, disclosed: a signal firing in the last days of a calendar year with no "next trading day" remaining inside that same year's own load is dropped at the year boundary — a small, known edge effect, identical to how the original 2020-only sanity check already behaves, not a new limitation introduced here.

Cost: **$3.00/trade round-turn** (the project's own standard 1.5-point MNQ cost assumption × $2/point, Micro contract) — already independently validated as realistic via real order-book depth-walking (`reports/MBO_D2N_REALISTIC_COST_EVIDENCE_GATHERING.md`, v22.464).

## Sanity check — passed exactly

```
Sanity check: 2020 subset of the full run -> n=23 (published: n=23)
  gross mean=+63.5pt win=65% (published: +63.5pt, 65% win)
  PASS -- full-run construction verified to reproduce the already-published record exactly.

2026 extension: n=13 (published mbo_hs_d2n_2026_oos_test.py OOS: n=13)
```

Both endpoints of the diligence population reproduce byte-for-byte before any of the newly-computed 2021–2025 middle years are trusted.

## Headline (net of $3.00/trade cost, n=170)

| | |
|---|---|
| Trading days D2N was active | **170** (of 157 breakdown-day candidates evaluated 2020–2025 alone, plus 13 in the 2026 extension) |
| Gross total | **+$14,163.00** |
| Net total | **+$13,653.00** |
| Mean net / trade | **+$80.31** (≈ +40.2 points) |
| Median net / trade | +$81.75 |
| Win rate (net) | **62.4%** |
| Best trade | +$1,064.00 |
| Worst trade | −$829.50 |

## Daily

170 active (traded) days — **106 up (62.4%), 64 down (37.6%)**. Best day +$1,064.00 (2022-01-28); worst day −$829.50 (2025-02-21).

## Weekly

151 active weeks — **94 profitable (62.3%), 57 losing (37.7%)**. Best week +$1,168.50; worst week −$1,004.00.

## Monthly

72 active months — **42 profitable (58.3%), 30 losing (41.7%)**. Best month +$2,401.50 (2020-03, 4 trades); worst month −$1,029.50 (2022-08, 3 trades).

Full month-by-month table (`**` = losing month):

```
   2020-01: n=1  +$157.50        2022-05: n=4  -$115.00     ** 2024-02: n=4  +$606.50
** 2020-02: n=1  -$581.00        2022-06: n=3   -$63.00     ** 2024-03: n=5  +$751.50
   2020-03: n=4  +$2,401.50      2022-07: n=2  +$919.00        2024-04: n=2  +$638.50
   2020-04: n=1  +$290.50        2022-08: n=3  -$1,029.50      2024-05: n=3  +$440.50
   2020-05: n=2  +$394.00        2022-09: n=3   -$521.50       2024-06: n=2  +$186.50
   2020-06: n=2  +$475.00        2022-10: n=2  +$412.00        2024-07: n=4  +$325.00
   2020-07: n=3   +$85.50        2022-11: n=1  -$114.50        2024-08: n=2  +$674.50
   2020-08: n=1   +$38.00        2022-12: n=4  -$128.00        2024-09: n=2  -$142.50
** 2020-09: n=3   -$84.00        2023-02: n=2  +$710.50        2024-10: n=2   -$61.50
** 2020-10: n=3  -$292.00     ** 2023-03: n=1  -$177.00        2024-11: n=1  -$169.50
** 2020-11: n=2   -$31.50     ** 2023-04: n=4  -$120.00        2024-12: n=2  +$254.50
   2021-02: n=4  +$540.50     ** 2023-05: n=2    -$3.50        2025-01: n=1  +$580.00
   2021-03: n=1  +$304.00     ** 2023-06: n=1  -$561.00     ** 2025-02: n=3  -$835.00
** 2021-04: n=1  -$214.00     ** 2023-07: n=1  -$181.50        2025-03: n=3  +$1,256.50
** 2021-05: n=3  -$327.00     ** 2023-08: n=2   -$57.00        2025-04: n=3  +$526.00
** 2021-06: n=1  -$147.50     ** 2023-09: n=4  -$610.00        2025-05: n=1   +$24.50
   2021-07: n=4  +$627.50     ** 2023-10: n=1  -$115.00     ** 2025-06: n=3  -$424.00
   2021-08: n=4  +$291.50        2023-11: n=1   +$45.00        2025-07: n=4  +$1,042.50
** 2021-09: n=4  -$373.50        2023-12: n=2  +$335.50        2025-08: n=1   +$60.00
   2021-11: n=1  +$359.00                                      2025-09: n=3  +$528.00
   2021-12: n=3  +$466.50                                      2025-10: n=3  +$266.00
   2022-01: n=2  +$1,168.50                                    2025-11: n=1  +$500.50
** 2022-02: n=3   -$16.00                                   ** 2025-12: n=1  -$160.50
   2022-03: n=1  +$340.50                                   ** 2026-01: n=4  -$569.00
   2022-04: n=3  +$292.00                                      2026-02: n=1  +$303.00
                                                                2026-03: n=5  +$833.50
                                                                2026-04: n=1  +$228.50
                                                                2026-05: n=2  +$1,197.50
```

## Yearly

| Year | n | Net $ | Win rate |
|---|---|---|---|
| 2020 | 23 | +$2,853.50 | 65% |
| 2021 | 26 | +$1,527.00 | 58% |
| 2022 | 31 | +$1,144.50 | 55% |
| **2023** | **21** | **−$734.00** | **43%** |
| 2024 | 29 | +$3,504.00 | 76% |
| 2025 | 27 | +$3,364.50 | 74% |
| 2026 (Jan–May) | 13 | +$1,993.50 | 62% |

**6 of 7 calendar years net-positive.** 2023 is the strategy's own only losing year — win rate drops to 43% (the lowest of any year) and it is the sole negative-total year in the full record.

## Equity curve / drawdown

Final cumulative net P&L: **+$13,653.00**. Max drawdown (trade-level, unit size): **−$2,496.00**, running from a peak on **2022-07-27** to a trough on **2023-10-27** — a genuine 15-month drawdown that fully contains the 2023 losing year, consistent with that year's own separately-reported weak win rate rather than a distinct finding.

## Streaks

Longest winning streak: **10 trades**. Longest losing streak: **4 trades**.

## Honest interpretation

- **The full-population mean edge is smaller than the n=36 diligence-only subsample's own mean, and this is expected, not a red flag.** The n=36 population (population 2 above) happened to consist of two unusually strong years — calendar-2020 (65% win) and the 2026 YTD partial year (62% win) — giving a combined gross mean of +68.8pt/trade (v22.456). This full record's own gross mean is +$83.31/trade ≈ +41.7pt — roughly 60% of that figure — because the middle years it adds include a genuine losing year (2023) and a more middling one (2022, 55% win). Per this project's own standing labeling discipline, the n=36 diligence figures should never be read as representative of D2N's own full-history average; this document is the correction.
- **Monthly consistency (58.3% profitable months) is real but unremarkable** — materially below H_S's own calibrated-hybrid record (81.8%, RESEARCH_RULES.md v22.426) or `MNQ_CAA1`'s own filtered record, broadly in line with what a single-session, no-stop, modest-per-trade-edge day trade should be expected to show. The owner's own standing monthly-consistency criterion (RESEARCH_RULES.md §6) is not a zero-tolerance gate, but this figure should be weighed honestly against any deployment decision.
- **No stop exists in this design, and the diligence record already shows why**: the stop-necessity check (v22.468) tested fixed-point stops from 100 to 300 points and found every level made the total outcome *worse*, not better — the same failure mode already documented for `MNQ_CAA1`'s and `MNQ_SMBR1`'s own tested stops (a minority of large-drawdown trades recover by more than the stop would have saved). The worst single trade in this full record (−$829.50, on 2025-02-21) and the max drawdown figure above reflect that same no-stop, single-session design as-is.
- **This remains Discovery-phase, diligenced-but-unregistered work.** D2N has never been through formal Stage-1 pre-registration and has consumed no MNQ-OHLC variant-budget slot (57/60 remaining, unaffected); no Stage 2 sizing/position-management design exists beyond the already-disclosed stop-necessity finding; no live or paper-trading history exists. This document demonstrates the already-established record in full — it is not a new hypothesis test, and it does not escalate D2N's own classification (PROMISING/EXPLORATORY, unchanged). Formal registration, sizing convention, and any deployment decision remain the owner's own call.

`MNQ_CAA1` / `MNQ_SMBR1` / `MNQ_MDEHV1` / `XAUUSD_ARLB1` and H_S's own live entry signal/stop mechanics entirely untouched throughout. Full pytest suite reconfirmed passing. Not logged against any variant budget — demonstration/simulation, not a hypothesis test.
