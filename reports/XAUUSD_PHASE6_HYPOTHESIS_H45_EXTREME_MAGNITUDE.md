# XAU/USD Phase 6 — H45: Does the H43/H44 Concentration Strengthen Further at the Top Quartile?

**Status: pre-registered, frozen before any result is computed.** Direct follow-up to H44's own explicitly
disclosed next step ("a natural next step, if pursued: does the concentration hold at an even more extreme
threshold"). Reuses H43's own sample and construction exactly.

## 1. Motivation and an explicit discipline note

H44 found genuine concentration at a median split (top-half moves: r=+0.0847, p=0.0020, ~1.23× short of cost).
This asks whether an even more extreme threshold — the **top quartile** of \|breakeven_change\| — concentrates
the effect further, potentially closing the remaining cost gap, at the cost of a smaller sample (a real,
disclosed power tradeoff, not ignored). **This is deliberately the last magnitude-threshold variant on this
specific candidate** — per RESEARCH_RULES.md 0.19, iterating through ever-more-extreme thresholds looking for one that
clears cost would itself become exactly the kind of undisciplined search this project's standards exist to
prevent. If this trial does not clear cost either, the honest conclusion is that this candidate's edge, however
real, does not appear to close the remaining gap through magnitude-conditioning alone, and no further threshold
variants will be tried on this specific dimension.

## 2. Construction, fixed in advance

- **Base sample**: identical to H43/H44 — 2008–2018 dev block, same 2,869 valid daily pairs.
- **Split**: top quartile (≥75th percentile) of `abs(breakeven_change)` vs. the remaining 75% — a specific,
  stated threshold chosen in advance (not searched across candidate percentiles for whichever looks best).

## 3. Statistical test

- `block_bootstrap_correlation` on the top-quartile group (breakeven_change vs. gold_return), block_size=1,
  n_bootstrap=2000, seed=0.
- Cost check against H43's own already-computed worst-case cost (1.5855pt, not recomputed) using the same
  implied-trading-rule convention as H44.
- **Decision rule, fixed**: does the top-quartile group clear cost while remaining significant and correctly
  signed? Same three-way finding framework as H44 (genuine concentration / concentrates but short / no further
  concentration).

## 4. Variant budget

XAU/USD trial 45 of the 50-trial budget (6 remaining before this trial; 5 after). Phase 6 diagnostic, logged
via `log_trial()` regardless of outcome.
