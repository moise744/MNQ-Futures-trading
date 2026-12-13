# XAU/USD Phase 5 — Hypothesis H46 Pre-Registration: Breakeven-Inflation/Magnitude Effect, Tested Fresh on the 2019–2022 Validation Block

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, this freezes H43/H44's
own dev-block observation into a genuine, independently-testable decision rule, evaluated on data those trials
never touched — following the exact precedent of Hypothesis QQ (MNQ track, this session): elevating a
Discovery-phase observation to a frozen rule tested specifically on a genuinely fresh sample to avoid
cherry-picking, per H43's own explicit recommendation ("the correct next step is a single, pre-specified
magnitude threshold tested fresh on the untouched 2019–2022 validation block").

## 1. What this is and is not

Not a re-run or reinterpretation of H43/H44/H45. Those are closed as pre-registered (H43: Category B; H44:
concentrates but DSR-fails; H45: appears to clear cost in-sample but DSR decisively fails, an adaptive-
threshold artifact, not a finding). This is a **new hypothesis** (RESEARCH_RULES.md 0.19) testing the median-magnitude
conditioning specifically — not the more extreme, DSR-failed quartile threshold — on a sample none of H43/H44/H45
touched.

## 2. Construction, fixed in advance

- **Data**: XAU/USD 1-minute Dukascopy corpus, **2019-01-01 to 2022-12-31 (this track's own validation block,
  genuinely untouched by H43/H44/H45)**. FRED DGS10/DFII10 (already owned).
- **`breakeven_change[t]`**: identical construction to H43 (`DGS10[t] − DFII10[t]`, daily change).
- **Fixed threshold, carried over from the dev block, NOT re-derived from validation data**: `abs(breakeven_change) > 0.0200`
  (H44's own already-computed dev-block median, a specific number fixed in advance — using this exact value,
  not a fresh median computed on the validation sample itself, avoids any new data-snooping in the threshold
  choice).
- **`gold_return[t]`**: identical construction to H43 (`gold_close[t+1] − gold_close[t]`).
- **Predicted sign: POSITIVE**, matching H43/H44's own established direction.

## 3. Statistical test

- `block_bootstrap_correlation(breakeven_change, gold_return)` on the subset where `abs(breakeven_change) > 0.0200`,
  block_size=1, n_bootstrap=2000, seed=0.
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` AND correlation positive. Otherwise NOT SUPPORTED.
- **Cost check, if Gate 1 passes**: implied trading rule vs. H43's own already-computed cost (1.5855pt, not
  recomputed) — reported, not re-derived, for direct comparability.

## 4. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Identical to H43 — macro/fundamental mechanism, daily horizon.

## 5. Variant budget

XAU/USD trial 46 of the 50-trial budget (5 remaining before this trial; 4 after). Logged via `log_trial()`
regardless of outcome.
