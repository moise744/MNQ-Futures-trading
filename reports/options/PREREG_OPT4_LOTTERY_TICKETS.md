# PREREG OPT-4: "lottery tickets", cheap far out-of-the-money index options (owner 2026-12-11)

Written before results. Owner: "lose $50, but when I win, win like $1,000"; "look in others, even like options".
Question: how often does a cheap OTM call or put on the Nasdaq-100 (QQQ/NDX) or S&P 500 (SPY/SPX) pay 10× or 20× its
price, and is the expected value positive after a realistic purchase price?

## Data
- Underlying: FRED NASDAQ100 daily close (2009-09 → 2026-11, aligned with Cboe VXN) and FRED SP500 (2016-11 → 2026-11,
  with Cboe VIX). Vol index = prior close known at the purchase close.
- Purchase price: Black-Scholes at the vol index, multiplied by a real-market ratio measured on the one real Cboe chain
  we own (QQQ and SPY, close of 2026-11-04): ask price / Black-Scholes(vol index), by strike distance and expiry. This
  carries the real smile, term structure and spread into the history. One snapshot only: a stated limitation
  (DATA-LIMITED); the result is reported at the calibrated ratio and at ±25%.
- Fees: IBKR $0.70 per contract on a $50 ticket ≈ 1.4% of the premium.

## Grid (frozen)
- Call and put; expiry 1, 5 and 21 trading days; strike k = 1.0, 1.5, 2.0, 2.5, 3.0 standard deviations OTM
  (k × vol index × √(days/252) in log terms). 2 × 3 × 5 = 30 cells per index, 60 in all.
- Bought at the close, held to expiry; payoff from the expiry close. Non-overlapping tickets (one per expiry period).
- Reported per cell: price, P(payoff ≥ 10× and ≥ 20× the price), expected value as % of the price, longest losing run,
  "$1,000 wins per $50 ticket" frequency.

## Periods and pass rule
- Discovery: NDX 2009-2019, SPX 2016-2019. A cell is interesting if EV > 0 with a bootstrap one-sided p < .05 (BH across
  the 60 cells, q < .10) and EV > 0 also at a 25% higher price.
- Interesting cells get one check on 2020-2026 (rules unchanged): EV > 0, one-sided p < .05 (Holm).

## Counterparty block (§37)
- Who sells these tickets: option market makers and income funds selling wings; they charge for crash/boom insurance.
- Why the buyer could win: if the market under-prices large moves (fat tails) in a wing, e.g. upside calls in a
  rising market (the November 2026 snapshot hinted at cheap S&P call wings, OPT-1).
- What makes the seller wrong: a sustained trend or a crash bigger than implied.
- Prediction a noise pattern would not make: positive EV concentrated in one wing (calls in up-trending years,
  puts in crash years) and robust to the price markup; otherwise the documented negative EV of OTM buying (OPT-1/2).
- Execution: end-of-day purchase at the ask, cash-settled or exercised at expiry; no intraday timing.

## Amendment 1 (after the discovery print, before any check-period computation): calibration ARTIFACT
The first run applied the snapshot's price ratio (ask / Black-Scholes at the vol index) to all history. On 2026-11-04 the
30-day VIX (20.8) sat far above the very short-dated implied vols (about 11-12%, the post-election drop noted in OPT-1),
so ratios as low as 0.03-0.11 were carried into 2016-2019 and made far-OTM tickets look absurdly cheap. Every
"interesting" cell sits where the ratio is < 1: an artifact of a one-day, atypical calibration, not a market effect. The
price-ratio results are withdrawn (Artifact note). Replacement, which needs no transfer of one day's price level:
- **Break-even implied vol.** For each cell, solve the implied-vol multiplier m* (relative to the vol index) at which
  buying every ticket at Black-Scholes(m* × vol index) plus the fee has zero expected value over the period.
- **Market comparison.** The real ask-implied vol at that strike distance in the 2026-11-04 chain, divided by that day's
  vol index (m_mkt). A ticket would have been worth buying only if the market charges less than break-even (m_mkt < m*).
- Reported per cell; no cell is "interesting" unless m_mkt < m* by at least 25% in BOTH the NDX and SPX versions of the
  same wing. Check period still untouched.
