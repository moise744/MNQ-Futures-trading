# MNQ_CAA1: all-angles study and operating plan (v22.532-533, 2026-09-28/29)

**The frozen signal is unchanged** (RESEARCH_RULES.md §25). Everything below is characterisation, execution, risk management and scaling.
- Scripts: `scripts/caa1_all_angles.py`, `scripts/caa2_overnight_absorption.py`.
- Data: Databento MNQ 1-minute, trade log `reports/mnq_caa1_filtered_trade_log_2020_2025.csv` (459 trades), path cache `reports/_intraday_cache/caa1_paths.pkl`. No MBO.

## The strategy in one paragraph
**Setup:** on days when the overnight range was small (causal bottom third), watch yesterday's regular-session high and low.
**Signal:** a 1-minute bar with heavy volume (causal top third) presses to within 10% of yesterday's range of that level without breaking it.
**Trade:** trade in the break direction (long at the high, short at the low) at that bar's close; exit 15 minutes later.
**Mechanism:** heavy volume pressing into an obvious level usually means the defenders of the level are about to give way. The traders who fade the level lose.

## What history says (2020-2025, 1 MNQ contract, after 1.5 pt costs)
| | |
|---|---|
| Trades | 459 (~76 a year) |
| Average trade | +6.1 pt (+$12) |
| Win rate | 56% (average win $64 / loss $54) |
| Profitable months / quarters / years | 74% / 74% / 5 of 6 (2023: -$6) |
| Max drawdown | -$568 |
| Fresh Jan-May 2026 replay | +2.0 pt/trade, n=31 (positive, too small to judge) |

## Angles examined

**Anatomy.**
- Within the 15 minutes, a trade typically moves 19 pt against and 26 pt in favour. The worst 10% move 56 pt against.
- 60% of signals fire 09:30-10:00.
- Every hour bucket is positive except 13:00 (n=14).
- By volatility: low-ATR days +3.6 pt, mid +7.9, high +6.8.

**Risk rules** (pre-registered; adoption required better Sharpe and shallower drawdown in BOTH blocks, total within 10%). **None adopted.**

| Rule | DEV total / Sharpe / max DD (pt) | VAL total / Sharpe / max DD (pt) |
|---|---|---|
| Plain (1 contract, every signal) | 1344 / 2.41 / -206 | 1474 / 2.54 / -282 |
| Volatility-scaled size | 1285 / 2.42 / -225 | 1348 / 2.44 / -335 |
| Max 1 trade/day | 906 / 2.12 / -202 | 1287 / 2.25 / -254 |
| Max 2 trades/day | identical to plain (never more than 2) | |
| Stop for the day after a loss | 960 / 2.14 / -184 | 1283 / 2.17 / -316 |
| Halve size in drawdown | 1041 / 1.94 / -232 | 1013 / 2.00 / -246 |

The plain rule is already the best risk-adjusted version. Earlier studies reached the same verdict on exits (~90 variants, v22.486) and entry filters (v22.487).

**Execution.**
- A limit order at the signal price fills 97-100% of the time within a minute.
- Net: DEV +5.2 vs market +4.0; VAL +6.1 vs +6.3.
- Equivalent performance at lower cost, so it is a reasonable way to execute. Entry must happen within about 1 minute: a 3-5 minute delay loses most of the edge (v22.490).

**Frequency extension, overnight session (new hypothesis CAA2-ETH, v22.533):**
- Same rule, prior RTH high/low, 18:00-09:29, cost 2.0: **NULL**.
- Gross -0.2 (DEV) / +1.5 (VAL); low-range variant +1.0 / +0.7.
- The edge belongs to the regular session. (A handful of overnight trades carry 10:xx timestamps, a likely time-zone quirk in the 2026 data; it does not affect the null.)

**Scaling.**
- Median MNQ volume per minute around signals: 3,699 contracts (10th percentile 1,582).
- Assumed square-root slippage model (disclosed assumption):

  | Contracts | Net per trade | $/yr |
  |---|---|---|
  | 1 | +6.1 | $930 |
  | 5 | +6.0 | $4,600 |
  | 10 | +6.0 | $9,100 |
  | 20 | +5.9 | $18,000 |
  | 50 | +5.7 | $43,800 |

- Liquidity is not the constraint at personal scale. 10 MNQ = 1 NQ contract (NQ is cheaper per unit of exposure).

**Monte Carlo** (10,000 simulated years from resampled weeks, 1 contract):
- P(losing 4-week month) 36%; P(losing year) 10.5%.
- One-year drawdown: median -$422, p95 -$937, **p99 -$1,225**.

## Operating plan (engineering judgement)
1. **Capital:** about **$6,000 per MNQ contract**, which keeps a 1-in-100-year drawdown under ~20% of the account. Expected ~15%/yr on that capital (historical, before live confirmation).
   - $12k → 2 contracts;
   - $30k → 5 contracts;
   - $60k → 10 contracts, or 1 NQ.
2. **Execution:** fully automated. Signal on the bar close, order within seconds (market, or a limit at the signal price). Exit exactly 15 minutes later. **No discretionary overrides.**
3. **Risk controls around the strategy** (no stops on the signal itself, which history says would hurt):
   - platform-level daily loss cap at ~3× the p90 trade loss (≈ -170 pt per contract per day);
   - hard maximum of 2 trades per day (never exceeded in history);
   - no trading on the rare days the feed or broker connection is unstable.
4. **Kill switch for live trading:** stop and review if, after 40 live trades, the average is below 0 with p < .10, or if live drawdown exceeds the historical p99 (-$1,225 per contract).
5. **Rollout:**
   - 2-3 months of automated paper trading on a live feed (~15-20 signals);
   - then 1 contract live;
   - scale 1 → 2 → 5 only after each stage matches history within its expected range.
6. **Monthly-consistency expectation:** roughly 1 month in 3-4 will lose; about 1 year in 10 may lose. It becomes smoother only when combined with other independent edges (D2N/NDC2, Monday-RTH).

## What would genuinely make it better (next steps)
- **The forward record itself.** The 2026 fresh replay (+2.0 pt, n=31) is weaker than history, so live confirmation matters more than any further backtest tweak.
- **A live data feed and a broker API.** This is the practical bottleneck, not research.

No variant budget consumed.
