"""Free (no variant-budget cost) Discovery-phase screen — genuine ML-
DRIVEN FEATURE DISCOVERY, per Lopez de Prado's own organizing maxim
(this project's own reading notes, `reports/PHASE1_AFML_NOTES.md`
Chapter 8): "Backtesting is not a research tool. Feature importance
is." This is the disciplined, broader follow-up to ml3's own narrow
4-feature prediction test, directly per the owner's own explicit
request: use ML for DISCOVERY (which features carry real information,
via feature importance) rather than only for a single narrow prediction
test, then separately ask whether whatever survives is economically
meaningful.

Methodology, reused verbatim from this project's own already-documented
AFML reading (not invented fresh):
  - MDI (Mean Decrease Impurity) -- fast, in-sample, tree-specific.
  - MDA (Mean Decrease Accuracy / permutation importance) -- slow,
    out-of-sample, via `sklearn.inspection.permutation_importance` on
    each PURGED/EMBARGOED fold's own held-out test set (AFML's own
    explicit requirement: "MDA's CV must be purged and embargoed, for
    the reasons explained in Chapter 7").
  - SFI (Single Feature Importance) -- each feature's OWN standalone
    OOS accuracy, fit alone, immune to substitution effects but blind
    to joint/interaction effects (AFML's own explicitly stated
    complementary limitation).
  - PCA-ranking cross-check -- an UNSUPERVISED ranking (by absolute
    loading on the first principal component, computed WITHOUT ever
    seeing the labels) compared against the supervised MDA ranking via
    Pearson correlation and weighted Kendall's tau. AFML's own stated
    logic: if a supervised method's importance ranking agrees with an
    unsupervised ranking that never saw the labels, that agreement is
    itself confirmatory evidence of real structure, not overfitting
    noise -- this project's own AFML notes flagged this exact check as
    an open question ("Q8.1") to be answered "once real features
    exist" for this project -- this is that answer.

A genuinely broader (9-feature) but still individually-reasoned set,
not a kitchen sink of literally every candidate this session has ever
tested -- each feature has a stated reason, matching ML1's own already-
established feature-naming convention (trend_Nd, vol_20d, day_of_week,
price_location) plus this session's own newly-validated GEX/VXN/own-
range predictors, replacing ML1's Corwin-Schultz/FOMC-proximity
features (which were about a different, microstructure-flavored
mechanism, not reused here since GEX/VXN are the actually-new
information this session discovered).

Reuses the SAME triple-barrier labeling and purged/embargoed-CV
infrastructure as ml3 and the archived ML1 hypothesis (RESEARCH_RULES.md 0.11).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.preprocessing import StandardScaler

from engine.features.purged_cv import apply_purge_and_embargo, generate_annual_expanding_folds
from engine.features.triple_barrier import triple_barrier_labels
from scripts.inside_day_breakout_direction_evidence_gathering import build_daily_ohlc
from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex, load_vxn, prior_value
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

PT_MULT = SL_MULT = 2.0
MAX_HOLDING_BARS = 10
VOL_WINDOW = 20
PURGE_DAYS = 14
EMBARGO_DAYS = 17
MATERIALITY_POINTS = 2.0
N_EST, MAX_DEPTH, MAX_FEAT = 300, 4, "sqrt"  # a single, reasonable, disclosed config -- this round's
# purpose is feature DISCOVERY (importance ranking), not a hyperparameter sweep; one config keeps the
# multiple-testing footprint minimal, per RESEARCH_RULES.md 0.19.


def build_broad_features(daily: pd.DataFrame, gex: pd.Series, vxn: pd.Series) -> pd.DataFrame:
    close, high, low = daily["close"], daily["high"], daily["low"]
    log_ret = np.log(close).diff()
    rth_range = high - low

    feat = pd.DataFrame(index=daily.index)
    feat["gex"] = prior_value(gex, daily.index)
    feat["vxn"] = prior_value(vxn, daily.index)
    feat["own_range_5d"] = rth_range.rolling(5).mean().shift(1)
    feat["trend_5d"] = np.log(close / close.shift(5))
    feat["trend_10d"] = np.log(close / close.shift(10))
    feat["trend_20d"] = np.log(close / close.shift(20))
    feat["vol_20d"] = log_ret.rolling(20).std()
    feat["day_of_week"] = daily.index.dayofweek.astype(float)
    roll_low, roll_high = low.rolling(20).min(), high.rolling(20).max()
    feat["price_location"] = (close - roll_low) / (roll_high - roll_low)
    assert len(feat.columns) == 9, f"expected 9 features, got {len(feat.columns)}"
    return feat


def compute_mda(X: pd.DataFrame, y: pd.Series, all_dates: list, folds) -> pd.Series:
    """MDA via out-of-fold permutation importance, purged+embargoed per fold,
    matching AFML's own explicit requirement."""
    importances_per_fold = []
    for fold in folds:
        train_mask_dates = apply_purge_and_embargo(
            [d for d in all_dates if fold.train_start <= d < fold.train_end],
            fold.test_start, fold.test_end, PURGE_DAYS, EMBARGO_DAYS,
        )
        train_mask_dates = set(train_mask_dates)
        train_sel = np.array([d in train_mask_dates for d in all_dates])
        test_sel = np.array([fold.test_start <= d < fold.test_end for d in all_dates])
        if train_sel.sum() < 50 or test_sel.sum() < 10:
            continue
        clf = RandomForestClassifier(n_estimators=N_EST, max_depth=MAX_DEPTH, max_features=MAX_FEAT,
                                      max_samples=1.0, random_state=0, n_jobs=-1)
        clf.fit(X[train_sel], y[train_sel])
        result = permutation_importance(clf, X[test_sel], y[test_sel], n_repeats=20,
                                         random_state=0, scoring="accuracy", n_jobs=-1)
        importances_per_fold.append(pd.Series(result.importances_mean, index=X.columns))
    if not importances_per_fold:
        return pd.Series(index=X.columns, dtype=float)
    return pd.concat(importances_per_fold, axis=1).mean(axis=1)


