# PRE-REGISTRATION v23.196: long-term investing options for a small account (owner: "something promising to invest in")

Written 2026-10-23, before any of these numbers are computed.

**Scope.** Owner request, outside the intraday objective (§3). This is an investing study, labelled as engineering/descriptive. It is never pooled with the MNQ trading evidence.

**Data (no Yahoo).**
- FRED NASDAQ100 daily closes, 2005-01-03 to 2025-12-31 (`data/sealed_s4/fred_nasdaq100.csv`, retrieved earlier from FRED). This is a price index without dividends (the Nasdaq-100 yield is about 0.6-1%/yr; disclosed).
- Cash return: FRED DGS2 (2-year Treasury yield), as a disclosed proxy, because the T-bill series is unreachable today. A 0% cash version is also reported (conservative).
- Bitcoin perpetual funding: Binance, 2019-09 to 2025-12 (`data/btc_funding/`, owned).

**I1. Nasdaq-100, monthly decisions, end-of-month closes.** Three rules:
- **BH** buy and hold;
- **SMA10** (Faber 2007): hold the index if the month-end close > the 10-month SMA, else cash;
- **TSM12** (Moskowitz-Ooi-Pedersen 2012): hold if the 12-month return > the 12-month cash return, else cash.

Signals use only month-end data known at the decision; the switch happens at the next month's start. Cost: 0.1% per switch.

**I1 reports:**
- CAGR, volatility, max drawdown, Sharpe vs cash, worst 12 months;
- the same for the post-publication window (2008-2025 for SMA10, 2013-2025 for TSM12);
- the share of months invested.

No parameter search: one rule each, from the papers.

**I2. Savings plan.** Start $200 and add $20 at each month start, under BH and SMA10. For every start month with at least 10 years of data (2005-01 to 2015-12), report the 10-year end value vs total contributions: median, worst, best, and the share of windows that ended below contributions. The windows overlap and are descriptive.

**I3. Bitcoin cash-and-carry yield** (long spot, short perpetual; earns funding when funding is positive). Report the annualised funding income by calendar year:
- mean funding × 3 per day × 365;
- the share of negative-funding settlements;
- the worst 30-day funding sum.

Gross: no trading costs, spot-perp basis moves, platform risk or tax. Descriptive. The earlier Crypto-Majors program tested the tradable version (CRYPTO_BASIS1/2).

**Reading rule.** Nothing here is a trading edge claim. Results are reported as historical behaviour with their risks, for the owner's own decision.
