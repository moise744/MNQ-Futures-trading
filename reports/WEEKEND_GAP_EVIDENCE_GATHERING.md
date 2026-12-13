# Evidence-Gathering: MNQ Weekend Gap Reversion — Real Only in High-Volatility Years, Likely a Volatility-Clustering Artifact

**Not a pre-registered hypothesis test.** A genuinely new candidate (confirmed untested by grep) — the
weekend-specific gap (Friday close to Sunday evening reopen), distinct from the already-tested daily overnight
gap. Includes one important methodology catch worth noting up front.

## 1. The claim and a bootstrap bug caught mid-check

Mechanism: ~60 hours of accumulated information with no ability to trade, reopening in thin Sunday-evening
liquidity — either overshoot-and-revert or genuine persistence. Tested reopen-forward markout at 1h/1d/1w
horizons, pooled and for large gaps (top quartile) only.

**A result initially looked very strong** (large gaps, 1-week horizon: mean −50.15 pts, p=0.0000) — but the
block size used (100) exceeded the subset's own sample size (n=52), which forces `block_bootstrap_mean`'s
resampling to degenerate to a single fixed block (the same exact bug this project already caught once before,
for Hypothesis O's intracandle check). Re-run with a properly small block size (13, well below n): **the same
p=0.0000 persisted** — so this particular instance was not the degenerate-bootstrap artifact after all, but
checking it was still the right call, and the block-size guard is now written directly into the script's own
logic rather than hardcoded per-horizon.

## 2. What the result actually is, once inspected

Pooled (all 205 gaps): nothing significant at any horizon (1h p=0.128, 1d p=0.633, 1w p=0.591).

Large gaps only (top quartile, n=52): 1h/1d still null; 1w shows mean −50.15 pts, p=0.0000. Excluding 2020
(the COVID year): weaker but still nominally significant, mean −37.45 pts, p=0.0072, n=32.

**Year-by-year breakdown of the large-gap subset** reveals why:

| Year | n | Mean | Fraction negative |
|---|---|---|---|
| 2020 | 20 | −70.46 | 65.0% |
| 2021 | 5 | +45.05 | 40.0% |
| 2022 | 17 | −82.31 | 58.8% |
| 2023 | 10 | −2.45 | 40.0% |

**Only 2020 and 2022 — this project's two most volatile years (COVID crash, aggressive rate-hiking bear
market) — show the negative lean.** 2021 flips positive; 2023 is flat, if anything mildly positive by median.
This is a materially different pattern from a genuine weekend-specific mechanism: it looks like ordinary
volatility-clustering mean-reversion (a well-documented, generic market property — large moves during
high-volatility regimes partially revert) surfacing specifically in the "large gap" subset because large gaps
are themselves more common during volatile periods, not evidence that the *weekend* timing itself matters.

## 3. Disposition

**Closed at the Discovery stage.** Not a clean null like most candidates this session, but not a trustworthy
finding either — the effect's concentration in exactly the two highest-volatility years, absent in the two
calmer years, argues against a stable, generalizable weekend-gap mechanism and for a much less novel
volatility-regime explanation instead. No variant-budget cost. The block-size-vs-sample-size check performed
here is worth carrying forward as a standing habit for any future small-subset bootstrap check.
