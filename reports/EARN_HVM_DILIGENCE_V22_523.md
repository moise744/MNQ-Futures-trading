# Diligence on the two new MNQ leads: EARN and HVM (v22.523, 2026-09-28)

Both leads are **MARGINAL, unregistered, frozen rules**. This report characterises them; no rule was changed.
- Scripts: `scripts/earn_diligence.py`, `scripts/hvm_diligence.py`, `scripts/intraday_book_with_new_leads.py`.
- Data: Databento MNQ 2020-25 plus MBO-reconstructed Jan-May 2026 minute bars; SEC EDGAR 8-K times; FRED VIX. No Yahoo data; MBO order-book data is not used as a signal.

## EARN: continuation after AAPL/AMZN/GOOGL/META/MSFT after-hours earnings
**Rule:** R = MNQ close 16:10 − close 15:59 on a day one of the five files an earnings 8-K between 16:00 and 16:35. Trade sign(R) from 16:10 to 16:54.

| Check | Result |
|---|---|
| Frozen rule, 2020-26 | n=81, **+13.4 pt net**, median +5.2, 57% win, p .041, bootstrap 95% CI +1.2 to +26.4 |
| **Confound: after-hours drift** | Continuation on ordinary days: **+0.1** (n=1,507). On earnings days, always-long +8.7 vs continuation **+14.9** (p .02). The effect is earnings-specific, not drift |
| Grid (reaction end 16:05/16:10/16:14 × exit 16:30/16:45/16:54/16:59) | **12/12 positive**, rising with hold time (+1.4 at 16:30 → +14 to +19 at 16:59). No isolated spike |
| Reaction size (terciles) | +16.6 / +10.1 / +13.6. No dose-response |
| Entry delay 1 / 2 / 5 min | +13.5 / +13.2 / +17.4. Tolerant; no speed requirement |
| Cost 1.0 / 2.5 / 4.0 | +13.9 / +12.4 / +10.9. Robust to wide after-hours spreads |
| Long vs short | Long +21.9 (p .02) vs short +4.8 (p .60) |
| Per ticker | AMZN +28.4, GOOGL +13.8, AAPL +11.3, MSFT +4.5, META +3.8. All positive |
| Per year | 2020 +2.3, 2021 +3.4, **2022 +41.2**, **2023 -10.1**, 2024 +18.9, 2025 +7.5, 2026 +44.1 (n=6) |
| Adverse / favourable excursion | Worst move against (MAE) median -30 pt, p90 -87. Best move for (MFE) median +39, p90 +125 |
| Stops | All hurt: 1×|R| +5.7, 2×|R| +9.3, 20 pt +1.1, 40 pt +9.4, 60 pt +10.5 vs none +13.4 |
| **Liquidity** | MNQ volume 16:10-16:54 on these days: median 26,600 contracts (426/min); **thinnest day 1,637 (≈37/min)** |

## HVM: morning momentum on high-VIX days
**Rule:** if prior-day FRED VIX > 20, trade sign(09:30 open → 11:59 close) from 11:59 to 15:59.

