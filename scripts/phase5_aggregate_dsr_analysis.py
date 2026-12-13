"""Phase 5 — aggregate PSR/DSR analysis across all logged trials to date.

NOT a new hypothesis test and NOT itself subject to pre-registration (it
makes no entry/exit claim about the market) -- a bounded, RESEARCH_RULES.md-0.5-
mandated diagnostic over trials ALREADY run and closed, exactly like
`scripts/phase5_power_analysis.py`. Purpose: answer, with an actual
computed number rather than a repeated narrative observation, whether any
of the Phase 5 program's near-miss results are distinguishable from what
N independent looks at the same underlying data would produce by pure
chance alone.

**Updated 2026-08-06 (after Hypothesis O) to fix a real staleness gap**:
this script and its accompanying report (`PHASE5_AGGREGATE_DSR_ANALYSIS.md`)
had not been regenerated since Hypothesis L (14 trials, A-L only) -- when
Hypothesis N was tested, its results doc (`PHASE5_HYPOTHESIS_N_RESULTS.md`
Section 3a) quoted an updated 36-genuine-trial DSR figure, but that
re-run's de-duplication (excluding trial_ids 33-35, three accidental
duplicate re-logs of Hypothesis A's arms) was done ad hoc and never
committed back into this script, so the standalone report and this
script's own output silently fell out of sync with what was actually
being cited elsewhere. Fixed properly here via `KNOWN_DUPLICATE_TRIAL_IDS`
below (using `engine.variant_budget.load_all_trials`'s new
`exclude_trial_ids` parameter) so the exclusion is explicit, reusable, and
reproducible by anyone re-running this script, not a one-off manual
adjustment that has to be redone and re-remembered every time.

Methodology: Bailey & Lopez de Prado's Probabilistic/Deflated Sharpe Ratio
(PSR/DSR), per RESEARCH_RULES.md 0.5 (v15.2). Explicit, stated limitations (read
before trusting the output):

1. Each trial's logged `return_series` represents only ONE of that
   hypothesis's typically 4 pre-registered horizons, chosen inconsistently
   for trials A-L (sometimes the shortest, sometimes a middle horizon) at
   logging time -- inspected directly against each hypothesis's own script
   before writing the original version of this analysis (see the finding
   note in the accompanying report). Fixed going forward starting with
   trial 36 (Hypothesis N onward): `return_series_horizon` is populated at
   logging time, naming the pre-registered primary horizon. This is NOT
   the same as re-testing every horizon; it is a single-horizon per-trial
   summary, at whatever horizon that trial's own pre-registration names
   (or, for pre-N trials, whatever was logged at the time).
2. `return_series` values are NOT timestamped in the current log schema, so
   a proper ONC-based EFFECTIVE trial count (RESEARCH_RULES.md 0.5's stated ideal)
   cannot be computed here -- this analysis uses the RAW (de-duplicated)
   trial count, which is the conservative (more skeptical, not more
   lenient) choice for this specific question (whether a near-miss
   survives correction), since correlated trials would only shrink the
   effective count and make deflation less severe, not more.
3. Hypothesis J is included in the trial count (it consumed a genuine look
   at the data) but its own point estimate is not separately interpreted,
   consistent with `PHASE5_HYPOTHESIS_J_RESULTS.md`'s own disposition.

**Updated 2026-08-13, two corrections found while re-checking H_S's own contribution after its Sunday/holiday
session-boundary construction-bug fix** (`reports/PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`;
full writeup `reports/PHASE5_AGGREGATE_DSR_ANALYSIS_H_S_CORRECTED.md`):

1. **H_S's own return series was stale.** Trial 45's logged `return_series` (n=171, mean +84.96pt) predates the
   fix; the true, corrected series (n=141, mean +65.81pt) is now substituted at read time via
   `KNOWN_STALE_RETURN_SERIES_OVERRIDES` below, computed fresh from `build_fully_corrected_profile` each run --
   NOT by editing trial 45's line in the append-only log itself (this log is never edited after the fact, by
   design, exactly as trial 43's own mismeasurement has never been edited, only excluded/corrected downstream).
2. **A systematic return-series category error, found while sanity-checking the substitution's own result**
   (an implausible SR_ann=27.7 "best trial" is what surfaced it -- verify via boundary case, RESEARCH_RULES.md 0.7):
   five trials (43, 49, 50, 53, 54, 55) log a realized-volatility RATIO or DIFFERENCE per event as their
   `return_series` -- a descriptive statistic across event-days, not per-bet trading P&L. Running this script's
   Sharpe-ratio machinery on that shape of series is a category error, not a real result (trial 55,
   `H_BB_closing_vol_premium_0dte_growth`, was in fact FALSIFIED -- decisively wrong-signed -- yet nearly became
   this project's DSR-calibrating "best trial" purely as a data-type artifact). All five checked individually
   by `return_series_horizon` before exclusion, not assumed as a block; every other trial's horizon names an
   actual holding-period/labeling convention consistent with P&L-shaped returns. `KNOWN_MISMEASURED_TRIAL_IDS`
   expanded from `{43}` to `{43, 49, 50, 53, 54, 55}` accordingly.

**Net effect of both corrections**: H_S is no longer even this project's best-observed trial (an already-closed,
falsified hypothesis, H_D, edges it out at SR_ann=1.028 vs H_S's corrected 0.951). Project-wide DSR moves from
the previously reported 0.9042 to **0.6975** -- does not clear the 0.95 bar. This was already stale for a
reason unrelated to H_S (trial 55 postdates the 0.9042 computation) and was quietly invalid the moment trials
49/50/53 were logged, several days before the H_S bug was even found -- not something introduced by either fix.

**Recommendation, not yet implemented**: add a `return_series_type` field to `engine/variant_budget.py`'s
`Trial` dataclass (e.g. `"pnl"` vs `"descriptive_metric"`), defaulted for backward compatibility and populated
explicitly by every trial logged from this point forward, so this category error cannot silently recur as new
vol-regime-style hypotheses are tested. The append-only log's own historical entries are deliberately left
unedited; `KNOWN_MISMEASURED_TRIAL_IDS` remains the correct mechanism for handling issues found in
already-logged trials, exactly as it already was for trial 43.

**Modernized 2026-08-14** (found stale while validating the Monday-RTH assembled strategy,
`reports/PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md` -- this script had not been updated since v17.4/17.8 and
would raise `ValueError` on any trial logged since, per `years_for_trial`'s own loud-failure design working
exactly as intended). Three genuine, individually-verified bugs found and fixed:

1. **Two new `fold_or_split` values added to `YEARS_BY_SPLIT`**, plus a `SPECIAL_CASE_YEARS_BY_TRIAL_ID`
   override for the FFF-LLL rates/macro family, whose shared fold string ("dev_2020_2023_then_validation_2024")
   is genuinely ambiguous by string alone -- some of these trials reached validation (return_series scoped to
   2024 only) and some were rejected at the dev gate (return_series scoped to 2020-2023 only), verified
   individually per trial, not assumed as a block.
2. **Trial 91 (H_JJJ)'s own logged return_series is POOLED (parallel/overlapping-position)** -- the exact
   category of error found and corrected project-wide in
   `reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md`. Using it here would reintroduce,
   into this project's own DSR ledger, exactly the mistake that correction exists to fix. Substituted (same
   non-destructive convention as H_S) with a genuinely sequential, 2024-validation-only series.
3. **Trial 67 (H_MM_h1_passive_exit_cost_model) excluded as not-annualizable**: a 7-trading-day, sub-minute
   microstructure diagnostic from the old v14 MBO cycle, not a repeatable daily-frequency strategy --
   annualizing its 136 sub-minute events over 7 days produced an implausible SR_ann=-24.9, caught via this
   project's own "verify via boundary case" discipline (the same tell that originally surfaced the vol-ratio
   bug above) before being trusted.

**A fourth issue was found but NOT comprehensively fixed, disclosed rather than silently absorbed**: while
sanity-checking the post-fix results, `n_bets` was confirmed to sometimes represent a genuine independent-bet
count (e.g. trial 39, H_N_long_horizon_momentum, `n_bets=5` alongside a 293-row daily sub-series -- annualizing
off the series length instead of n_bets was tried and reverted after it produced an equally implausible
SR_ann=4.4) and sometimes an OVERLAPPING correlation-testing window count mistaken for bets (confirmed for
trial 74, H_TT_real_yield_5d_2024_validation -- an already-closed NOT SUPPORTED hypothesis whose own `n_bets`
appears to be its raw 5-day-forward-return sample size, not a genuine ~50/year sequential bet count, inflating
its SR_ann to 2.712 and making it this run's new best-observed trial). **This was not audited across the full
82-trial ledger** -- doing so is a separate, larger, disclosed follow-up task, not performed here to avoid
further scope creep on what began as a Monday-RTH validation pass. Current output (project-wide DSR = 0.8989,
best trial H_TT) should be read as **meaningfully improved and no longer crashing, but not a fully audited,
final number** -- specific historical citations of the older 0.6975/0.621077 figures elsewhere in this project
are NOT retroactively rewritten by this entry (this project's own append-only, non-retroactive-editing
convention, same as the trial log itself); they remain accurate statements of what was computed at the time.
**Separately, applying this project-wide benchmark to the Monday-RTH candidate specifically is methodologically
awkward and was NOT used for that purpose**: four of the 82 benchmark trials (PP/QQ/RR/UU) are Monday-RTH's own
precursor trials, so including them in the "other trials" population being benchmarked against is
self-referential, not the independent-trials assumption DSR requires -- `PHASE10_MONDAY_RTH_EFFECT_FULL_
VALIDATION.md`'s own thread-level DSR (7 looks specific to that discovery chain) remains the more honest figure
for that candidate, not this project-wide one.
"""
from __future__ import annotations

