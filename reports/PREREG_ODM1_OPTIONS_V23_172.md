# PREREG v23.172: ODM1 signal expressed with a bought option (capped loss, open upside); modelled prices

**Written 2026-10-18, before running.**

**Owner goal:** "if things go well I gain more, if not I lose, but small."

v23.171 showed that tight stops destroy the edges, because the winners often move against the entry first. A **long option** caps the loss at the premium without a stop, so the trade can survive early adverse moves.

## Data and a disclosed limitation
- **No historical option prices are owned** (no-purchase rule), so prices are **modelled** with Black-Scholes.
- Underlying:
  - era A: Dukascopy USATECH CFD 2012-19 (frozen-quote sessions dropped);
  - era B: MNQ 2020-25 (futures ≈ index; basis ignored).
- Volatility = the **prior day's CBOE VXN close** (point-in-time); rates 0; no skew.
- Real short-dated options usually carry implied volatility above what follows (the variance premium), so the base case is probably **optimistic**. Two stresses are reported: implied vol × 1.2 and × 1.5.
- **Label:** DATA-LIMITED, a modelled screen. A pass only justifies a real-data check (Databento OPRA free credit, owner decision, or demo-recorded prices).

## Trade
- **Signal:** frozen ODM1. |09:30 → 09:34 move| > the causal top tercile → direction. Entry at the 09:35 open price S0.
- **Option types (2 expiries × 3 strikes = 6 structures):**
  - Expiries:
    - **0DTE** (expiring at today's 16:00);
    - **1DTE** (expiring at tomorrow's 16:00).
  - Strikes, in the signal direction:
    - ATM;
    - 0.25% out of the money;
    - 0.5% out of the money.
- Time is measured in trading minutes: T = minutes / (252 × 390). For 1DTE, the extra overnight plus the next session count as 1 day.
- **Exit:** sell at the 15:59 close (0DTE is then nearly intrinsic; 1DTE keeps a day of time value).
- **Costs:** pay a 2% half-spread on buying and on selling (realistic for liquid QQQ options). A 5% stress is also reported.
- **Result per trade:** return on premium (%), loss ≥ −100%.

## Tests
**Pass (per structure; all required):**
1. mean return > 0 in both eras **and** in all 4 sub-periods (12-15 / 16-19 / 20-22 / 23-25), at the base cost;
2. above the 95th percentile of a **random-direction placebo** on the same days (does ODM1's direction add value beyond option convexity?);
3. still positive at implied vol × 1.2.

Holm across the 6 structures (one-sided t on per-trade return) is reported.

**Owner view (each structure):**
- win rate; average win and loss in %;
- the share of trades that double (≥ +100%);
- longest losing streak;
- a **$200-account simulation**: fixed $10 premium per trade, about 5% of the account; no compounding, no size-up after losses;
- yearly $ and worst drawdown.

**No rescue; no strike or expiry added after results.**