| Check | Result |
|---|---|
| Frozen rule, 2020-26 | n=582, **+13.7 pt net**, median +13.1, 56% win, p .024, bootstrap CI +2.8 to +26.3 |
| **Confound: afternoon drift** | On VIX>20 days, always-long afternoon +6.0 (p .30) vs momentum **+16.6 (p .004)**. On VIX≤20 days momentum is +0.9. Genuine regime-conditional momentum. 2022: long +0.2 vs momentum +17.6 |
| Grid (VIX 18/20/22/25 × signal end 11:00/11:30/12:00/12:30) | **16/16 positive**. Rises with the VIX threshold (+5 → +24). 12:00 is a mild local peak (+6.8 at 11:30, +13.7 at 12:00, +8.6 at 12:30), a disclosed sensitivity |
| Morning-move size | Small +17.2 / mid +16.2 / large +7.6. No dose-response in move size |
| Entry delay 1 / 5 / 15 min | +13.0 / +12.9 / +13.3. Fully tolerant |
| Cost 3 / 5 pt | +12.2 / +10.2 |
| Long vs short | Long +18.5 (p .035) vs short +7.8 (p .34) |
| Capitulation overlap | Excluding D2N/NDC2 days: **+12.9 (p .021, n=426)**. Not dependent on them |
| Per year | 2020 +11.3, 2021 -4.5, 2022 +17.0, 2023 -10.1, 2024 -7.2, 2025 +46.4, 2026 +55.0. Negative in the calm years with few high-VIX days |
| Adverse / favourable excursion | MAE median -61 pt, p10 -186. MFE median +68. Daily ATR median 254 |
| Stops (ATR20 multiples) | 0.25 ATR +7.9, 0.5 ATR +10.1, 1 ATR +13.7 (never hit). Stops don't help |
| Risk | 91 trades/yr; 19 of 56 trading months losing; worst month -880 pt (-$1,760 per MNQ); max drawdown -1,447 pt (-$2,894 per MNQ) |
| Liquidity | RTH afternoon. Not a constraint at retail size; NQ is also available |

## Portfolio fit (2021-2025, 1 MNQ contract per stream)
- Stream P&L:

  | Stream | $/yr | Trades/yr |
  |---|---|---|
  | D2N | 1,761 | 27 |
  | CAA1f | 1,109 | 82 |
  | Monday-RTH | 2,345 | 51 |
  | NDC2 | 3,729 | 36 |
  | **EARN** | **320** | 13 (2023 was a losing year) |
  | **HVM** | **1,769** | 76 |

- Monthly correlation:
  - **HVM–NDC2 0.49** (daily 0.38): they share high-volatility down-market days;
  - EARN–D2N 0.32; EARN–HVM 0.29;
  - everything else |r| ≤ 0.16.
- Existing 4-stream book: $8,945/yr, monthly Sharpe 0.64, 15/60 losing months, max drawdown -$2,812.
- **All 6 streams at equal size: $11,035/yr, monthly Sharpe 0.53 (lower), 16/60 losing months, max drawdown -$3,830 (deeper).** Bootstrap 12-month p5/p50/p95: $2.8k / $10.3k / $22.4k; P(loss year) 0.6%.
- **Implication:** adding HVM at full size mostly adds NDC2-like risk. Adding EARN adds little money. Both add P&L but reduce risk-adjusted return at equal weight.

## Risk management and scaling (engineering judgement, not tested rules)
1. **No stops for either strategy.** Every stop tested reduced expectancy. Risk is controlled by position size and the fixed time exit.
2. **Sizing by tail risk.**
   - HVM's p10 adverse move is ~186 pt ($372 per MNQ). At 1% risk per trade that implies about $37k of capital per MNQ contract.
   - EARN's p90 adverse move is ~87 pt ($174 per MNQ), about $17k per contract.
3. **Overlap rule.** When HVM and NDC2 point the same way on the same day, treat them as one position (cap the combined size), because they are 0.4-0.5 correlated.
4. **Scaling.**
   - HVM trades the liquid RTH afternoon: tens of MNQ, or NQ, are realistic.
   - EARN trades after hours: keep to ≤5% of the thinnest observed minute volume, i.e. **about 1-2 MNQ**, or consider NQ only after checking its own after-hours depth.
5. **Regime dependence.**
   - HVM only fires when VIX > 20 (≈91 days a year recently, far fewer in calm years), and was negative in the calm years 2021/23/24.
   - EARN depends on earnings seasons (4 clusters a year).

## Status
- Both remain **MARGINAL** and frozen.
- The decisive next check is an **independent era**: Dukascopy's Nasdaq-100 CFD minute data for 2012-2019 (downloading; throttled), with SEC 8-K times for 2011-2019 already fetched (`data/sec_earnings_8k/megacap5_8k_item202_2011_2019.csv`, 176 events).
- No variant budget consumed.