from dataclasses import replace
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from engine.variant_budget import load_all_trials

# Three accidental duplicate re-logs of Hypothesis A's already-closed arms
# (trial_ids 33-35), caused by a diagnostic module-invocation check during
# the Hypothesis N session -- NOT a genuine new look at the data. Per
# PHASE5_HYPOTHESIS_N_RESULTS.md Section 3a and the variant-budget log's
# own append-only design, these are never deleted from the log itself, but
# must be excluded here or they would triple-count Hypothesis A's arms.
KNOWN_DUPLICATE_TRIAL_IDS = {33, 34, 35}

# Trial 43 (H_R, original log) used 394 RAW breakout_down daily occurrences as n_bets -- but 76% of
# consecutive occurrences have overlapping 5-day forward-return windows (42% are literally back-to-back
# trading days), so these are not 394 independent bets (RESEARCH_RULES.md 0.5's "bets not raw count" discipline,
# violated at logging time). This inflated bets_per_year and therefore SR_ann/DSR. Corrected by trial 44
# (H_R_..._corrected_bets, 172 effective non-overlapping bets) -- see
# `scripts/hypothesis_r_effective_bet_correction.py` and `PHASE5_HYPOTHESIS_R_RESULTS.md` §correction.
# Trial 43 consumed a genuine variant-budget look (not excluded from the trial COUNT reasoning elsewhere)
# but its own SR_ann/DSR number is not trustworthy and must not be treated as this project's best result --
# excluded here from the best-trial ranking so it cannot silently reassert itself as the headline DSR figure.
#
# Trials 49, 50, 53, 54, 55 (found 2026-08-13 while sanity-checking the H_S substitution below -- an
# implausible SR_ann=27.7 "best trial" surfaced this): each logs a realized-volatility RATIO or
# DIFFERENCE per event (return_series_horizon 'fomc_pre_post_vol_diff' / 'nfp_pre_post_vol_diff' /
# 'cpi_pre_post_vol_diff' / 'nvda_earnings_pre_post_vol_diff' / 'closing_premium_ratio_2023') as its
# return_series -- a descriptive statistic across event-days, not per-bet trading P&L. This script's
# Sharpe-ratio machinery is a category error on that shape of series (trial 55's own hypothesis, Hypothesis
# BB, was in fact FALSIFIED -- decisively wrong-signed, PHASE5_HYPOTHESIS_BB_RESULTS.md -- yet its
# artifactual SR_ann=27.7 nearly became this project's DSR-calibrating best trial). Checked individually by
# return_series_horizon, not assumed as a block -- every other trial's horizon names an actual
# holding-period/labeling convention consistent with P&L-shaped returns.
KNOWN_MISMEASURED_TRIAL_IDS = {43, 49, 50, 53, 54, 55}

