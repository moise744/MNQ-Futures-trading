# Phase 5 — Hypothesis ML1 Pre-registration: Disciplined Multivariate Regime-Conditioning Model

**Status: pre-registration fixed BEFORE any result is computed. Owner-approved** (`reports/
PHASE5_MULTIVARIATE_METHODOLOGY_PROPOSAL.md`, approved 2026-08-03) as the first genuinely different
methodology this project has tried — every prior Phase 5 trial (A–L) was a hand-built, univariate rule.
This document fixes every design choice, threshold, and decision rule before any of it touches the
2020–2023 development block. **Implementation and execution are a separate, subsequent step** — nothing in
this document has been run against real data yet, exactly as RESEARCH_RULES.md §5.7 requires for a major
architectural change (now approved, so implementation may proceed once this document is complete, but is
deliberately not bundled into the same step as the design itself, given the scale of this attempt relative
to any single prior hypothesis).

## 1. Mechanism and named loser (RESEARCH_RULES.md §0.6)

**Mechanism**: if a genuine MNQ edge exists but is regime-dependent (e.g., a trend-following tendency that
only holds in low-volatility conditions, or a mean-reverting tendency that only holds in high-volatility
conditions), no univariate test in this project's Phase 5 program could have found it — each of A–L tested
exactly one signal's *unconditional* relationship with forward returns. A model that jointly conditions on
multiple state variables can, in principle, recover an effect invisible to any one of them tested alone.

**Named loser**: participants applying a single, regime-*independent* heuristic (e.g., "always fade
extremes" or "always follow momentum," regardless of prevailing volatility/trend/liquidity/calendar
conditions) are systematically on the wrong side exactly when the regime doesn't match their fixed
heuristic — the same mechanical, mechanism-first requirement RESEARCH_RULES.md §0.6 has required of every prior
hypothesis, restated at the joint/interaction level rather than the univariate level.

**Staleness gate (§0.7), stated honestly in advance**: regime-conditioning itself is a well-known concept in
the professional/academic literature (not a novel idea) — but the *specific* joint combination and its
interaction effects on MNQ have not been tested by this project, and regime-conditioning models are less
commonly deployed by retail participants than the simple heuristics named above, which is the actual
loser-identification claim, not a claim that "regime models" as a category are obscure.

## 2. What is explicitly NOT informed by which of A–L looked closest to significant

The five feature families below (§4) are drawn from standard, textbook AFML/MLAM feature categories,
**decided before reviewing which specific univariate p-value was smallest**, not because of it. Some
families conceptually overlap with already-tested hypotheses (trend/D, volatility/L's ATR normalization,
calendar/H and F) — stated explicitly here, once, per the proposal document's own §4 disclosure, rather than
silently glossed over: the overlap exists because trend, volatility, and calendar effects are fundamental
categories any reasonable model in this literature would include, not because those specific univariate
results were promising (D, F, and H were in fact among the least or most cleanly falsified in the entire
program — see `reports/PHASE5_PROGRAM_CLOSING_REPORT.md` §2).

## 3. Data

2020–2023 development block only, identical corpus/loader/roll-adjustment discipline as every prior
hypothesis (`engine.corpus.load_continuous_front_month`). 2025 holdout untouched. 2024 not used for this
trial (reserved, per RESEARCH_RULES.md §0.8, as the out-of-sample validation block for policy/parameter selection —
not touched until a specific configuration is selected from the 2020–2023 CV results below, which happens
downstream of this trial, not within it).

## 4. Labeling: triple-barrier (AFML Ch.3) — genuinely new methodology, not used by any prior hypothesis

Implemented and boundary-case-verified before this document was finalized: `engine/features/
triple_barrier.py` (7 tests, `tests/test_triple_barrier.py`, all passing). Side-agnostic base case (no
primary/meta-labeling model): for every trading day in the development block, walk forward until price
first touches an upper barrier, a lower barrier, or a maximum holding period elapses.

- **Barriers**: `pt_mult = sl_mult = 2.0` (symmetric, per this project's own logged default-to-symmetry
  principle — Phase 1 candidate #136, "prefer symmetric long/short logic absent a stated structural
  asymmetry"), applied to a causal (shifted) rolling 20-trading-day standard deviation of daily log returns.
  A single, round, a priori multiple — not tuned, matching the convention already used in Hypothesis L.
- **Vertical barrier (max holding period)**: 10 trading days — the middle value of the horizon set (1/5/10/
  20d) already used uniformly across this project's prior daily-bar hypotheses, not selected because any
  specific prior 10-day result looked favorable.
- **Touch detection**: checked against each bar's HIGH (upper) / LOW (lower), not close-to-close — an
  intrabar touch that reverted before that day's close must still count (verified via a dedicated boundary
  case, `test_intrabar_high_low_touch_detected_even_when_close_reverts`).
