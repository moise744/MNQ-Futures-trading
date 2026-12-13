# PRE-REGISTRATION OPT-3: sell defined-risk 1-day S&P credit spreads / iron condors every day (XSP model) (2026-11-28)

**Owner (2026-11-28):** "I want to risk but earn money every day... find all possible ways."

**Why this family:**
- The only structure that wins on most days is selling short-dated insurance with a capped loss.
- Owned evidence says option buyers pay a premium: VXN > realised in 81.5% of months (v24.27); ATM buyers lose (OPT-2).
- Selling OTM spreads daily has never been tested here. New family.

Written before any OPT-3 number.

## Counterparty block (§37)

| Question | Answer |
|---|---|
| Statistical | Does a daily defined-risk credit spread have positive net expectancy? |
| Economic | Hedgers and lottery-seekers overpay for short-dated tail protection and upside (the variance risk premium) |
| Counterparty | Buyers of 1-day wings (portfolio hedgers, retail 0DTE/1DTE buyers) |
| What makes them right | Fat tails: realised 1-day moves are fat-tailed (E\|r\|/RMS 0.90 with big outliers), so wings can be fairly priced or underpriced |
| Prediction a noise pattern would not make | The put side (where hedging demand is) pays more than the call side (CS1 < PS1) |
| Execution | XSP (S&P/10, $100 multiplier, cash-settled, European); open at the close, expiry the next close |

## Model (DATA-LIMITED: no historical chains owned)

- **Pricing:** Black-Scholes, σ = κ × VIX1D(close)/100, T = 1/252, r = 4%, F = SP500/10 (FRED).
- **Base κ = 0.92** (the level that matches the real 4 Nov 2026 quote; for a seller a lower κ is conservative). Also reported: κ 0.85 (stress) and 1.00.
- **Flat-vol caveat:** skew is ignored. That probably understates put premium and overstates call premium; disclosed.
- **Expected move:** EM = κ × VIX1D/100 × F × √(1/252). Strikes rounded to the $1 XSP grid.
- **Fills:** sold legs at model − max(5% × model, $0.02); bought legs at model + the same. Fees $0.0065 per share per leg (= $0.65 per contract); cash settlement, no exit fee.
- **R:** P&L ÷ max loss (width − credit). Dollars at 1 contract = × 100.

## Strategies (frozen)

| ID | Structure |
|---|---|
| **IC1** | Iron condor: short ±1.0 EM, long ±2.0 EM |
| **IC2** | Iron condor: short ±0.5 EM, long ±1.5 EM |
| **PS1** | Put credit spread: short −1.0 EM, long −2.0 EM |
| **CS1** | Call credit spread: short +1.0 EM, long +2.0 EM (mirror control) |

## Split

- **Development:** 2023-04-24 → 2024-12-31.
- **Test:** 2025-01-01 → the latest FRED close.
- **Disclosed:** OPT-2 printed ATM straddle results for the test years, which mirror an ATM seller's result. OPT-3's OTM structures differ, but the test is not untouched for the VRP question. **A pass goes to forward paper trading with real quotes only** (the daily chain collector).

## Pass bar (κ 0.92, 5%)

- mean R > 0 in development AND test;
- test one-sided p < .05;
- Holm over 4;
- still > 0 at κ 0.85 or with a 10% half-spread.

**Reported:**
- **daily win rate** (the owner's metric);
- average win/loss;
- worst day;
- the longest losing run;
- max drawdown;
- winning months;
- $ per month at 1 contract.

## No rescue

Strikes, κ, costs and the split are frozen.
