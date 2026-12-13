# CAA1-T path anatomy (limit entry, 1-15 minutes after fill; points; 2020-2025)
Trades 440 | win rate 56% | mean net +5.68
MAE  median -19.4 | p75 -35.5 | p90 -55.8   (winners median -10.1, losers -35.0)
MFE  median 25.9 | p75 47.6 | p90 70.9   (winners median 40.5, losers 14.6)
Winners that first dipped 5+ pt against: 67% | losers that were first 5+ pt in profit: 73%
Winners that first dipped 10+ pt against: 51% | losers that were first 10+ pt in profit: 60%
Winners that first dipped 20+ pt against: 26% | losers that were first 20+ pt in profit: 34%
Minute of the best point: median 9 (share at minutes 13-15: 31%) | minute of the worst point: median 6
Share of the final 15-min result kept vs the best point (winners): median 68%

Outcome by open P&L at minute 5 (net at minute 15):
    <= -10: n 120 | mean net at 15 -18.49 | win 28% | (exit at 5 instead: -25.72)
   -10..-3: n  54 | mean net at 15  -4.68 | win 43% | (exit at 5 instead:  -7.80)
    -3..+3: n  56 | mean net at 15  +1.30 | win 52% | (exit at 5 instead:  -0.68)
   +3..+10: n  61 | mean net at 15 +12.61 | win 69% | (exit at 5 instead:  +5.32)
    >= +10: n 149 | mean net at 15 +27.72 | win 80% | (exit at 5 instead: +27.49)

Trades positive at minute 15 (n 250): the extra move from minute 15 to 45 has mean -7.60 pt (median -2.50) | negative at 15: -1.25

# CAA1-T rules (parameters from 2020-22 paths: MAEp90 53.5, MAEmed 18.5, MFEmed 27.5 pt)

| Rule | 2020-22 total | 2023-25 total | Mean/trade | Win | Avg win | Avg loss | Max DD 2023-25 | Losing months | Adopt? |
|---|---|---|---|---|---|---|---|---|---|
| T0 hold 15 (frozen) | +1104 | +1396 | +5.68 | 56% | +30.9 | -26.3 | -236 | 21 | - |
| T1 catastrophe stop | +1197 | +1174 | +5.39 | 55% | +31.1 | -26.3 | -299 | 21 | no |
| T2 breakeven | +1195 | +1238 | +5.53 | 49% | +30.6 | -18.5 | -236 | 20 | no |
| T3 activated trail | +1271 | +1341 | +5.93 | 65% | +23.4 | -26.5 | -236 | 19 | no |
| T4 extend winners to 45 | +1419 | +1194 | +5.94 | 52% | +33.9 | -24.7 | -236 | 22 | no |
| T5 cut losers at min 5 | +834 | +1279 | +4.80 | 52% | +31.5 | -24.7 | -239 | 23 | no |
| T6 cut early + extend winners | +1141 | +1096 | +5.08 | 50% | +34.1 | -23.6 | -258 | 24 | no |
| T7 hold 30 | +1106 | +554 | +3.77 | 52% | +39.6 | -35.9 | -434 | 28 | no |

By year (mean pt/trade):
  T0 hold 15 (frozen): 2020 +0.8, 2021 +4.5, 2022 +8.5, 2023 +1.6, 2024 +4.7, 2025 +11.7
  T1 catastrophe stop: 2020 +0.5, 2021 +5.1, 2022 +9.2, 2023 -1.0, 2024 +6.3, 2025 +10.0
  T2 breakeven: 2020 -2.1, 2021 +6.1, 2022 +9.8, 2023 +2.2, 2024 +4.0, 2025 +9.8
  T3 activated trail: 2020 -3.2, 2021 +6.5, 2022 +10.9, 2023 +2.9, 2024 +3.6, 2025 +10.7
  T4 extend winners to 45: 2020 +1.2, 2021 +4.4, 2022 +11.9, 2023 +1.0, 2024 +3.5, 2025 +10.9
  T5 cut losers at min 5: 2020 -1.6, 2021 +3.8, 2022 +7.3, 2023 -0.7, 2024 +5.2, 2025 +12.0
  T6 cut early + extend winners: 2020 -0.7, 2021 +4.1, 2022 +10.1, 2023 -1.3, 2024 +4.2, 2025 +11.2
  T7 hold 30: 2020 +2.9, 2021 +1.2, 2022 +10.0, 2023 +1.6, 2024 -1.6, 2025 +6.8
