# CAA1 regime and slippage stress test (limit entry, net pt per trade, 2020-2025, 440 trades)
Breakeven extra slippage per side = mean / 2 (a round trip pays slippage twice).

| Regime | Bucket | n | Mean net pt | Win | Breakeven extra slip/side |
|---|---|---|---|---|---|
| VIX (prior day) | <17 | 182 | +4.90 | 57% | 2.45 pt |
| VIX (prior day) | 17-23 | 166 | +6.82 | 56% | 3.41 pt |
| VIX (prior day) | >23 | 92 | +5.19 | 54% | 2.60 pt |
| Volatility (20d ATR pctile) | low | 144 | +5.12 | 57% | 2.56 pt |
| Volatility (20d ATR pctile) | mid | 140 | +4.66 | 53% | 2.33 pt |
| Volatility (20d ATR pctile) | high | 148 | +7.69 | 59% | 3.84 pt |
| Trend (20d return) | down-trend | 114 | +7.24 | 59% | 3.62 pt |
| Trend (20d return) | up-trend | 326 | +5.14 | 55% | 2.57 pt |
| Trade vs trend | against trend | 201 | +8.98 | 54% | 4.49 pt |
| Trade vs trend | with trend | 239 | +2.91 | 58% | 1.46 pt |
| Entry-minute volume | low | 145 | +0.57 | 51% | 0.28 pt |
| Entry-minute volume | mid | 144 | +7.53 | 60% | 3.76 pt |
| Entry-minute volume | high | 144 | +8.71 | 57% | 4.36 pt |
| Clustered (signal < 60 min before) | clustered | 18 | +14.46 | 61% | 7.23 pt |
| Clustered (signal < 60 min before) | isolated | 422 | +5.31 | 56% | 2.65 pt |

All trades: mean +5.68, breakeven extra slip 2.84 pt/side. REALISTIC mean +3.04 -> breakeven extra slip about 1.5 pt/side.
