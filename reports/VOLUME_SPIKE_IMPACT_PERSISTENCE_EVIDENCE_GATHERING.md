# Evidence-Gathering: Volume Spike Price-Impact Persistence — Clean Null

**Not a pre-registered hypothesis test.** A genuinely different mechanism class from Hypothesis S and the
IB-extension candidate — market microstructure's classic informed-vs-liquidity-driven large-trade impact
question (Kyle 1985, Almgren-Chriss), tested at minute-scale horizons, deliberately chosen for low expected
correlation with H_S's 5-day daily construction.

## 1. The claim

An unusually large 1-minute volume spike (≥5x the trailing 30-minute average) can reflect either an informed
participant (whose price impact should persist) or a large liquidity-driven order (whose impact should partly
revert). Tested: does the spike's own directional move persist or revert at 5/15/30/60-minute horizons?

## 2. Results

**Check 1**: nothing significant at any horizon — 5m p=0.205, 15m p=0.476, 30m p=0.292, 60m p=0.139. All point
estimates small (0.18–0.72 pts) relative to typical MNQ volatility.

**Check 2 (extreme spikes, top decile — should show the strongest effect if either story is real)**: no
strengthening — 15m actually flips sign (−0.458 pts) relative to the full sample, and nothing clears
significance at any horizon.

**Check 3 (regime breakdown)**: inconsistent sign across years (2023 negative, others positive), none
individually significant.

## 3. Disposition

**Closed at the Discovery stage, cleanly.** A large single-minute volume spike, on its own, does not
distinguish informed from liquidity-driven flow in a way that predicts subsequent MNQ price direction at these
horizons — at minimum, this simple volume-ratio proxy is too crude to detect it, if it exists at all. No
variant-budget cost. Continuing the search for a second uncorrelated strategy.