- **Same-bar barrier collision**: resolved by an explicit, disclosed convention (whichever direction that
  bar's own close favors), not silently — a known OHLC-resolution limitation, the same category
  `engine/features/fill_bracket.py` already documents rather than hides.
- **Right-censoring**: events too close to the end of the development block to resolve within the full
  10-day window are dropped (`label=None`), never fabricated as label 0.

## 5. Feature families — concrete operationalization

Every feature uses only information available at or before the event day's close (no lookahead).

1. **Trend/momentum**: log return over trailing 5, 10, and 20 trading days.
2. **Volatility regime**: rolling 20-day and rolling 60-day realized volatility (std of daily log returns).
3. **Liquidity/spread**: `engine.features.corwin_schultz.corwin_schultz_spread`, trailing daily value — Phase
   2 already flagged this as unreliable as a *standalone* signal at daily resolution
   (`reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md` §2), included here specifically as *one input among several*
   to a joint model, not as a repeat of a standalone claim already rejected.
4. **Calendar/seasonality**: day-of-week (0–4), day-of-month (1–31), and a boolean "within 2 trading days
   (before or after) of a scheduled FOMC announcement," reusing the exact WebSearch-verified 2020–2023 FOMC
   date list already established for Hypothesis F (`scripts/phase5_hypothesis_f_test.py`'s `FOMC_DATES`), not
   re-derived.
5. **Price-location-within-range**: `(close - rolling_20d_low) / (rolling_20d_high - rolling_20d_low)`,
   bounded [0, 1].

**10 total input features** (corrected 2026-08-03 from an arithmetic slip that said "11" — the list above is
3+2+1+3+1=10; the feature *list* itself was always correct, only the stated count was wrong, fixed before
implementation per the same discipline used for prior small counting corrections in this project). No feature
selection/pruning step before fitting — all 10 enter every model in the grid below; MDI/MDA/SFI (§8) assess
their relative contribution *after* fitting, not before.

## 6. Model

**Random Forest / bagging**, per this project's own Phase 1 finding (`PHASE1_KNOWLEDGE_MAP.md` Convergence
#3, candidates #15–16): AFML Ch.6's reasoned preference for bagging over boosting in finance, since
overfitting from low signal-to-noise is the dominant risk here, not underfitting — a choice already made by
this project's own prior research, not invented for this trial. Target: the triple-barrier label
(`{-1, 0, +1}`), 3-class classification.

**Disclosed simplification, stated honestly, not hidden**: AFML Ch.4's average-uniqueness/sequential-
bootstrap machinery (for `max_samples`, correcting for overlapping/concurrent labels) is not yet implemented
in this project's `engine/` and is **not** built for this first attempt — `max_samples=1.0` (standard
bootstrap) is used instead, explicitly flagged as a known simplification for this trial, analogous to how
Hypothesis G was explicitly labeled "NOT the full SADF/QADF/CADF machinery, a bounded, honestly-labeled
approximation." Building the full uniqueness-weighted version is deferred, not silently skipped, to keep
this first attempt tractable — logged as a candidate refinement if this trial's results warrant a follow-up.

## 7. Cross-validation and hyperparameter search — the explicit sub-budget

**CV**: `engine.features.purged_cv.generate_annual_expanding_folds(["2020","2021","2022","2023"])` — the
same 3 folds (train 2020→test 2021; train 2020–21→test 2022; train 2020–22→test 2023) used identically
throughout this project. Purge width = 10 trading days (≈14 calendar days) before each test period's start —
the triple-barrier's own maximum possible label-determination window, per `purge_zone`'s own docstring
("the maximum number of calendar days a label's own determination window can span (e.g. a triple-barrier's
max holding period)") — the conservative, correct choice for a variable-horizon label, not each event's own
realized (shorter) horizon. Embargo width: 12 trading days (≈17 calendar days), reusing the already-declared
Phase 2 heuristic (`config/project_config.yaml`'s `embargo_days_starting_heuristic`), applied identically
here per RESEARCH_RULES.md §0.5 v15.2 ("purged/embargoed CV covers hyperparameter search, not only final
evaluation").

**Hyperparameter grid, declared explicitly before any result is seen**:

| Parameter | Values |
|---|---|
| `n_estimators` | 200, 500 |
| `max_depth` | 3, 5 (shallow, controlling overfitting per financial-ML convention) |
| `max_features` | `sqrt`, `log2` |

**2 × 2 × 2 = 8 distinct configurations.** Each configuration is evaluated once, via the full 3-fold purged/
embargoed CV above (fold-level results pooled, not separately reported as extra trials — the CV folds are
the standard evaluation procedure for one trial, not additional trials themselves, consistent with how
Hypothesis A's 3 arms, not the 4 horizons within each arm, were the counted trials). **Sub-budget declared:
8 of the remaining 31 variant-budget slots**, all consumed by this single pre-registration, logged
individually per configuration when run. No further configurations may be added without their own separate
justification and pre-registration, per RESEARCH_RULES.md §0.7's variant-budget discipline.

## 8. Feature importance (RESEARCH_RULES.md §0.5, unconditional requirement for ML exactly as for hand-built rules)

For the single best-performing configuration (§9): MDI (`sklearn`'s built-in `feature_importances_`, fast,
in-sample, reported with its known substitution-effect caveat), MDA (permute each feature, measure the
out-of-fold accuracy drop, using the same purged CV folds), and SFI (single-feature standalone out-of-fold
performance). All three reported and interpreted against the mechanism in §1, not just computed — if the
top-ranked features don't plausibly relate to the stated regime-interaction mechanism, that is itself a
reportable finding (per RESEARCH_RULES.md §0.5: "A model with strong backtest metrics and no explanation for *why*
its inputs should carry predictive power is not trusted").

## 9. Decision rule — fixed before any result is seen

For each of the 8 configurations: pool out-of-fold predictions across all 3 CV folds. For every event where
the model predicts +1 or −1 (skip events predicted 0 — "no bet," directly parallel to every prior
hypothesis's own signal-fires-or-not structure), record the *realized* triple-barrier return (§4, converted
from log-return to MNQ points at the corpus's own price level) as that bet's outcome, signed for the
predicted direction.

- Compute each configuration's per-bet Sharpe ratio and annualized Sharpe (bets-per-year from n_bets over
  the 4-year pooled OOF window), exactly matching `scripts/phase5_aggregate_dsr_analysis.py`'s already-built,
  already-verified methodology (PSR formula boundary-tested: `PSR(sr_hat=0)=0.5` exactly; `E[max SR]`
  boundary-tested against `sigma=0→0` and monotonic-in-N).
- Compute DSR for the single best-observed configuration (by annualized Sharpe) using all 8 configurations'
  Sharpes as the null-distribution input (`E[max SR]` across N=8, the raw — not ONC-effective — trial count,
  the same conservative substitute already used and disclosed in the prior aggregate DSR analysis).
- **Supported** if and only if: the best configuration's `DSR > 0.95`, **and** its pooled-OOF mean realized
  point return per bet ≥ 2.0 MNQ points (the same fixed materiality floor used in every one of A–L, for
  direct comparability) in the economically correct direction.
- **Not supported** otherwise — including if the best configuration clears one condition but not the other,
  exactly as every prior hypothesis's joint significance-and-materiality rule required.

**PBO/CSCV explicitly scoped as a follow-up, not a blocking gate for a negative result**: with only 3 annual
folds, a full combinatorial CSCV partition is awkward and not attempted here. If — and only if — this trial
is "supported" per the rule above, PBO/CSCV must be run as a required next step before the result is treated
as anything more than a promising internal-CV finding, per RESEARCH_RULES.md §0.5's three-complementary-tools
requirement. A negative result does not require this additional step to be reported as negative.

## 10. What would NOT be a fair test of this, stated in advance

- Re-running the hyperparameter grid with different values after seeing these 8 results — any expansion
  requires its own new, separately pre-registered trial.
- Treating a configuration that clears DSR > 0.95 but misses the materiality floor (or vice versa) as
  "supported" — both conditions are required, matching every prior hypothesis's own rule.
- Using 2024 or 2025 data for anything in this trial — 2024 remains reserved for a *later*, separate
  parameter-selection step only if a configuration is actually selected from this CV; 2025 remains untouched
  regardless of outcome.
- Selecting features, barriers, or the model class based on which made this trial's own point estimates look
  better — everything in §4–§7 was fixed before this trial's code was written.

## 11. Variant budget

8 trials (one per hyperparameter configuration), logged individually via `engine.variant_budget.log_trial`
when run, each with `return_series_horizon="triple_barrier_10d_vertical"` (the single, pre-specified
reporting convention, per the fix made after the aggregate DSR analysis). Bringing the cumulative count from
14/45 to 22/45 once run. 23 slots remain undeclared after this trial, for whatever RESEARCH_RULES.md §5.6 category-1
work is justified next.
