# XAU/USD Phase 6 — H43 Magnitude-Conditioning Follow-Up: Does the Breakeven-Inflation Edge Concentrate on Large Moves?

**Status: pre-registered, frozen before any result is computed.** Reuses H43's own sample and construction
exactly (`reports/XAUUSD_PHASE5_HYPOTHESIS_H43_RESULTS.md`); adds a regime split, following the exact precedent
of H35's own conditioning of H27 (`XAUUSD_PHASE6_HYPOTHESIS_H27_LONDON_RANGE_CONDITIONING.md`) and H38's own
conditioning of H37.

## 1. Motivation

H43 found a real, correctly-signed breakeven-inflation → gold relationship with this track's smallest-yet cost
shortfall (~2.76×) — the single most plausible candidate on this track for a conditioning split to actually
close the remaining gap to cost, following the same logic already applied to H27/H35 (successful concentration
found) and H37/H38 (no concentration found) — genuinely uncertain in advance which way this one goes.

**Hypothesis**: the edge concentrates on days with larger breakeven-inflation moves (a bigger shift in the
market's own inflation expectations should produce a proportionally larger, more confidently-priced gold
reaction, plausibly clearing cost in this subset even though the pooled sample does not).

## 2. Construction, fixed in advance

- **Base sample**: identical to H43 — 2008–2018 dev block, same 2,869 valid daily pairs.
- **Conditioning variable**: `abs(breakeven_change)` — the magnitude of that day's own breakeven-inflation move.
- **Split**: median of `abs(breakeven_change)` across the 2,869 events (a priori, not tuned).
- **Groups**: ABOVE-median (large moves) vs. BELOW-median (small moves) magnitude, each retaining its own
  signed relationship test (correlation direction not re-derived, reusing H43's own established positive sign).

## 3. Statistical test

- `block_bootstrap_correlation` within each group (breakeven_change vs. gold_return), block_size=1,
  n_bootstrap=2000, seed=0, matching H43's own primary test structure.
- **Decision rule, fixed**: does the ABOVE-median group clear H43's own already-computed worst-case cost
  (1.5855 pts, not recomputed)? Three possible findings, stated exactly as the H35/H38 precedent's own
  framework: (a) genuine economically meaningful concentration (still requires its own full re-validation before
  any Category C claim); (b) concentrates but still short of cost; (c) no meaningful concentration found.

## 4. Variant budget

XAU/USD trial 44 of the 50-trial budget (7 remaining before this trial; 6 after). Phase 6 diagnostic, logged
via `log_trial()` regardless of outcome, per the H35/H38 precedent's own treatment.