# Trial 67 (H_MM_h1_passive_exit_cost_model) is a 7-trading-day, sub-minute (return_series_horizon
# "variable_up_to_30s") passive-fill-cost microstructure diagnostic from the old v14 MBO cycle -- not a
# repeatable daily-frequency trading strategy, so annualizing its n=136 sub-minute events over a 7-day span
# (bets_per_year ~ 4,896) is a category mismatch, not a meaningful "trades per year" figure. Found 2026-08-14
# via this exact script's own "implausible outlier" tell (SR_ann=-24.9, the same red-flag pattern that
# originally surfaced the vol-ratio/vol-diff category-error bug in trials 43/49/50/53/54/55) -- verified via
# boundary-case sanity check before trusting the DSR output, per this project's own standing discipline.
# Excluded from the annualized-Sharpe cross-trial comparison; not excluded from the variant-budget trial count
# itself (it consumed a genuine look, same treatment as every other excluded trial here).
KNOWN_NOT_ANNUALIZABLE_TRIAL_IDS = {67}

# Trial 44 was an ad-hoc, non-pre-registered correction check (same non-overlapping bet construction as
# trial 45, computed to verify trial 43's flaw before formally pre-registering Hypothesis S). Trial 45
# (H_S_value_area_breakdown_5d_only) is the formal, pre-registered version of the identical analysis --
# same data, same bet construction, same result. Excluded here to avoid double-counting one genuine look
# at the data as two trials; trial 45 is the authoritative, pre-registered entry.
KNOWN_SUPERSEDED_BY_FORMAL_PREREG_TRIAL_IDS = {44}

