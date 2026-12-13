# PRE-REGISTRATION OPT-2: systematic near-ATM 1-day S&P option buying, Nanos-sized ($10 max loss)

Written 2026-11-05, before any OPT-2 number. Owner program: defined-risk options, max loss $10 per trade incl. fees, asymmetric payoff.

**Why this design:** no historical option chains are owned (no purchases). CBOE's VIX1D (free, from 2023-04-24 on a live basis; earlier values are back-calculated and excluded) measures the 1-day implied volatility of SPX options. A near-ATM 1-day option can therefore be priced from it historically. Calibration already measured (descriptive, 886 days 2023-04 → 2026-11): realised 1-day RMS / VIX1D-implied = 1.02, and E|r| / implied = 0.90 (fat tails). On the snapshot of 2026-11-04 the real XSP 1-day ATM IV was 14.0% vs VIX1D 12.08, a factor κ = 1.16.

**Instrument model:** Cboe Nanos (S&P 500 / 10, $1 multiplier, cash-settled, European). An ATM 1-day Nanos option costs about $2-4, so it fits the $10 cap. Fees: $0.115 per contract (entry; no exit trade, cash settlement). Spread: buy at model price × 1.05 (half-spread 5%; Nanos are thinly traded, so this is likely optimistic and is stress-tested at 10%).

**Pricing:** Black-Scholes, σ = κ × VIX1D(close t) / 100, T = 1/252, r = 4%, forward = SPX(t)/10 (FRED SP500). Base κ = 1.16 (the measured snapshot factor, conservative); κ = 1.00 reported as optimistic. Payoff at the SPX close on the next trading day (FRED SP500).

**Strategies (decided now):**
1. C_ALL: buy the ATM call every day.
2. P_ALL: buy the ATM put every day.
3. STR_ALL: buy the ATM straddle every day.
4. C_CHEAP: ATM call only when VIX1D / VIX is below its causal 1/3 quantile (prior 120 days); short-dated vol "cheap".
5. STR_CHEAP: ATM straddle under the same condition.
6. C_DOWN: ATM call after an S&P down day of at least −1% (rebound idea).
7. TREND: ATM call if the S&P is above its 20-day average, otherwise the ATM put.
8. STR_BIG: ATM straddle after a day with |S&P move| ≥ 1.5% (volatility clustering).

**Split:** development 2023-04-24 to 2024-12-31; out-of-sample test 2025-01-01 to 2026-11-03 (latest possible outcome). Parameters are fixed above, so the development period only reports, it selects nothing.

**Pass bar (κ = 1.16):** EV per trade > 0 in development AND in test, test bootstrap one-sided p < .05, Holm over the 8 strategies. Also must stay > 0 at κ = 1.16 with a 10% half-spread.

**Reported:** EV in $ and % of cost, P(profit), average win and loss, R:R, longest losing streak, and the $500 account path at one trade per signal day (cost ≤ $10).

**No rescue:** no other condition or threshold is tried if all fail. Anything that passes goes to forward paper trading with real Nanos/XSP quotes collected daily.
