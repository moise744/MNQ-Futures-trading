# OER1 diligence (v23.100): the overnight end-of-day reversal, tested from every side

Pre-registration: `reports/PREREG_OER1_DILIGENCE_V23_100.md`. Script: `scripts/oer1_diligence.py` (1,475 nights, MNQ 24h 2020-2025). Trades: `reports/oer1_trades_2020_2025.csv`. **The rule is frozen; nothing here changes OER1.**

**Bug caught and fixed before trusting any result:** the first run used exact-minute lookups. Thin overnight minutes (e.g. 03:00 in 2020) have no bar, so 363 nights (almost all of 2020) were silently dropped. Fixed: closes now use the last bar at or before the time, and entries/exits the first bar at or after it (≤ 15 minutes). The fixed run reproduces OER1 exactly: 843 trades, +7.59 pt.

## D1 Robustness: **below the pre-declared bar**
- **Grid:** 144 neighbouring settings (window 15/30/45/60 min × terciles/quartiles/quintiles × entry 16:00/16:05/16:15 × exit 03:00/06:00/08:00/09:30).
- **56% of cells are positive in both halves** (bar: 70%). The median cell is +3.89 pt.
- **OER1 ranks 14th of 144:** near the top, not isolated.
- The 30-minute window and the 09:30 exit are the strongest choices. Later entries (16:15) and an 08:00 exit are weaker.
- **Reading:** the idea is broadly positive, but OER1's exact setting is better than its typical neighbour. **The realistic expectation is about +4 pt per night, not +7.6.**

## D2 Placebos: **pass, with a mechanism clue**
- **Real vs random direction:** +7.59 vs the random 95th percentile of +6.64 → beats random.
- **Earlier windows reverse the other way:** fading 13:59-14:29 loses −8.5 pt, and fading 14:29-14:59 loses −4.1 pt. The effect is specific to the end of the day.
- **Previous day's last half hour:** +4.85 pt (weaker; 2023-25 only +1.9).
- **Which part of the last half hour carries it:** 15:50-15:59 (the closing-auction window, when NYSE/Nasdaq closing imbalances are published) +3.85 pt, positive in both halves. 15:29-15:49 −0.22 (sign flips).
- → **The closing-auction minutes do the work.** This suggests a new mechanism hypothesis: closing-auction (market-on-close) order imbalances are temporary pressure that is undone overnight. It is not yet tested; a variant would be a new candidate.

## D3 Path risk
- **Overnight MAE:** median −71 pt; worst 10% −220; worst 1% −440 pt (−$880 on 1 micro).
- **Every catastrophe stop (50 / 75 / 100 / 150 pt) makes it worse:** net +2.0 to +4.0 vs +7.59, and negative in 2020-22. The overnight path is noisy before the reversal arrives.
- → No stop; size small instead.

## D4 Where it lives
- **Long side** (buying after a strong down last half hour): **+15.55 pt** vs **+4.50 for buying every night** → excess about +11.
- **Short side:** −0.93 vs −8.50 for shorting every night → excess about +7.6. **Both sides beat the drift baseline;** the shorts lose in absolute terms because of the 2023-25 bull drift.
- **Weekday:** Friday nights +21.2 (n 147) vs Mon-Thu +4.7 (n 696). The weekend carries a lot, and so does gap risk.
- **Close vs the day:** a last half hour that goes **against** the day's direction +12.9 (n 432) vs with it +2.1.
- **VIX:** low +5.0, mid +6.2, high +11.6.
- **Nights before a CPI/payrolls morning:** +31.2 (n 66) vs +5.6 on other nights.
- **By year:** 2020 +11.6, 2021 +1.4, 2022 +7.5, 2023 +4.6, 2024 −0.6, 2025 +21.7.

## D5 Costs
Net +7.59 / +6.59 / +5.59 / +3.59 pt at 2 / 3 / 4 / 6 pt costs. Robust to costs.

## D6 Capital and income (Monte Carlo, 10,000 years, 1 micro)
| | Median $/yr | $ per trading day | P(losing year) | 1-yr DD p99 | Capital for p99 DD ≤ 20% |
|---|---|---|---|---|---|
| As backtested | $2,090 | $8.36 | 27% | −$6,861 | about $34,000 |
| Half edge (realistic) | $1,025 | $4.10 | 38% | −$7,698 | about $38,500 |

## D7 Portfolio fit
Daily P&L correlation with CAA1: **0.000**. A genuinely independent stream.

## Verdict
- **Real-looking, but fragile.** It beats random entries; the effect is specific to the end of the day; it is carried by the closing-auction minutes; it beats the drift on both sides; it survives costs; and it is independent of CAA1. The S2 2026 sign check passed (v23.99).
- **Fails the pre-declared robustness bar** (56% < 70%). Under the decision rule, **OER1 is downgraded from PROMISING to MARGINAL** (fragile parameters; realistic edge about half the backtest).
- The mechanism is still unresolved; the leading clue is closing-auction imbalance.
- **For the owner's income goal:** about $4-8 per trading day per micro is plausible, but it needs about $35k of capital to survive the drawdowns safely. It does not fit a $200-500 account on MNQ.
- **Next useful step:** a forward record (S1). The closing-auction variant (fade the 15:50-15:59 move) is logged as a new idea for forward testing only.

## Auction-size mechanism probe (v23.110; pre-registered `reports/PREREG_OER1_AUCTION_SIZE_V23_110.md`): NOT supported
- **Big-closing-auction nights vs others:**

  | Night type | n | Mean pt | Other nights |
  |---|---|---|---|
  | Month-end | 44 | +8.8 | +7.5 |
  | Quarter-end | 9 | +54.3 | +7.1 |
  | Quad witching | 14 | +23.3 | +7.3 |
  | Russell reconstitution | 3 | −42.8 | +7.8 |
  | **All big days (BIG)** | **60** | **+9.1** | **+7.5** (p .93) |

- **BIG vs other by half:** 2020-22 +20.2 vs +4.8; **2023-25 −1.2 vs +9.7** (reversed).
- The quarter-end and quad-witching numbers look large but rest on 9-14 nights.
- **Reading:** the prediction "bigger closing auction → bigger overnight reversal" is not supported consistently. The OER1 mechanism stays UNRESOLVED.
