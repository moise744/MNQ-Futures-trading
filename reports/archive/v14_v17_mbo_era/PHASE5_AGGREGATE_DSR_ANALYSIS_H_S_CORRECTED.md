# Aggregate PSR/DSR Re-Analysis — H_S Correction Plus a Newly Discovered, Broader Return-Series Category Error

**Status: 2026-08-13, diagnostic re-check, not itself a new hypothesis test.** Requested as the last open item
from the H_S Sunday/holiday session-boundary re-validation (`PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`):
does the project-wide deflated Sharpe ratio (DSR), previously reported as **0.9042 with H_S as the
best-observed trial**, change once H_S's own corrected (n=141, not n=171) return series is substituted for the
original. It does — but the more consequential finding, discovered as a direct side effect of checking that
substitution carefully, is a **separate, pre-existing, systematic issue** in the aggregate DSR script's own
trial-selection logic, unrelated to H_S's own construction bug.

## 1. What was asked, and what was found instead

Substituting H_S's corrected return series (trial 45, n=171→141, mean +65.81pt in place of +84.96pt) into
`scripts/phase5_aggregate_dsr_analysis.py`'s own methodology, unchanged otherwise, produced a "best-observed
trial" of **H_BB_closing_vol_premium_0dte_growth (trial 55), SR_ann=27.7, DSR=1.0000** — obviously implausible
on its face (an annualized Sharpe of ~28 from an MNQ signal is not a credible number), and immediately
suspicious per this project's own "verify via boundary case" discipline (RESEARCH_RULES.md 0.7).

**Root cause**: trial 55's logged `return_series` is a **daily closing-volatility RATIO**
(`std(15:30-16:00 ET)/std(12:00-13:00 ET)`, per trading day) — a descriptive statistic across trading days, not
per-bet trading P&L. Running the aggregate script's `SR_hat = mean/std` machinery on a ratio-metric series is a
category error: the resulting "Sharpe ratio" does not represent risk-adjusted trading returns at all. **This
hypothesis (Hypothesis BB) was, in fact, FALSIFIED — decisively wrong-signed**
(`PHASE5_HYPOTHESIS_BB_RESULTS.md`) — yet it was about to become the project's new "best trial" for DSR
calibration purposes, purely as an artifact of a return-series-type mismatch.

**Checking whether this was an isolated incident, not assumed**: querying every logged trial's
`return_series_horizon` field found four more trials with the identical shape — a realized-volatility
difference or ratio per event, not P&L:

| Trial | Hypothesis | `return_series_horizon` | SR_ann (before exclusion) | PSR(0) |
|---|---|---|---|---|
| 49 | H_V_fomc_vol_regime | `fomc_pre_post_vol_diff` | 3.638 | 1.000 |
| 50 | H_W_nfp_vol_regime | `nfp_pre_post_vol_diff` | 5.652 | 1.000 |
| 53 | H_Z_cpi_vol_regime | `cpi_pre_post_vol_diff` | 3.090 | 1.000 |
| 54 | H_AA_nvda_earnings_vol_regime | `nvda_earnings_pre_post_vol_diff` | (excluded before individual inspection printed) | — |
| 55 | H_BB_closing_vol_premium_0dte_growth | `closing_premium_ratio_2023` | 27.693 | 1.000 |

Every other trial's `return_series_horizon` (`5d`, `1d`, `1_week`, `overnight`, `afternoon_session`,
`triple_barrier_10d_vertical`, `session_close_from_trigger`, etc.) names an actual holding-period/labeling
convention consistent with P&L-shaped returns — checked individually, not assumed as a block. Only these five
share the vol-difference/ratio shape, all five logged 2026-08-11 as part of the same generalization-testing
session (Hypotheses V, W, Z, AA, BB).

## 2. Corrected computation

