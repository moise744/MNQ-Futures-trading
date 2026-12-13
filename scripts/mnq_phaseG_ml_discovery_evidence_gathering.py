"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase G, first
screen: ML-assisted discovery. Per Part I Sec 25, Phase G comes only
"once the manual phases have been genuinely worked through" -- this
session has now run 7 Phase A, 4 Phase B, 3 Phase C, 3 Phase D, and 1
Phase E screen, plus 6 literature-grounded replications and 1 explicit
volume variant (23+ distinct constructions total), satisfying that bar.

This is a genuine ML Discovery Workflow per Part II Sec II.5, not a
single black-box model run: (1) a reasoned, not exhaustive, feature set,
each with its own stated reason it might carry information, drawn
directly from mechanisms already investigated this session; (2) MDI,
MDA, and SFI feature-importance methods used TOGETHER, never just one;
(3) an unsupervised PCA-ranking cross-check against the supervised MDA
ranking; (4) discovery and economic significance kept as separate
questions -- this script addresses (1)-(3) only; a feature surviving
here would still need its own freeze-and-confirm pass (Part I Sec 9)
before being treated as anything more than a Discovery-phase lead.

Purged, embargoed walk-forward CV (Part II Sec II.5's own non-negotiable
requirement for any technique using overlapping-window features/labels)
reuses `engine/features/purged_cv.py`'s existing, already-validated
purge/embargo mechanics from the archived MBO-era program (Part II
Sec II.8's own reuse discipline) -- adapted here to a forward-return
classification label at day-level fold boundaries.

Budget-free Discovery-phase work (RESEARCH_RULES.md Part II Sec II.12) -- ML
surfacing a feature is NOT itself a hypothesis or a claim of edge; per
Part I Sec 8, any interesting result here would need its own
independent, manually-specified freeze-and-confirm pass before being
treated as more than a Discovery-phase lead. No variant budget consumed.

Data scope (Part I Sec 3): pure OHLC only, RTH session only, PLUS one
explicitly-labeled volume feature (MNQ volume, per Restriction 3) --
its own individual importance is reported separately so a pure-OHLC-only
reading of these results remains possible.

Label: forward 10-minute return SIGN (a simple, side-agnostic
classification target -- not the full triple-barrier method available in
`engine/features/triple_barrier.py`, reserved for a future, more
elaborate pass if this screen surfaces something worth pursuing further).
"""
from __future__ import annotations

import warnings
from datetime import date

import numpy as np
import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.decomposition import PCA
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler

from engine.corpus import load_continuous_front_month
from engine.features.purged_cv import apply_purge_and_embargo

warnings.filterwarnings("ignore")

RTH_START, RTH_END = "09:30", "16:00"
FORWARD_HORIZON = 10  # minutes, matching the most common horizon used across this session's screens
DEV_YEARS = [2020, 2021, 2022]
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
EMBARGO_DAYS = 2
LABEL_HORIZON_DAYS = 1  # 10-minute label can never span more than the current trading day

FEATURES = [
    "ret_5m_z",            # Phase A1: 5-min return z-scored vs. trailing 20d vol -- extreme-move reversal
    "streak_len",          # Phase A2: consecutive same-direction bar count -- persistence/exhaustion
    "body_ratio",          # Phase A3: candle body / range -- rejection/conviction geometry
    "lower_wick_ratio",    # Phase A3: lower wick / range -- bullish rejection signature
    "upper_wick_ratio",    # Phase A3: upper wick / range -- bearish rejection signature
    "compression_ratio",   # Phase A4: 15-bar range / causal 20d ATR -- volatility contraction regime
    "dist_to_pdh",         # Phase A5: distance to prior-day high (in causal vol units) -- level proximity
    "dist_to_pdl",         # Phase A5: distance to prior-day low (in causal vol units) -- level proximity
    "minutes_since_open",  # Phase C: time-of-day, session-relative position
    "day_of_week",         # Phase C2: calendar day-of-week effect
    "daily_realized_vol",  # Phase D1/D2: trailing 20d realized vol regime
    "daily_realized_skew", # Phase D3: trailing 20d realized skew regime
    "volume_z",            # EXPLICIT OHLC+VOLUME feature (Part I Sec 3 Restriction 3) -- reported separately
]


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["trade_date"] = df.index.date
    df["log_close"] = np.log(df["close"])

    ret_5m = df["log_close"].diff(5)
    ret_5m_vol = ret_5m.rolling(20 * 390).std().shift(1)
    df["ret_5m_z"] = ret_5m / ret_5m_vol

    bar_dir = np.sign(df["close"] - df["open"])
    streak = np.zeros(len(df), dtype=int)
    cur_dir = bar_dir.to_numpy()
    for i in range(len(df)):
        if i == 0 or cur_dir[i] == 0 or cur_dir[i] != cur_dir[i - 1]:
            streak[i] = 1 if cur_dir[i] != 0 else 0
        else:
            streak[i] = streak[i - 1] + 1
    df["streak_len"] = streak

    rng = (df["high"] - df["low"]).replace(0, np.nan)
    df["body_ratio"] = (df["close"] - df["open"]).abs() / rng
    df["lower_wick_ratio"] = (df[["close", "open"]].min(axis=1) - df["low"]) / rng
    df["upper_wick_ratio"] = (df["high"] - df[["close", "open"]].max(axis=1)) / rng

    roll_high = df["high"].rolling(15).max()
    roll_low = df["low"].rolling(15).min()
    atr_norm = (df["high"] - df["low"]).rolling(20 * 390).mean().shift(1)
    df["compression_ratio"] = (roll_high - roll_low) / atr_norm

    daily_high = df.groupby("trade_date")["high"].max()
    daily_low = df.groupby("trade_date")["low"].min()
    prior_day_high = daily_high.shift(1)
    prior_day_low = daily_low.shift(1)
    df["prior_day_high"] = df["trade_date"].map(prior_day_high)
    df["prior_day_low"] = df["trade_date"].map(prior_day_low)
    daily_vol_norm = ret_5m_vol  # reuse the same causal vol scale for distance normalization
    df["dist_to_pdh"] = (df["close"] - df["prior_day_high"]) / df["close"] / (daily_vol_norm.abs() + 1e-9)
    df["dist_to_pdl"] = (df["close"] - df["prior_day_low"]) / df["close"] / (daily_vol_norm.abs() + 1e-9)

    idx_ny = df.index
    df["minutes_since_open"] = (idx_ny.hour - 9) * 60 + (idx_ny.minute - 30)
    df["day_of_week"] = idx_ny.dayofweek

    daily_open = df.groupby("trade_date")["open"].first()
    daily_close = df.groupby("trade_date")["close"].last()
    daily_ret = np.log(daily_close) - np.log(daily_open)
    daily_vol = daily_ret.rolling(20).std().shift(1)
    daily_skew = daily_ret.rolling(20).skew().shift(1)
    df["daily_realized_vol"] = df["trade_date"].map(daily_vol)
    df["daily_realized_skew"] = df["trade_date"].map(daily_skew)

    vol_mean = df["volume"].rolling(20 * 390).mean().shift(1)
    vol_std = df["volume"].rolling(20 * 390).std().shift(1)
    df["volume_z"] = (df["volume"] - vol_mean) / vol_std

    fwd_ret = df["log_close"].shift(-FORWARD_HORIZON) - df["log_close"]
    df["label"] = (fwd_ret > 0).astype(int)
    df["label"] = df["label"].where(fwd_ret != 0)  # drop exact-flat forward moves
    return df


def run_purged_walkforward(train_df: pd.DataFrame) -> tuple[list[float], list[dict]]:
    """Expanding-window, annual folds within the dev block, purged and embargoed at each
    fold boundary via the existing engine/features/purged_cv.py mechanics."""
    aucs = []
    fold_importances = []
    for i in range(1, len(DEV_YEARS)):
        test_year = DEV_YEARS[i]
        test_start, test_end = date(test_year, 1, 1), date(test_year + 1, 1, 1)
        train_dates_all = sorted(set(train_df["trade_date"]))
        kept_dates = set(apply_purge_and_embargo(
            train_dates_all, test_start, test_end, LABEL_HORIZON_DAYS, EMBARGO_DAYS
        ))
        fold_train = train_df[train_df["trade_date"].isin(kept_dates) & (train_df["trade_date"] < test_start)]
        fold_test = train_df[(train_df["trade_date"] >= test_start) & (train_df["trade_date"] < test_end)]

        fold_train = fold_train.dropna(subset=FEATURES + ["label"])
        fold_test = fold_test.dropna(subset=FEATURES + ["label"])
        if len(fold_train) < 1000 or len(fold_test) < 1000:
            continue

        model = LGBMClassifier(n_estimators=150, max_depth=5, learning_rate=0.05,
                                subsample=0.8, colsample_bytree=0.8, random_state=0, verbosity=-1)
        model.fit(fold_train[FEATURES], fold_train["label"])
        pred = model.predict_proba(fold_test[FEATURES])[:, 1]
        auc = roc_auc_score(fold_test["label"], pred)
        aucs.append(auc)
        fold_importances.append(dict(zip(FEATURES, model.feature_importances_)))
        print(f"  Fold {i} (train < {test_start}, test {test_start}..{test_end}): "
              f"train n={len(fold_train):,}, test n={len(fold_test):,}, AUC={auc:.4f}")
    return aucs, fold_importances


def compute_mda(train_df: pd.DataFrame) -> dict:
    """Mean Decrease Accuracy: for the LAST (largest) fold, permute each feature and measure
    the AUC drop -- the honest out-of-sample importance measure (Part II Sec II.5)."""
    test_year = DEV_YEARS[-1]
    test_start, test_end = date(test_year, 1, 1), date(test_year + 1, 1, 1)
    train_dates_all = sorted(set(train_df["trade_date"]))
    kept_dates = set(apply_purge_and_embargo(
        train_dates_all, test_start, test_end, LABEL_HORIZON_DAYS, EMBARGO_DAYS
    ))
    fold_train = train_df[train_df["trade_date"].isin(kept_dates) & (train_df["trade_date"] < test_start)].dropna(subset=FEATURES + ["label"])
    fold_test = train_df[(train_df["trade_date"] >= test_start) & (train_df["trade_date"] < test_end)].dropna(subset=FEATURES + ["label"])

    model = LGBMClassifier(n_estimators=150, max_depth=5, learning_rate=0.05,
                            subsample=0.8, colsample_bytree=0.8, random_state=0, verbosity=-1)
    model.fit(fold_train[FEATURES], fold_train["label"])
    baseline_auc = roc_auc_score(fold_test["label"], model.predict_proba(fold_test[FEATURES])[:, 1])

    mda = {}
    rng = np.random.RandomState(0)
    for feat in FEATURES:
        permuted = fold_test.copy()
        permuted[feat] = rng.permutation(permuted[feat].to_numpy())
        permuted_auc = roc_auc_score(permuted["label"], model.predict_proba(permuted[FEATURES])[:, 1])
        mda[feat] = baseline_auc - permuted_auc  # positive = feature helps; negative = overfit signature
    return {"baseline_auc": baseline_auc, "mda": mda}


def compute_sfi(train_df: pd.DataFrame) -> dict:
    """Single Feature Importance: train a model on EACH feature alone, evaluate on the last
    fold -- immune to substitution effects, blind to interactions (Part II Sec II.5)."""
    test_year = DEV_YEARS[-1]
    test_start, test_end = date(test_year, 1, 1), date(test_year + 1, 1, 1)
    train_dates_all = sorted(set(train_df["trade_date"]))
    kept_dates = set(apply_purge_and_embargo(
        train_dates_all, test_start, test_end, LABEL_HORIZON_DAYS, EMBARGO_DAYS
    ))
    fold_train = train_df[train_df["trade_date"].isin(kept_dates) & (train_df["trade_date"] < test_start)].dropna(subset=FEATURES + ["label"])
    fold_test = train_df[(train_df["trade_date"] >= test_start) & (train_df["trade_date"] < test_end)].dropna(subset=FEATURES + ["label"])

    sfi = {}
    for feat in FEATURES:
        model = LGBMClassifier(n_estimators=100, max_depth=3, learning_rate=0.05, random_state=0, verbosity=-1)
        model.fit(fold_train[[feat]], fold_train["label"])
        pred = model.predict_proba(fold_test[[feat]])[:, 1]
        sfi[feat] = roc_auc_score(fold_test["label"], pred)
    return sfi


def compute_pca_ranking(train_df: pd.DataFrame) -> dict:
    """Unsupervised PCA-ranking cross-check (Part II Sec II.5): rank features by their own
    loading magnitude on the first 3 principal components, label-blind."""
    clean = train_df.dropna(subset=FEATURES)
    X = StandardScaler().fit_transform(clean[FEATURES])
    pca = PCA(n_components=3, random_state=0)
    pca.fit(X)
    loadings = np.abs(pca.components_).mean(axis=0)  # mean |loading| across top-3 PCs
    return dict(zip(FEATURES, loadings))


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    feat = build_features(rth)
    dev = feat[(feat.index.date >= date(DEV_YEARS[0], 1, 1)) & (feat.index.date < date(DEV_YEARS[-1] + 1, 1, 1))]
    val = feat[(feat.index.date >= pd.Timestamp(VAL_START).date()) & (feat.index.date <= pd.Timestamp(VAL_END).date())]

    print(f"\n{'=' * 78}\nPurged/embargoed walk-forward CV within development block ({DEV_YEARS})")
    print("=" * 78)
    aucs, fold_importances = run_purged_walkforward(dev)
    print(f"\n  Mean fold AUC: {np.mean(aucs):.4f} (0.5 = no skill)")

    print(f"\n{'=' * 78}\nMDI (mean feature_importances_ across folds)")
    print("=" * 78)
    mdi_avg = {f: np.mean([fi[f] for fi in fold_importances]) for f in FEATURES}
    for f, v in sorted(mdi_avg.items(), key=lambda x: -x[1]):
        print(f"  {f:<22} {v:.1f}")

    print(f"\n{'=' * 78}\nMDA (out-of-sample AUC drop under permutation, last dev fold)")
    print("=" * 78)
    mda_result = compute_mda(dev)
    print(f"  baseline AUC: {mda_result['baseline_auc']:.4f}")
    for f, v in sorted(mda_result["mda"].items(), key=lambda x: -x[1]):
        flag = " [NEGATIVE -- overfit signature]" if v < 0 else ""
        print(f"  {f:<22} {v:+.5f}{flag}")

    print(f"\n{'=' * 78}\nSFI (single-feature AUC, last dev fold)")
    print("=" * 78)
    sfi_result = compute_sfi(dev)
    for f, v in sorted(sfi_result.items(), key=lambda x: -x[1]):
        print(f"  {f:<22} AUC={v:.4f}")

    print(f"\n{'=' * 78}\nPCA ranking (unsupervised, label-blind, mean |loading| top-3 PCs)")
    print("=" * 78)
    pca_result = compute_pca_ranking(dev)
    for f, v in sorted(pca_result.items(), key=lambda x: -x[1]):
        print(f"  {f:<22} {v:.4f}")

    print(f"\n{'=' * 78}\nFINAL HELD-OUT VALIDATION-BLOCK TEST (one-shot, {VAL_START}..{VAL_END})")
    print("=" * 78)
    dev_clean = dev.dropna(subset=FEATURES + ["label"])
    val_clean = val.dropna(subset=FEATURES + ["label"])
    final_model = LGBMClassifier(n_estimators=150, max_depth=5, learning_rate=0.05,
                                  subsample=0.8, colsample_bytree=0.8, random_state=0, verbosity=-1)
    final_model.fit(dev_clean[FEATURES], dev_clean["label"])
    val_pred = final_model.predict_proba(val_clean[FEATURES])[:, 1]
    val_auc = roc_auc_score(val_clean["label"], val_pred)
    print(f"  Full-dev-trained model, validation-block AUC: {val_auc:.4f} (n={len(val_clean):,})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (Part I Sec 8/25 Phase G -- not a hypothesis, no budget consumed)")
    print("=" * 78)
    print("A feature ranking highly consistent across MDI, MDA, SFI, AND the label-blind PCA check")
    print("would be genuine cross-validated evidence worth a manual freeze-and-confirm pass (Part I Sec 9).")
    print("Negative MDA values are this method's own signature of overfitting to that feature's in-sample")
    print("noise (Part II Sec II.5) -- treat them as 'worthless,' not as a modeling bug to fix.")


if __name__ == "__main__":
    main()
