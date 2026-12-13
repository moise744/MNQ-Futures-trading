# CAA1 scaling and income model (limit entry, 1 MNQ = $2/pt; Monte Carlo of 10,000 years from 2020-2025 weeks)
Trades/yr about 79; backtest mean +5.68 pt/trade; REALISTIC scenario shifts each trade by -2.64 pt (mean +3.04).

## BACKTEST edge: per contract
Year: median $892 | p5 $-260 | p95 $2,087 | P(losing year) 10.6%
Month (4 weeks): mean $69 | P(losing month) 36.4% | typical worst month in a year $-231 | Week: P(losing week) 27.0%
1-year max drawdown: median $-396 | p95 $-862 | p99 $-1,155

| Contracts | Extra slip/side | Median $/yr | Median $/month | p5 year | p99 1-yr drawdown | Capital (p99 DD <= 20%) | Return on that capital |
|---|---|---|---|---|---|---|---|
| 1 | 0.00 pt | $882 | $73 | $-286 | $-1,171 | $5,857 | 15% |
| 2 | 0.04 pt | $1,721 | $143 | $-587 | $-2,420 | $12,098 | 14% |
| 3 | 0.05 pt | $2,624 | $219 | $-750 | $-3,452 | $17,258 | 15% |
| 5 | 0.06 pt | $4,372 | $364 | $-1,409 | $-5,763 | $28,816 | 15% |
| 10 | 0.09 pt | $8,481 | $707 | $-2,723 | $-11,586 | $57,931 | 15% |
| 20 | 0.13 pt | $16,837 | $1,403 | $-5,967 | $-23,403 | $117,015 | 14% |

## REALISTIC edge: per contract
Year: median $483 | p5 $-665 | p95 $1,710 | P(losing year) 24.6%
Month (4 weeks): mean $38 | P(losing month) 43.1% | typical worst month in a year $-265 | Week: P(losing week) 31.6%
1-year max drawdown: median $-488 | p95 $-1,111 | p99 $-1,486

| Contracts | Extra slip/side | Median $/yr | Median $/month | p5 year | p99 1-yr drawdown | Capital (p99 DD <= 20%) | Return on that capital |
|---|---|---|---|---|---|---|---|
| 1 | 0.00 pt | $463 | $39 | $-655 | $-1,426 | $7,132 | 6% |
| 2 | 0.04 pt | $914 | $76 | $-1,362 | $-2,884 | $14,418 | 6% |
| 3 | 0.05 pt | $1,335 | $111 | $-2,062 | $-4,413 | $22,066 | 6% |
| 5 | 0.06 pt | $2,237 | $186 | $-3,530 | $-7,435 | $37,175 | 6% |
| 10 | 0.09 pt | $4,300 | $358 | $-7,215 | $-14,943 | $74,717 | 6% |
| 20 | 0.13 pt | $8,731 | $728 | $-14,398 | $-29,509 | $147,547 | 6% |

## Loss caps (1 contract, $): total / max drawdown by half (H1 2020-22, H2 2023-25)
- none: H1 $2,209 / DD $-481 | H2 $2,792 / DD $-472
- daily cap $100: H1 $2,304 / DD $-412 | H2 $2,608 / DD $-472
- daily cap $150: H1 $2,346 / DD $-412 | H2 $2,660 / DD $-472
- weekly cap $200: H1 $2,155 / DD $-506 | H2 $2,816 / DD $-360
- weekly cap $300: H1 $2,116 / DD $-574 | H2 $2,593 / DD $-461

## CAA1 + D2N (1 contract each, backtest), monthly 2020-06..2025-12
- CAA1 alone: total $5,001, losing months 21/67, worst month $-354, max DD $-381
- D2N alone: total $8,997, losing months 28/67, worst month $-1,030, max DD $-2,496
- CAA1 + D2N: total $13,998, losing months 26/67, worst month $-715, max DD $-1,859
- monthly correlation CAA1 vs D2N: +0.02
