"""Discovery-phase evidence-gathering: a genuine multivariate search across
every EXTERNAL/cross-market signal this project has collected this session
(VIX, SKEW, three COT participant categories, overnight return, calendar
features) -- owner-directed ("do all possible... instead of relying on
public strategies, find where unique edges might appear").

Every one of these signals has already failed INDIVIDUALLY (VIX: wrong sign;
SKEW: wrong sign; COT leveraged funds: null; COT retail: null; COT asset
manager: null; overnight-return conditional reversal: null). This is
DELIBERATELY a different question: does a NONLINEAR or CONDITIONAL
COMBINATION of these already-individually-null signals carry joint
information a univariate test cannot see? This is a real, legitimate
question (interaction effects are not reducible to marginal effects) --
but the prior for finding something here should be LOW, stated explicitly
in advance per RESEARCH_RULES.md 0.7's staleness-adjacent discipline: every input
already failed alone, so a joint signal emerging would need to be a genuine
interaction effect, not just noise from having more free parameters to fit.

Distinct from ML1/ML2 (RESEARCH_RULES.md-logged, already-closed, zero signal): those
used MNQ's OWN internal technical features (momentum, volatility, liquidity/
spread state, per `PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md` Sec 5) --
this uses EXTERNAL cross-market/positioning data entirely absent from that
feature set (VIX, SKEW, COT). Non-overlapping feature families, not a
re-run.

Method: RandomForestRegressor (same model class as ML1/ML2), purged/
embargoed annual-expanding-window walk-forward CV
(`engine.features.purged_cv.generate_annual_expanding_folds`), MDA feature
importance on out-of-fold predictions. COT features use a 3-business-day
publication-lag buffer before entering the panel (CFTC's own real
Tuesday-data/Friday-publication schedule) -- more careful than the earlier,
simpler COT correlation checks this session, appropriate here since this
script produces an actual predictive score, not just a description.

NOT a pre-registered hypothesis test. No decision rule beyond "does this
show ANY out-of-fold signal worth developing further" -- reported honestly
either way. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestRegressor

from engine.corpus import load_continuous_front_month
from engine.features.purged_cv import apply_purge_and_embargo, generate_annual_expanding_folds

VIX_PATH = "data/vix/vix_daily_2020_2023.csv"
SKEW_PATH = "data/skew/skew_daily_2020_2025.csv"
COT_PATH = "data/cot/mnq_cot_2020_2025.csv"
HORIZONS = {"5d": 5, "20d": 20}
COT_PUBLICATION_LAG_DAYS = 3


def build_panel() -> pd.DataFrame:
    print("Building MNQ daily closes (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date
    panel = daily[["date_only", "close"]].copy()
    print(f"  {len(panel)} MNQ daily bars")

    # Percentiles are computed on each source's OWN clean, complete series
    # FIRST (dropna, then a contiguous rolling window), then merged back by
    # date -- not computed after a left-merge into the panel, which would
    # leave gaps (VIX/SKEW don't have a row for every MNQ trading day) that
    # poison every 252-day window's completeness check and silently produce
    # an all-NaN column (caught by inspection before trusting this script's
    # output, not assumed correct).
    print("Computing VIX trailing-252d percentile on its own clean series...")
    vix = pd.read_csv(VIX_PATH).dropna(subset=["vix_close"]).sort_values("date").reset_index(drop=True)
    vix["date_only"] = pd.to_datetime(vix["date"], utc=True).dt.date
    vix_arr = vix["vix_close"].to_numpy()
    vix_pctile = np.full(len(vix), np.nan)
    for i in range(252, len(vix)):
        window = vix_arr[i - 252:i + 1]
        vix_pctile[i] = stats.percentileofscore(window, vix_arr[i])
    vix["vix_pctile"] = vix_pctile
    panel = panel.merge(vix[["date_only", "vix_close", "vix_pctile"]], on="date_only", how="left")

    print("Computing SKEW trailing-252d percentile on its own clean series...")
    skew = pd.read_csv(SKEW_PATH).dropna(subset=["skew_close"]).sort_values("date").reset_index(drop=True)
    skew["date_only"] = pd.to_datetime(skew["date"], utc=True).dt.date
    skew_arr = skew["skew_close"].to_numpy()
    skew_pctile = np.full(len(skew), np.nan)
    for i in range(252, len(skew)):
        window = skew_arr[i - 252:i + 1]
        skew_pctile[i] = stats.percentileofscore(window, skew_arr[i])
    skew["skew_pctile"] = skew_pctile
    panel = panel.merge(skew[["date_only", "skew_close", "skew_pctile"]], on="date_only", how="left")

    print("Merging COT (three participant categories, publication-lag-adjusted, forward-filled)...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)
    cot["lev_net_pct_oi"] = (cot["Lev_Money_Positions_Long_All"] - cot["Lev_Money_Positions_Short_All"]) / cot["Open_Interest_All"]
    cot["retail_net_pct_oi"] = (cot["NonRept_Positions_Long_All"] - cot["NonRept_Positions_Short_All"]) / cot["Open_Interest_All"]
    cot["am_net_pct_oi"] = (cot["Asset_Mgr_Positions_Long_All"] - cot["Asset_Mgr_Positions_Short_All"]) / cot["Open_Interest_All"]
    # Publication-lag-adjusted "available as of" date -- the earliest date this
    # report's values are actually knowable, not the Tuesday it describes.
    cot["available_from"] = (cot["Report_Date_as_YYYY-MM-DD"] + pd.Timedelta(days=COT_PUBLICATION_LAG_DAYS)).dt.date

    for col in ["lev_net_pct_oi", "retail_net_pct_oi", "am_net_pct_oi"]:
        values = []
        for d in panel["date_only"]:
            eligible = cot[cot["available_from"] <= d]
            values.append(eligible[col].iloc[-1] if len(eligible) else np.nan)
        panel[col] = values

    print("Computing calendar features and forward-return targets...")
    panel["dow"] = pd.to_datetime(panel["date_only"]).dt.dayofweek
    panel["month"] = pd.to_datetime(panel["date_only"]).dt.month
    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    return panel


def run_purged_cv_model(panel: pd.DataFrame, horizon_label: str, feature_cols: list[str]):
    target_col = f"fwd_ret_{horizon_label}"
    valid = panel.dropna(subset=feature_cols + [target_col]).copy()
    valid["date_only_dt"] = pd.to_datetime(valid["date_only"])
    print(f"\n  {len(valid)} complete-feature rows available for {horizon_label} horizon")

    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023])
    all_preds, all_actuals, all_dates = [], [], []
    importances_per_fold = []

    for fold in folds:
        train_dates_all = valid.loc[valid["date_only_dt"].dt.date < fold.test_start, "date_only"].tolist()
        surviving = set(apply_purge_and_embargo(
            train_dates_all, fold.test_start, fold.test_end,
            label_horizon_days=HORIZONS[horizon_label] * 2,  # generous, calendar-day margin over trading-day horizon
            embargo_days=5,
        ))
        train_mask = valid["date_only"].isin(surviving)
        test_mask = (valid["date_only_dt"].dt.date >= fold.test_start) & (valid["date_only_dt"].dt.date < fold.test_end)
        train_df, test_df = valid[train_mask], valid[test_mask]
        if len(train_df) < 30 or len(test_df) < 10:
            print(f"  Fold {fold.fold_id} ({fold.test_start}-{fold.test_end}): skipped, too few rows "
                  f"(train={len(train_df)}, test={len(test_df)})")
            continue

        model = RandomForestRegressor(n_estimators=200, max_depth=4, min_samples_leaf=10, random_state=0)
        model.fit(train_df[feature_cols], train_df[target_col])
        preds = model.predict(test_df[feature_cols])
        all_preds.extend(preds)
        all_actuals.extend(test_df[target_col].tolist())
        all_dates.extend(test_df["date_only"].tolist())

        # MDA: permute each feature within the test fold, measure OOF correlation drop.
        base_corr = np.corrcoef(preds, test_df[target_col])[0, 1] if len(test_df) > 2 else np.nan
        fold_importance = {}
        rng = np.random.default_rng(0)
        for col in feature_cols:
            permuted = test_df.copy()
            permuted[col] = rng.permutation(permuted[col].to_numpy())
            perm_preds = model.predict(permuted[feature_cols])
            perm_corr = np.corrcoef(perm_preds, test_df[target_col])[0, 1] if len(test_df) > 2 else np.nan
            fold_importance[col] = (base_corr - perm_corr) if not (np.isnan(base_corr) or np.isnan(perm_corr)) else np.nan
        importances_per_fold.append(fold_importance)
        print(f"  Fold {fold.fold_id} ({fold.test_start}-{fold.test_end}): "
              f"train n={len(train_df)}, test n={len(test_df)}, OOF corr={base_corr:+.4f}")

    if len(all_preds) < 10:
        print("  Not enough pooled OOF predictions to evaluate.")
        return

    all_preds, all_actuals = np.array(all_preds), np.array(all_actuals)
    pooled_corr, pooled_p = stats.pearsonr(all_preds, all_actuals)
    naive_mse = np.mean((all_actuals - all_actuals.mean()) ** 2)
    model_mse = np.mean((all_actuals - all_preds) ** 2)
    r2_vs_naive = 1 - model_mse / naive_mse if naive_mse > 0 else np.nan

    print(f"\n  === Pooled out-of-fold result ({horizon_label}, n={len(all_preds)}) ===")
    print(f"  Correlation(predicted, actual) = {pooled_corr:+.4f}, p={pooled_p:.4f}")
    print(f"  R^2 vs. naive mean-baseline = {r2_vs_naive:+.4f} "
          f"({'model beats naive mean' if r2_vs_naive > 0 else 'model is WORSE than just predicting the mean'})")

    avg_importance = {col: np.nanmean([f.get(col, np.nan) for f in importances_per_fold]) for col in feature_cols}
    print("  MDA feature importance (avg OOF-correlation drop when permuted, across folds):")
    for col, imp in sorted(avg_importance.items(), key=lambda x: -abs(x[1]) if not np.isnan(x[1]) else 0):
        print(f"    {col}: {imp:+.4f}")


def main():
    panel = build_panel()

    feature_cols = ["vix_pctile", "skew_pctile", "lev_net_pct_oi", "retail_net_pct_oi",
                     "am_net_pct_oi", "dow", "month"]
    print(f"\nFeature set ({len(feature_cols)} features, all external/cross-market, none overlapping "
          f"ML1/ML2's internal-technical feature set): {feature_cols}")

    for horizon_label in HORIZONS:
        print(f"\n{'='*70}\nHorizon: {horizon_label}\n{'='*70}")
        run_purged_cv_model(panel, horizon_label, feature_cols)

    print("\nDiscovery-phase evidence-gathering only. No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
