# Event-timed MNQ scalps (v22.510, 2026-09-28)

**Why:** chart setups are exhausted (v22.508 matrix, v22.509 WSGTA). This screen tests scheduled events with a known clock at the **minute scale**. Earlier event work (CPI/NFP gap v22.45, pre/post-FOMC drift, mega-cap spillover v22.143) used only day-scale horizons. No MBO data.

**Pre-registered family** (`scripts/event_scalp_family.py`):
- For each event, measure the initial reaction, then trade continuation (or fade, its mirror) to a fixed horizon.
- Cost 1.5 pt, with 2.5 pt shown as a news-spread sensitivity.
- Split: DEV 2020-22, VAL 2023-25.
- Events:
  - 08:30 high-importance releases → 08:45 and → 09:29;
  - 10:00 releases (ISM, JOLTS, CB confidence, home sales) → 10:15;
  - FOMC decision 14:00 → 14:29;
  - FOMC press conference → 15:29;
  - closing window 15:49 → 15:59;
  - mega-cap after-hours earnings → 16:54;
  - plus "big reaction" subsets for the releases and FOMC.
- Calendar: investing.com export (2020-2024; times ET+5h). FOMC: 50 scheduled meetings 2020-Apr 2026.
- Two changes made before any results were seen, both data-availability fixes:
  - The FOMC list was re-parsed and late-2025/2026 meetings were added from the Fed calendar.
  - The earnings reaction window moved to 16:10 because of the pre-mid-2021 CME 16:15-16:30 halt.

**Result: none of 10 survives (Holm ≥ .87).**
- Releases: 08:30 fade -2.7/-1.5 pt, not significant; 10:00 flips sign between blocks.
- FOMC: underpowered (n=23-24 per block), no significance.
- Closing window: ~0.

**The one lead: mega-cap earnings reaction continuation** (MNQ's 15:59→16:10 move, continued to 16:54). DEV +9.5, VAL +16.6 pt, same sign, n=23/28, not significant.

**Out-of-sample test on SEC EDGAR data** (`scripts/earnings_reaction_scalp_oos.py`):
- Data: official 8-K Item 2.02 acceptance times for the 10 largest Nasdaq-100 names, 2020-2026, 299 filings → `data/sec_earnings_8k/`.
- (a) Frozen E7 rule:
  - Original 5 names (AAPL AMZN GOOGL META MSFT) 2020-23: +11.2 gross.
  - **Same names 2024-26 (unseen period): +20.9 gross, 61% win, p .08, n=31.**
  - **New names (NVDA AVGO TSLA COST NFLX) on days without an original-name report: +0.5, n=92.** Per name: NVDA +5.6 (76% win), COST +8.6, NFLX +5.5, AVGO -7.0, TSLA -10.5.
  - Original names, all years: +14.9 pt (n=81, p .023); by year +3.8, +4.9, +42.7, -8.6, +20.4, +9.0, +45.6 (2026, n=6).
  - 2022 contributes about half the total; excluding 2022 the mean is about +9 pt.
- (b) Anchored to the actual filing minute: gross +3.3 / +3.0 / +13.7 (IN / new names / new period), none significant.

**Mechanism** (named loser): the index future reprices on a heavyweight's earnings only gradually after hours, when liquidity is thin. Participants who do not trade the 16:00-17:00 window, or who reprice the index slowly, lose to those who follow the initial move. The effect should be largest for the largest index weights, which is consistent with where it was found.

**Classification: MARGINAL (stronger end).**
- For: holds in the unseen 2024-26 period for the original names; positive in 6 of 7 years; +15 pt per trade is well above cost.
- Against: fails to transfer to the held-out names as a group; ~12 trades a year; half of the P&L comes from 2022; after-hours fills are thinner (cost uncertainty).
- Frozen for forward testing (next earnings season: late Oct 2026).

No variant budget consumed.
