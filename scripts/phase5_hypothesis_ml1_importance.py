"""Phase 5 -- Hypothesis ML1 feature importance (MDI/MDA/SFI), per
PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md Section 8 -- unconditional
requirement regardless of ML1's own outcome. Re-fits the single best
configuration found by scripts/phase5_hypothesis_ml1_test.py (config 3:
n_estimators=200, max_depth=5, max_features='sqrt') on the full purged/
embargoed folds, computing all three importance measures out-of-fold where
required (MDA, SFI) or in-sample (MDI, with its known caveat)."""
from __future__ import annotations

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from engine.features.purged_cv import apply_purge_and_embargo, generate_annual_expanding_folds
from scripts.phase5_hypothesis_ml1_test import (
    EMBARGO_DAYS, PURGE_DAYS, build_daily_bars, build_features_and_barrier_vol,
)
from engine.features.triple_barrier import triple_barrier_labels

BEST = dict(n_estimators=200, max_depth=5, max_features="sqrt")


def main():
    daily = build_daily_bars()
    features, barrier_vol = build_features_and_barrier_vol(daily)
    from datetime import date
    event_index = daily.index[80:]
    labels = triple_barrier_labels(daily["high"], daily["low"], daily["close"], event_index, barrier_vol,
                                    2.0, 2.0, 10)
    import pandas as pd
    lab_df = pd.DataFrame([{"ts": l.event_ts, "label": l.label} for l in labels]).set_index("ts")
    valid = lab_df["label"].notna() & features.reindex(lab_df.index).notna().all(axis=1)
    X = features.reindex(lab_df.index)[valid]
    y = lab_df["label"][valid].astype(int)
    all_dates = [d.date() for d in X.index]
    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023])

    mdi_per_fold, mda_drops, sfi_scores = [], {c: [] for c in X.columns}, {c: [] for c in X.columns}

    for fold in folds:
        train_dates = set(apply_purge_and_embargo(
            [d for d in all_dates if fold.train_start <= d < fold.train_end],
            fold.test_start, fold.test_end, PURGE_DAYS, EMBARGO_DAYS,
        ))
        train_sel = np.array([d in train_dates for d in all_dates])
        test_sel = np.array([fold.test_start <= d < fold.test_end for d in all_dates])
        if train_sel.sum() < 50 or test_sel.sum() == 0:
            continue

        clf = RandomForestClassifier(random_state=0, n_jobs=-1, **BEST)
        clf.fit(X[train_sel], y[train_sel])
        mdi_per_fold.append(clf.feature_importances_)

        base_pred = clf.predict(X[test_sel])
        base_acc = accuracy_score(y[test_sel], base_pred)

        rng = np.random.default_rng(0)
        for col in X.columns:
            X_perm = X[test_sel].copy()
            X_perm[col] = rng.permutation(X_perm[col].to_numpy())
            perm_acc = accuracy_score(y[test_sel], clf.predict(X_perm))
            mda_drops[col].append(base_acc - perm_acc)

        for col in X.columns:
            clf_sfi = RandomForestClassifier(random_state=0, n_jobs=-1, **BEST)
            clf_sfi.fit(X[[col]][train_sel], y[train_sel])
            sfi_scores[col].append(accuracy_score(y[test_sel], clf_sfi.predict(X[[col]][test_sel])))

    print("=== MDI (mean decrease impurity, in-sample, averaged across folds) ===")
    mdi_mean = np.mean(mdi_per_fold, axis=0)
    for col, val in sorted(zip(X.columns, mdi_mean), key=lambda t: -t[1]):
        print(f"  {col:<20} {val:.4f}")

    print("\n=== MDA (mean decrease accuracy, out-of-fold, averaged across folds) ===")
    for col in sorted(X.columns, key=lambda c: -np.mean(mda_drops[c])):
        print(f"  {col:<20} {np.mean(mda_drops[col]):+.4f}")

    print("\n=== SFI (single feature importance, out-of-fold accuracy, averaged across folds) ===")
    for col in sorted(X.columns, key=lambda c: -np.mean(sfi_scores[c])):
        print(f"  {col:<20} {np.mean(sfi_scores[col]):.4f}")

    print(f"\n(baseline: predicting the majority class alone would score "
          f"{max(y.value_counts(normalize=True)):.4f} accuracy)")


if __name__ == "__main__":
    main()
