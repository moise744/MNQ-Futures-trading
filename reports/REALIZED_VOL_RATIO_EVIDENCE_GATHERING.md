# Evidence-Gathering: Realized Volatility Term Structure (5d/60d Ratio) — Clean Null

**Not a pre-registered hypothesis test.** Genuinely new to this project (confirmed via grep). Uses only MNQ's
own already-owned price data — no external fetch, unlike most of today's other Template A candidates.

## 1. The claim

Mechanism (0.6): volatility is well-documented as mean-reverting/regime-switching (GARCH clustering, the same
literature grounding the earlier Bollinger squeeze candidate). When short-term realized volatility (5d) spikes
well above the longer-term baseline (60d) — ratio > 1 — that signals an acute stress/dislocation episode.
Tested honestly for both plausible directions: does the dislocation revert (contrarian bounce) or continue
(crisis persistence)? Daily MNQ bars, 2020-2023. Vol ratio distribution: mean 0.92, median 0.86, 90th
percentile 1.45.

## 2. Results

**Check 1 (pooled level correlation, vol_ratio vs. forward return)**: clean null at every horizon — 5d
r=−0.012 (p=0.86), 10d r=+0.017 (p=0.76), 20d r=+0.026 (p=0.74).

**Check 2 (extreme-stress subset, top decile vol_ratio)**: also clean null — 5d p=0.73, 10d p=0.41, 20d
p=0.30, all mildly positive but not close to significant.

**Check 3 (stress-down vs. stress-up, does direction of the dislocation matter)**: both null — stress-down
mean=+94.84pt (p=0.16), stress-up mean=+15.21pt (p=0.80). No significant asymmetry.

**Check 4 (year breakdown, extreme-stress subset, 10d)**: 2021 individually significant (mean=+171.28,
p=0.0044, n=52); 2023 marginally significant on a small sample (mean=+214.46, p=0.0417, n=12); 2020 flat
(n=19); 2022 negative, not significant (n=36). Notably a *different* year (2021, not 2020/2022) drives the
only individually-significant result here — but it doesn't survive pooling (Check 2's 10d result is null,
p=0.41), the same "individually-significant-year doesn't cohere into a pooled signal" pattern as several
other candidates today.

## 3. Disposition

**Closed. Clean, unremarkable null across every check — no extreme-subset artifact requiring further
scrutiny this time.** Realized-volatility term structure does not predict MNQ's forward direction, in either
the contrarian-bounce or crisis-persistence direction, at any horizon tested. No variant-budget cost.