def compute_sfi(X: pd.DataFrame, y: pd.Series, all_dates: list, folds) -> pd.Series:
    """Single Feature Importance: each feature's own standalone OOS accuracy."""
    sfi = {}
    for col in X.columns:
        Xc = X[[col]]
        accs = []
        for fold in folds:
            train_mask_dates = apply_purge_and_embargo(
                [d for d in all_dates if fold.train_start <= d < fold.train_end],
                fold.test_start, fold.test_end, PURGE_DAYS, EMBARGO_DAYS,
            )
            train_mask_dates = set(train_mask_dates)
            train_sel = np.array([d in train_mask_dates for d in all_dates])
            test_sel = np.array([fold.test_start <= d < fold.test_end for d in all_dates])
            if train_sel.sum() < 50 or test_sel.sum() < 10:
                continue
            clf = RandomForestClassifier(n_estimators=N_EST, max_depth=MAX_DEPTH, max_features=1,
                                          max_samples=1.0, random_state=0, n_jobs=-1)
            clf.fit(Xc[train_sel], y[train_sel])
            accs.append(clf.score(Xc[test_sel], y[test_sel]))
        sfi[col] = float(np.mean(accs)) if accs else np.nan
    return pd.Series(sfi)


def main():
    print("Loading MNQ RTH bars, dev block 2020-2023, aggregating to daily...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    daily = build_daily_ohlc(rth).set_index("trading_date")
    daily.index = pd.to_datetime(daily.index)
    print(f"  {len(daily)} daily bars")

    gex, vxn = load_gex(), load_vxn()
    features = build_broad_features(daily, gex, vxn)
    print(f"  {features.shape[1]} features built: {list(features.columns)}")

    log_ret = np.log(daily["close"]).diff()
    barrier_vol = log_ret.rolling(VOL_WINDOW).std().shift(1)
    event_index = daily.index[max(VOL_WINDOW, 20) + 5:]
    labels = triple_barrier_labels(daily["high"], daily["low"], daily["close"], event_index, barrier_vol,
                                    PT_MULT, SL_MULT, MAX_HOLDING_BARS)
    lab_df = pd.DataFrame([{"ts": l.event_ts, "label": l.label, "ret": l.realized_log_return}
                            for l in labels]).set_index("ts")

    valid = lab_df["label"].notna() & features.reindex(lab_df.index).notna().all(axis=1)
    X = features.reindex(lab_df.index)[valid]
    y = lab_df["label"][valid].astype(int)
    ret = lab_df["ret"][valid]
    entry_price = daily["close"].reindex(lab_df.index)[valid]
    print(f"  {len(X)} valid labeled events; label distribution: {y.value_counts().to_dict()}")

    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023])
    all_dates = [d.date() for d in X.index]

    # --- MDI: single full-dev-block fit (in-sample, fast, tree-native) ---
    clf_full = RandomForestClassifier(n_estimators=N_EST, max_depth=MAX_DEPTH, max_features=MAX_FEAT,
                                       max_samples=1.0, random_state=0, n_jobs=-1)
    clf_full.fit(X, y)
    mdi = pd.Series(clf_full.feature_importances_, index=X.columns)

    # --- MDA: out-of-fold permutation importance, purged+embargoed ---
    print("\nComputing MDA (out-of-fold permutation importance, purged+embargoed)...")
    mda = compute_mda(X, y, all_dates, folds)

    # --- SFI: each feature alone, OOS accuracy ---
    print("Computing SFI (single-feature OOS accuracy, purged+embargoed)...")
    sfi = compute_sfi(X, y, all_dates, folds)

    # --- PCA ranking: UNSUPERVISED, never sees y ---
    Xs = StandardScaler().fit_transform(X.to_numpy())
    pca = PCA(n_components=1, random_state=0)
    pca.fit(Xs)
    pca_loading = pd.Series(np.abs(pca.components_[0]), index=X.columns)

    summary = pd.DataFrame({"MDI": mdi, "MDA": mda, "SFI_acc": sfi, "PCA_|loading|": pca_loading})
    summary = summary.sort_values("MDA", ascending=False)
    print(f"\n{'='*70}\nFEATURE IMPORTANCE SUMMARY (sorted by MDA)\n{'='*70}")
    print(summary.to_string())

    # --- PCA-vs-MDA agreement check (AFML's own confirmatory-evidence test) ---
    common = mda.dropna().index.intersection(pca_loading.index)
    if len(common) >= 3:
        pearson_r, pearson_p = stats.pearsonr(mda[common], pca_loading[common])
        tau, tau_p = stats.kendalltau(mda[common], pca_loading[common])
        print(f"\nMDA vs. PCA(unsupervised) ranking agreement: Pearson r={pearson_r:+.4f} (p={pearson_p:.4f}), "
              f"Kendall tau={tau:+.4f} (p={tau_p:.4f})")
        print("(AFML's own logic: agreement between a supervised (label-using) ranking and an unsupervised "
              "(label-blind) ranking is confirmatory evidence of real structure, not overfitting noise.)")

    # --- Economic significance of the surviving/top-ranked features, via a small model using ONLY them ---
    top2 = mda.dropna().sort_values(ascending=False).index[:2].tolist()
    print(f"\n{'='*70}\nECONOMIC SIGNIFICANCE CHECK -- model restricted to top-2 MDA features: {top2}\n{'='*70}")
    Xtop = X[top2]
    oof_pred, oof_ret, oof_entry_price = [], [], []
    for fold in folds:
        train_mask_dates = apply_purge_and_embargo(
            [d for d in all_dates if fold.train_start <= d < fold.train_end],
            fold.test_start, fold.test_end, PURGE_DAYS, EMBARGO_DAYS,
        )
        train_mask_dates = set(train_mask_dates)
        train_sel = np.array([d in train_mask_dates for d in all_dates])
        test_sel = np.array([fold.test_start <= d < fold.test_end for d in all_dates])
        if train_sel.sum() < 50 or test_sel.sum() == 0:
            continue
        clf = RandomForestClassifier(n_estimators=N_EST, max_depth=MAX_DEPTH, max_features=MAX_FEAT,
                                      max_samples=1.0, random_state=0, n_jobs=-1)
        clf.fit(Xtop[train_sel], y[train_sel])
        pred = clf.predict(Xtop[test_sel])
        oof_pred.extend(pred.tolist())
        oof_ret.extend(ret[test_sel].tolist())
        oof_entry_price.extend(entry_price[test_sel].tolist())
    oof_pred, oof_ret, oof_entry_price = np.array(oof_pred), np.array(oof_ret), np.array(oof_entry_price)
    bet_mask = oof_pred != 0
    n_bets = int(bet_mask.sum())
    if n_bets >= 10:
        bet_pts = oof_entry_price[bet_mask] * (np.exp(oof_pred[bet_mask] * oof_ret[bet_mask]) - 1)
        sr_hat = bet_pts.mean() / bet_pts.std(ddof=1)
        sr_ann = sr_hat * np.sqrt(n_bets / 4.0)
        t_stat, t_p = stats.ttest_1samp(bet_pts, 0)
        print(f"n_bets={n_bets} mean={bet_pts.mean():+.3f}pts vs materiality floor {MATERIALITY_POINTS}pt "
              f"SR_ann={sr_ann:.3f} t_p={t_p:.4f}")
        print(f"{'CLEARS' if bet_pts.mean() > MATERIALITY_POINTS and t_p < 0.05 else 'does NOT clear'} "
              f"both the materiality floor and p<0.05.")
    else:
        print(f"Only {n_bets} bets -- too few to evaluate.")


if __name__ == "__main__":
    main()