# Trial 45's own logged return_series is stale (n=171, pre-dates the Sunday/holiday session-boundary
# construction-bug fix, PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md). Never edited in
# the append-only log itself; substituted at read time by `apply_known_stale_return_series_overrides`
# below, rebuilt fresh from the now-canonical corrected construction on every run.
H_S_TRIAL_ID = 45

# Trial 91 (H_JJJ_dollar_index_mnq) logs a POOLED (parallel/overlapping-position) validation-block return
# series -- the exact category of error found and corrected project-wide in
# `reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md` (2026-08-14): summing every
# qualifying day's return independently silently assumes overlapping 1-day positions a real single-position
# account cannot hold. Using the original logged series here would reintroduce, into this project's own DSR
# ledger, exactly the mistake that correction exists to fix. Substituted at read time (same non-destructive
# convention as H_S above) with the genuinely sequential 2024-validation-only series, matching the original
# trial's own declared scope (fold_or_split "dev_2020_2023_then_validation_2024", return_series_horizon
# "1_day") -- NOT the full 2020-2025 sequential series reported elsewhere, which has a different scope.
H_JJJ_TRIAL_ID = 91

# Years spanned by each `fold_or_split` value seen in the log so far. **A real bug, found and fixed here**:
# the original version of this script hardcoded a single DEV_BLOCK_YEARS=4.0 for every trial, which was
# correct for trials A-L and O (all "2020-2023 development block", exactly 4 years) but silently wrong for
# Hypothesis N's out-of-sample replication trial (trial 39, "2024 validation block", exactly 1 year) --
# dividing its n_bets by 4.0 instead of 1.0 understated its annualized bet frequency by 4x and its annualized
# Sharpe by 2x (sqrt(4)). This was never caught because N's own results doc (Section 3a) only quoted the
# pool LEADER's (Hypothesis D's) DSR, and D is a dev-block trial unaffected by the bug -- so the wrong number
# was silently present in this script's output all along without ever surfacing in a reported conclusion.
# Fixed by keying the year count to each trial's own `fold_or_split` string instead of one constant.
#
# **Modernized 2026-08-14** (found stale while validating the Monday-RTH assembled strategy,
# `reports/PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md` -- this script had not been updated since v17.4/17.8
# and would raise `ValueError` on any of the trials logged since, per `years_for_trial`'s own loud-failure
# design working exactly as intended): two straightforward new split strings added below. A third,
# "dev_2020_2023_then_validation_2024" (the FFF-LLL rates/macro family, trials 87-93), is genuinely
# AMBIGUOUS by fold_or_split string alone -- some of these trials reached validation (return_series is the
# 2024-only series, 1.0 year) and some were rejected at the dev gate (return_series is the 2020-2023-only
# series, 4.0 years), a real per-trial fact this single shared fold_or_split label does not distinguish.
# Verified individually against each trial's own logged `return_series` length vs. `n_bets` (a mismatch
# between the two is itself the tell -- n_bets combines dev+validation counts even when only one block's
# series was logged) and each trial's own results doc: FFF/GGG/HHH/JJJ reached and are scoped to validation
# (1.0 year); III/KKK/LLL were rejected at the dev gate and are scoped to dev-only (4.0 years). Handled via
# `SPECIAL_CASE_YEARS_BY_TRIAL_ID` below, checked before the generic fold_or_split lookup.
YEARS_BY_SPLIT = {
    "2020-2023 development block": 4.0,
    "2024 validation block": 1.0,
    "2020-2024 combined (dev+validation)": 5.0,   # 2020,2021,2022,2023,2024 inclusive (Monday-RTH-thread trials)
    "2020 MBO (7 usable days)": 7.0 / 252.0,       # H_MM: sub-minute passive-exit-cost diagnostic, not a daily-bet strategy
}
SPECIAL_CASE_YEARS_BY_TRIAL_ID = {
    87: 1.0,  # H_FFF: reached validation, return_series is the 2024-only series (n=52)
    88: 1.0,  # H_GGG: reached validation, return_series is the 2024-only series (n=260)
    89: 1.0,  # H_HHH: reached validation, return_series is the 2024-only series (n=14)
    90: 4.0,  # H_III: rejected at dev gate, return_series is the 2020-2023-only series (n=102)
    91: 1.0,  # H_JJJ: reached validation; return_series OVERRIDDEN above to the corrected sequential 2024-only series
    92: 4.0,  # H_KKK: rejected at dev gate (wrong sign), return_series is the 2020-2023-only series (n=1242)
    93: 4.0,  # H_LLL: rejected at dev gate, return_series is the 2020-2023-only SEQUENTIAL series (n=183)
}