All five (43 — H_R's already-known mismeasured trial, kept excluded per existing precedent — plus 49, 50, 53,
54, 55) excluded from the P&L-based deflation calculation, following the exact same precedent this script
already established for trial 43. H_S's corrected series substituted for trial 45. Full ranked table:
`scripts/phase5_aggregate_dsr_analysis.py` (fixes folded into the canonical script in place, 2026-08-13 changelog entry — the standalone correction script this report originally referenced was retired once its logic was merged).

**Result**: with the category mismatch properly excluded, **H_S is no longer even the best-observed trial
project-wide.** The new best is **H_D_low_adx_breakout (trial 6)**, SR_ann=1.028 — itself an already-closed,
falsified hypothesis (p=0.087, `PHASE5_HYPOTHESIS_D_RESULTS.md`) — with H_S (corrected) a close second,
SR_ann=0.951, PSR(0)=0.964.

**Project-wide DSR (using H_D as the calibrating best trial, n=45 properly-typed trials): DSR = 0.6975.**
**DOES NOT support a real effect at the conventional DSR > 0.95 bar** — a materially more sobering figure than
the previously reported 0.9042, and driven by two independent, additive corrections: H_S's own reduced sample
(n=141 vs 171, smaller effect) no longer being the outlier best trial, AND the removal of five trials whose
inflated Sharpe values were never real to begin with.

## 3. What this does and does not mean

**Established fact**: the previously reported "DSR=0.9042, best this project has ever produced" was already
stale for a reason independent of H_S's own construction bug (trial 55 postdates that computation) — and even
setting that aside, the underlying computation was quietly invalid the moment trials 49/50/53 were logged, five
days before the H_S bug was found. This is not a new flaw introduced by anything in this session; it existed the
moment those five trials entered the log with mismatched return-series types.

**What this does NOT mean**: it does not mean H_S's own direct significance test is wrong — that test (block
bootstrap on H_S's own return series, p=0.0560) is unaffected by any of this; DSR is a *separate*, additional,
project-wide multiple-testing correction layered on top, not a replacement for the direct test. It also does
not mean Hypotheses V/W/Z/AA/BB's own findings are wrong on their own terms — each was evaluated and disposed
of using its own appropriate statistical test in its own results report; the issue is specific to reusing a
Sharpe-ratio-shaped cross-trial deflation tool on a return series it was never designed for.

**What this does mean, stated plainly**: project-wide, after both corrections, no single trial in this
project's full properly-typed history is statistically distinguishable from the best of 45 trials' worth of
pure chance. This is a more skeptical, more honest picture than the project's own prior headline DSR claim —
consistent with this project's "truth over success" standard (RESEARCH_RULES.md §1), not something to soften.

## 4. Disposition and recommendation

Diagnostic re-check, not a new hypothesis or trial — no variant-budget entries consumed. **Both corrections
(H_S's return-series substitution and the five-trial category-error exclusion) have been folded into the
canonical `scripts/phase5_aggregate_dsr_analysis.py` in place** — its own docstring carries a "2026-08-13"
changelog entry explaining both, `KNOWN_MISMEASURED_TRIAL_IDS` is updated in place, and a new
`apply_known_stale_return_series_overrides` function performs the trial-45 substitution automatically on every
run, rebuilt fresh from the corrected trading-day construction each time (never by editing the append-only log
itself). Re-running the canonical script reproduces DSR=0.6975 exactly, confirmed. This diagnostic's own
one-off standalone script has been retired as redundant now that the canonical script supersedes it.

**Still outstanding, not implemented**: add a `return_series_type` field to the `Trial` dataclass
(`engine/variant_budget.py`) distinguishing P&L-shaped return series from descriptive metrics (ratios,
differences, or other non-P&L statistics), so this category error cannot silently recur as new vol-regime-style
hypotheses are logged going forward. This is a schema/logging-convention change affecting how *future* trials
are recorded, not a fix to the analysis script itself — genuinely out of this diagnostic's scope, flagged for
the owner's own prioritization. `HYPOTHESIS_S_CONSOLIDATED_STATUS.md` and project memory updated with the
corrected DSR=0.6975 figure and full context.
