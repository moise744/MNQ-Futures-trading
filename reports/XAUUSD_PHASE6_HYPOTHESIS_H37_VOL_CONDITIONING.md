# XAU/USD Phase 6 — H37 Regime-Conditioning Follow-Up: Weekly Gap Reversion Conditioned on Prior-Week Realized Range

**Status: pre-registered, frozen before any result is computed.** Reuses H37's own sample and construction
exactly (`reports/XAUUSD_PHASE5_HYPOTHESIS_H37_RESULTS.md`); adds a regime split, following the exact precedent
of H35's own conditioning of H27 (`XAUUSD_PHASE6_HYPOTHESIS_H27_LONDON_RANGE_CONDITIONING.md`).

## 1. Motivation

H37 found a real but marginal (p=0.047), cost-short (~3.7x) weekly-gap-reversion signal. This track's own
precedent (H35 conditioning H27) found that a real-but-cost-short signal can concentrate meaningfully in
high-activity subsets — worth checking here specifically because H37's own cost gap (3.7x) is the smallest of
any Category B finding on this track so far, making it the most plausible candidate for a conditioning split to
actually close the remaining gap to cost.

**Hypothesis**: the weekly gap-reversion effect concentrates in weeks following higher prior-week realized price
range (higher volatility → larger, more informationally "real" reopening gaps, plausibly with a
larger/cost-clearing reversion) versus lower prior-week range (small gaps, more likely to be noise-dominated,
consistent with H37's own finding that 53% of weeks show literally zero gap).

## 2. Construction, fixed in advance

- **Base sample**: identical to H37 — 2008-01-01 to 2018-12-31, the same 272 effective gap events.
- **Conditioning variable**: `prior_week_range` = `high.max() − low.min()` over all bars in the trading week
  immediately preceding the current gap (from the previous week's Sunday reopen through this week's Friday
  close, inclusive).
- **Split**: median of `prior_week_range` across the 272 events (a priori, not tuned).
- **Groups**: ABOVE-median vs. BELOW-median prior-week range.

## 3. Statistical test

- `block_bootstrap_mean` on `aligned_return` within each group, block_size=1, n_bootstrap=2000, seed=0.
- **Decision rule, fixed**: does the ABOVE-median group clear H37's own already-computed worst-case cost
  (2.2150 pts, not recomputed)? Three possible findings, stated exactly as H35's own precedent did: (a) genuine
  economically meaningful concentration (significant AND clears cost — would still require its own full
  re-validation before any Category C claim, per 0.20); (b) concentrates but still short of cost; (c) no
  meaningful concentration found.

## 4. Variant budget

XAU/USD trial 38 of the 50-trial budget (13 remaining before this trial; 12 after). Phase 6 diagnostic, logged
via `log_trial()` regardless of outcome, per the H35 precedent's own treatment.