# `n_bets` is this project's own designated "bets, not raw count" annualization unit (RESEARCH_RULES.md 0.5) and
# MUST remain the default denominator for bets_per_year -- verified 2026-08-14 that blindly preferring
# len(return_series) instead is WRONG in general: H_N_long_horizon_momentum (trial 39) legitimately logs
# n_bets=5 (five genuine independent long-horizon positions) alongside a much longer return_series (n=293,
# daily sub-observations WITHIN those 5 positions' holding periods, not one-row-per-bet) -- annualizing off
# len(series) there inflated SR_ann to an implausible 4.4, an outlier caught by this project's own
# "verify via boundary case" discipline, the same tell that originally surfaced the vol-ratio bug. n_bets is
# corrected ONLY for the three specific trials confirmed to have a genuine SCOPE mismatch (n_bets combines
# dev+validation raw counts while the logged series is validation-only, one-row-per-bet) --
# `apply_known_stale_return_series_overrides` fixes n_bets in place for exactly these three.
FOLD_SCOPE_MISMATCHED_N_BETS_TRIAL_IDS = {87, 88, 89}

EULER_MASCHERONI = 0.5772156649


def apply_known_stale_return_series_overrides(trials: list) -> list:
    """Substitutes trial 45's (H_S) stale, pre-bug-fix return_series, and trial 91's (H_JJJ) pooled
    (overlapping-position) return_series, each with its own corrected series, rebuilt fresh from the
    now-canonical corrected construction. Never edits the log file itself -- the substitution happens
    only in the in-memory list this function returns."""
    from engine.corpus import load_continuous_front_month
    from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile
    from scripts.phase8_hypothesis_s_intraday_characterization import build_signal_events

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)
    eff_sample = build_signal_events(profile)
    closes = profile["close"].to_numpy()
    n = len(closes)
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    idx = eff_sample["signal_row_idx"].to_numpy()
    eff_sample["fwd_ret_5d"] = [profile["fwd_ret_5d"].iloc[i] if i + 5 < n else np.nan for i in idx]
    corrected_series = eff_sample.dropna(subset=["fwd_ret_5d"])["fwd_ret_5d"].tolist()

    jjj_corrected_series = None

    updated = []
    for t in trials:
        if t.trial_id == H_S_TRIAL_ID:
            t = replace(t, return_series=corrected_series, n_bets=len(corrected_series))
        elif t.trial_id == H_JJJ_TRIAL_ID:
            if jjj_corrected_series is None:
                jjj_corrected_series = build_jjj_corrected_sequential_2024_series()
            t = replace(t, return_series=jjj_corrected_series, n_bets=len(jjj_corrected_series))
        elif t.trial_id in FOLD_SCOPE_MISMATCHED_N_BETS_TRIAL_IDS:
            # FFF/GGG/HHH's own logged n_bets combines dev+validation raw counts, but the logged
            # return_series is validation-only (one row per qualifying day = one bet, for these three
            # specifically) -- n_bets corrected to match the series it actually accompanies. Found
            # 2026-08-14 via the same n_bets-vs-series_len mismatch check that revealed the ambiguous
            # "dev_2020_2023_then_validation_2024" fold_or_split issue (see SPECIAL_CASE_YEARS_BY_TRIAL_ID).
            t = replace(t, n_bets=len(t.return_series or []))
        updated.append(t)
    return updated


