# "What are we missing?" review #3 (RESEARCH_RULES.md §30), 2026-10-02

**Why now:** milestones since review #2 (v23.24).
- The owner fixed **no data purchases** (v23.35).
- Five 2020s patterns have now failed their sealed/independent-era test: HVM, NFPR1, NDC2, VXO1, HVMOM. V1DM1 also failed S2.
- FSV1 was downgraded (it does not generalise across stocks).
- CAA1 passed a joint 81-cell robustness grid.
- Fourteen discovery screens since review #2 (v23.25-v23.42).

## Screens since review #2
| Area | Result |
|---|---|
| FINRA short volume (FSV) | Overnight effect real-looking; next-session effect mega-cap-only -> MARGINAL |
| Fed liquidity (RRP/TGA), Bitcoin weekend and minute shocks, earnings next day, FOMC cycle, VVIX, London close, settlement opens | NULL |
| VIX expiry opening continuation (VXO1), high-VIX momentum (HVMOM) | REJECTED on S3 |
| VIX1D range forecast (V1DM1) | Strong in discovery, REJECTED on S2 |
| CAA1 | Free era test impossible (CFD-volume proxy failed calibration); robustness grid PASS; realistic about +3 pt/trade |

## The ten questions
1. **Information not measured:** sub-minute reactions (bar resolution); intraday options flow and 0DTE positioning (only VIX1D is free, and it failed S2); true breadth (blocked); consensus forecasts.
2. **Participants not observed:** market makers and HFT in the first seconds; 0DTE dealers; who is behind the FINRA short-volume tilt.
3. **Historically unavailable (now permanently, given the no-purchase rule):** futures volume before 2020; sub-minute trades; option chains; breadth; consensus.
4. **Not PIT-reconstructed:** WALCL (FRED unreachable lately; retry); VIX1D before launch (correctly excluded).
5. **Horizons ignored:** sub-minute only (needs data).
6. **Interactions not tried:** CAA1 × FSV state; CAA1 × VIX1D (V1DM1 rejected, so low value).
7. **States not tried:** few remain with free PIT data.
8. **Execution information missing:** queue position for limit fills (CAA1 limit model is conservative).
9. **Past validated edges' information:** order flow, options positioning and insider flow. All of these are either MBO (excluded), paid, or ended (insider data ends in 2024; a free SEC EDGAR refresh is possible).
10. **Framework assumptions that could suppress discovery:** the strict sealed-set rule leaves every candidate at Level 1. That is correct, not suppression: the five era failures show the sealed layer is what stops false edges. Exploring S3 with two-era discovery remains open for new price-only families.

## Manufacturing check
- Every sealed spend was pre-registered, with power stated.
- The two calibration failures (D2N-T, CAA1-C) were respected and not bent.
- One post-hoc lead (VXO1) was frozen and then rejected.
- No candidate was promoted on inspected data.

## Conclusion (A-E), in the layers tested with free/owned data
- **B/C, not A or D.** Real effects exist:
  - auction and release reactions inside the first minute (C, execution-limited);
  - magnitude forecasts (B for direction).
- Session-scale 2020s patterns do not replicate in 2012-19.
- **CAA1 remains the single best candidate:** robust within 2020-25 and every year positive with limit entry, but era-untestable without purchased data. Realistic expectation about +3 pt/trade, about $550/yr per contract.

## Decision: what next, given the no-purchase rule
- **Expected value of further single free-data screens is low** (the last 14: 0 survivors).
- The research loop continues, but **at a slower cadence (hourly)**. Each wake must clear a higher novelty bar, and none is run just to fill a wake.
- Remaining queue, in priority order:
  1. A free SEC EDGAR Form 4 insider-flow refresh (2024-2026) to extend the archived TTTTTT information layer as a STATE for intraday (an archived validated layer, only partly mined intraday).
  2. A WALCL retry, completing v23.28.
  3. CAA1 × FSV state interaction (pre-registered, one test).
  4. Two-era discovery of any new price-only family with a genuine prior mechanism.
- **Recommendation to the owner:** the decisive step for CAA1 is a **forward record**. A free broker demo account feeding `scripts/paper_daily_run.py` is not a data purchase.
