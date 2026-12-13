# PREREG v23.115: Small losses, bigger winners? An exit-method study and a $100-account crypto check

**Written 2026-10-14, before running.** Owner mission: find an evidence-supported strategy that cuts losers with a stop and lets winners run; it must be tradable with about $100 and a $10-20 maximum total loss.

## 0. What already exists (not repeated)
- **Entries.** Over 300 price-only rules have been screened. The 24-rule two-era library (v23.94: breakouts, failed breakouts, pullbacks, volatility expansion such as NR7/inside-day ORB, RSI/Bollinger/VWAP reversals) passed **0/24**. The surviving entries are:
  - CAA1: frozen, NOT touched here;
  - ODM1: opening-auction momentum, two-era, PROMISING;
  - NQES1: a pair trade, not usable with $100.
- **Exits already studied:**
  - v22.486-507: about 90 exit variants on D2N/CAA1; none beat the registered exits.
  - v23.49: 8 CAA1 exits; none beat the 15-minute exit.
  - v23.92: CAA1 with a small fixed stop loses; it needs 30-40 points of room.
  - v23.107: ODM1 trailing, breakeven and 2R exits all fell below the 15:59 exit. Those three variants were looked at on both eras, so **era B is not untouched for them (disclosed)**.

## 1. Part A: exit methods on ODM1 entries
**Entry (frozen ODM1):**
- Signal: M = 09:30 open → 09:34 close, in bp.
- Trade only if |M| is above the causal prior-250-session 2/3 quantile.
- Follow the direction of M; enter at the 09:35 open.

**Data:** era A = USATECH CFD 2012-2019 (development); era B = MNQ 2020-2025 (validation).

**Risk unit R:** s × the median of the prior 20 sessions' RTH range (high − low, in bp). Causal. s ∈ {0.25, 0.5}.

**Bar rules (1-minute bars):**
- Stops are checked before targets inside a bar (conservative).
- A stop gapped through fills at the bar open.
- A target fills only if the bar's high (or low, for shorts) goes **strictly beyond** it.
- Every exit is forced at the 15:59 close.

**Exit variants (21, fixed now):**

| Group | Variants | Count |
|---|---|---|
| A | Stop s × target {1, 1.5, 2, 3} R | 8 |
| B1 | Stop s, then a trail at the best close − 1R once the trade reaches +1R | 2 |
| B2 | Stop s, then a trail at the 15-bar low (or high, for shorts) once the trade reaches +1R | 2 |
| C | Stop s only, no target | 2 |
| D | No stop; time exit at 10:30 / 11:00 / 12:00 / 13:30 / 15:59 | 5 (15:59 = frozen ODM1 baseline) |
| E | Stop s; half off at +1R, then the stop moves to breakeven on the rest | 2 |

**Costs:** era A 0.942 bp; era B 1.5 MNQ points. Partial exits pay no extra cost (micro contracts scale linearly).

**Selection:**
- Rank on **era A only**, by mean net bp per trade.
- The top variant is then compared with the baseline on era B **once**: a paired one-sided t-test, chosen minus baseline, p < .05, with era B net > 0.
- All 21 variants are reported on both eras.
- Trials = 21 (DSR-style caution).

**Path measures, per trade:** MFE and MAE (in bp and R), time to first profit after costs, time to MFE, giveback (MFE − final), and whether the stop or the +1R / +2R level comes first.

## 2. Part B: crypto spot for a $100 account (US-open momentum on BTC)
**Hypothesis:** BTC's own move in the first 5 minutes of the US cash open (09:30-09:34 NY, US-flow driven, e.g. ETFs and US desks) continues to the US close. It is the ODM1 mechanism on another asset.

**Disproof:** net ≤ 0, or the effect is absent in either period.

**Data:** Binance BTCUSDT perpetual 1-minute 2020-2025. This is a proxy for the spot price; spot and perpetual prices differ by a few bp.

**Rule:**
- |M| above the causal top tercile → follow from the 09:35 open to the 15:59 close (NY time).
- Every day of the week; US holidays are kept (BTC trades anyway).

**Costs:** spot taker 0.10% per side + 1 bp slippage per side = **22 bp round trip**. Gross is also reported.

**Periods:**
- development 2020-2022;
- validation 2023-2025, run once only if development passes (net > 0 and one-sided p < .10).

The Part A exit grid is applied to BTC only if validation passes.

## 3. $100 feasibility (reported for any survivor)
Minimum size, dollar risk at the R stop, fees, whether $10-20 total loss allows at least 10 consecutive full losses, and access from Rwanda (BNR crypto caveat; CFD broker regulation).

**No rescue.** No new variants after the results are seen.