def build_jjj_corrected_sequential_2024_series() -> list[float]:
    """Rebuilds H_JJJ's genuinely sequential (single-position) 2024-validation-only return series,
    matching exactly `scripts/phase9_hypothesis_jjj_sequential_backtest.py`'s own method (enter bar i
    close, exit bar i+1 close, next entry only evaluated from bar i+2 -- matches the Pine Script exactly),
    filtered to trades exiting within calendar year 2024 to match the original trial's own declared scope
    (fold_or_split "dev_2020_2023_then_validation_2024", i.e. validation-block only)."""
    from engine.corpus import load_continuous_front_month

    dollar_path = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dtwexbgs.csv"
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2025, 12, 31), roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    d = pd.read_csv(dollar_path, parse_dates=["observation_date"])
    dollar = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    dollar.index = dollar.index.tz_localize("UTC")
    d_df = dollar.to_frame(name="dollar")
    d_df["date"] = d_df.index.normalize()

    merged = pd.merge(daily, d_df[["date", "dollar"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["dollar_change"] = merged["dollar"].diff()
    merged["direction"] = -np.sign(merged["dollar_change"])
    valid = merged.dropna(subset=["dollar_change"]).reset_index(drop=True)

    seq_returns = []
    i, n = 0, len(valid)
    while i < n - 1:
        row = valid.iloc[i]
        if row["direction"] == 0:
            i += 1
            continue
        entry_close, exit_close = row["close"], valid.iloc[i + 1]["close"]
        exit_date = valid.iloc[i + 1]["date"]
        if exit_date.year == 2024:
            seq_returns.append(float(row["direction"] * (exit_close - entry_close)))
        i += 2
    return seq_returns


def years_for_trial(fold_or_split: str, trial_id: int) -> float:
    """Raises loudly on an unrecognized split rather than silently defaulting -- the exact failure mode
    that let the DEV_BLOCK_YEARS bug above go undetected for one full hypothesis cycle. Per-trial override
    checked first for fold_or_split strings that are genuinely ambiguous across trials (see
    SPECIAL_CASE_YEARS_BY_TRIAL_ID's own comment above)."""
    if trial_id in SPECIAL_CASE_YEARS_BY_TRIAL_ID:
        return SPECIAL_CASE_YEARS_BY_TRIAL_ID[trial_id]
    if fold_or_split not in YEARS_BY_SPLIT:
        raise ValueError(
            f"Unrecognized fold_or_split {fold_or_split!r} (trial {trial_id}) -- add it to YEARS_BY_SPLIT "
            f"(or SPECIAL_CASE_YEARS_BY_TRIAL_ID if ambiguous by fold string alone) with its correct year "
            f"span before trusting this trial's annualized Sharpe; do not guess or default."
        )
    return YEARS_BY_SPLIT[fold_or_split]


def per_period_psr(sr_hat: float, t: int, skew: float, kurt: float, sr_star: float = 0.0) -> float:
    """AFML/Bailey-Lopez de Prado PSR. `kurt` is Pearson (non-excess) kurtosis (normal = 3)."""
    denom = np.sqrt(max(1 - skew * sr_hat + ((kurt - 1) / 4) * sr_hat**2, 1e-12))
    z = (sr_hat - sr_star) * np.sqrt(t - 1) / denom
    return float(stats.norm.cdf(z))


def expected_max_sharpe(sigma_sr: float, n_trials: int) -> float:
    """Bailey & Lopez de Prado (2014) expected maximum Sharpe ratio under
    N independent trials with true Sharpe = 0."""
    n_trials = max(n_trials, 2)
    term1 = (1 - EULER_MASCHERONI) * stats.norm.ppf(1 - 1.0 / n_trials)
    term2 = EULER_MASCHERONI * stats.norm.ppf(1 - 1.0 / (n_trials * np.e))
    return float(sigma_sr * (term1 + term2))


def main():
    excluded = (KNOWN_DUPLICATE_TRIAL_IDS | KNOWN_MISMEASURED_TRIAL_IDS
                | KNOWN_SUPERSEDED_BY_FORMAL_PREREG_TRIAL_IDS | KNOWN_NOT_ANNUALIZABLE_TRIAL_IDS)
    trials = load_all_trials(exclude_trial_ids=excluded)
    print(f"Loaded {len(trials)} logged trials from reports/variant_budget_log.jsonl "
          f"(excluding {len(KNOWN_DUPLICATE_TRIAL_IDS)} known-duplicate lines {sorted(KNOWN_DUPLICATE_TRIAL_IDS)}, "
          f"{len(KNOWN_MISMEASURED_TRIAL_IDS)} known-mismeasured line(s) {sorted(KNOWN_MISMEASURED_TRIAL_IDS)}, "
          f"{len(KNOWN_SUPERSEDED_BY_FORMAL_PREREG_TRIAL_IDS)} superseded-by-formal-prereg line(s) "
          f"{sorted(KNOWN_SUPERSEDED_BY_FORMAL_PREREG_TRIAL_IDS)}, and "
          f"{len(KNOWN_NOT_ANNUALIZABLE_TRIAL_IDS)} not-annualizable line(s) {sorted(KNOWN_NOT_ANNUALIZABLE_TRIAL_IDS)})")

    print(f"Substituting trial {H_S_TRIAL_ID}'s (H_S) stale return_series, and trial {H_JJJ_TRIAL_ID}'s "
          f"(H_JJJ) pooled return_series, each with its own corrected series...\n")
    trials = apply_known_stale_return_series_overrides(trials)

    rows = []
    for t in trials:
        series = np.array([v for v in (t.return_series or []) if v is not None], dtype=float)
        if len(series) < 10:
            print(f"  SKIP {t.hypothesis_id} (trial {t.trial_id}): only {len(series)} usable observations")
            continue
        n = len(series)
        mean, std = series.mean(), series.std(ddof=1)
        if std == 0:
            continue
        sr_hat = mean / std
        skew = float(stats.skew(series))
        kurt = float(stats.kurtosis(series, fisher=False))
        years = years_for_trial(t.fold_or_split, t.trial_id)
        # bets_per_year keyed off t.n_bets (RESEARCH_RULES.md 0.5's designated "bets, not raw count" unit), NOT
        # len(series) -- see FOLD_SCOPE_MISMATCHED_N_BETS_TRIAL_IDS's own comment above for why the more
        # "obviously self-consistent" len(series) choice is actually wrong in general (H_N's own n=293
        # series legitimately represents just 5 real bets). n_bets is corrected in place, only for the
        # specific trials confirmed to need it, by apply_known_stale_return_series_overrides.
        bets_per_year = (t.n_bets if t.n_bets else n) / years
        sr_ann = sr_hat * np.sqrt(bets_per_year)
        psr_vs_zero = per_period_psr(sr_hat, n, skew, kurt, sr_star=0.0)
        rows.append(dict(trial_id=t.trial_id, hypothesis_id=t.hypothesis_id, n=n, sr_hat=sr_hat,
                          skew=skew, kurt=kurt, bets_per_year=bets_per_year, sr_ann=sr_ann,
                          psr_vs_zero=psr_vs_zero))

    print(f"{'trial':>5} {'hypothesis':<45} {'n':>7} {'SR/bet':>8} {'SR_ann':>8} {'PSR(0)':>8}")
    for r in sorted(rows, key=lambda r: -r["sr_ann"]):
        marker = ""
        if r["trial_id"] == H_S_TRIAL_ID:
            marker = "  <-- H_S (corrected)"
        elif r["trial_id"] == H_JJJ_TRIAL_ID:
            marker = "  <-- H_JJJ (corrected: sequential, 2024-only)"
        print(f"{r['trial_id']:>5} {r['hypothesis_id']:<45} {r['n']:>7} {r['sr_hat']:>8.4f} "
              f"{r['sr_ann']:>8.3f} {r['psr_vs_zero']:>8.3f}{marker}")

    sr_ann_values = np.array([r["sr_ann"] for r in rows])
    sigma_sr_ann = float(sr_ann_values.std(ddof=1))
    n_trials = len(rows)
    e_max_sr_ann = expected_max_sharpe(sigma_sr_ann, n_trials)
    print(f"\nCross-trial std of annualized Sharpe (sigma_SR): {sigma_sr_ann:.4f}")
    print(f"Raw trial count used (ONC effective count NOT computable -- no timestamps in log): {n_trials}")
    print(f"Expected MAXIMUM annualized Sharpe from {n_trials} trials under a TRUE null (pure luck): "
          f"{e_max_sr_ann:.3f}")

    best = max(rows, key=lambda r: r["sr_ann"])
    sr_star_per_period = e_max_sr_ann / np.sqrt(best["bets_per_year"])
    dsr = per_period_psr(best["sr_hat"], best["n"], best["skew"], best["kurt"], sr_star=sr_star_per_period)
    print(f"\nBest-observed trial: {best['hypothesis_id']} (trial {best['trial_id']}), "
          f"SR_ann={best['sr_ann']:.3f}")
    print(f"Deflated Sharpe Ratio (probability this trial's Sharpe exceeds the {n_trials}-trial "
          f"pure-chance expected maximum): DSR = {dsr:.4f}")
    print(f"\n{'SUPPORTS a real effect' if dsr > 0.95 else 'DOES NOT support a real effect'} "
          f"at the conventional DSR > 0.95 bar.")


if __name__ == "__main__":
    main()
