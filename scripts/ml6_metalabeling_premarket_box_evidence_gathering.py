"""Free (no variant-budget cost) Discovery-phase screen -- META-LABELING
applied to a SECOND, genuinely different primary signal, directly testing
whether ml5's own encouraging result generalizes beyond one specific
signal or was itself a one-off.

Primary signal, reused verbatim (RESEARCH_RULES.md 0.11): the already-disclosed,
not-escalated "pre-market box breakout" near-miss
(`premarket_box_breakout_evidence_gathering.py` -- box the 09:00-09:30
ET pre-market consolidation, trade the first RTH break of that box's own
high/low; n=1,027, mean=+1.67pt, p=0.27, correctly signed in ALL 4 dev
years but not individually significant). Genuinely distinct primary
signal from ml5's own EMA-pullback trigger -- a level-breakout
construction, not a moving-average pullback -- so this is a real test of
whether meta-labeling's own architecture (not just its result on one
specific signal) generalizes, not a re-run of ml5.

Same meta-feature set and CV methodology as ml5, reused exactly
(RESEARCH_RULES.md 0.11) for a clean, controlled comparison: gex, vxn, vol_20d
(the same three volatility/regime predictors already shown to carry no
raw directional information but real filtering value on the EMA-pullback
signal), plus the primary signal's own direction and day-of-week.
Purged/embargoed annual-expanding-fold walk-forward CV,
RandomForestClassifier with class_weight="balanced" (this signal is
much less imbalanced than JJJJJJJ's own 24%-win-rate population -- the
box breakout's own base win rate is ~52%, close to the R:R-implied
breakeven of a 1:1 stop/target, so class_weight="balanced" here is a
near-no-op, included only for exact methodological consistency with ml5,
not because it does meaningful work on this signal).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

from engine.corpus import load_continuous_front_month
from engine.features.purged_cv import apply_purge_and_embargo, generate_annual_expanding_folds
from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex, load_vxn, prior_value
from scripts.premarket_box_breakout_evidence_gathering import build_ny_frame, build_trades

N_EST, MAX_DEPTH, MAX_FEAT = 300, 4, "sqrt"
PURGE_DAYS = 14
EMBARGO_DAYS = 17
MATERIALITY_POINTS = 2.0  # matching this signal's own already-established once-daily-frequency-class
# floor (the box breakout's own free screen used the same 2.0pt convention as FFFFFFF/IIIIIII), not
# reverse-engineered -- a genuinely different floor from ml5's 0.5pt because this is a materially
# lower-frequency (~once/day) signal, matching the frequency-based convention RESEARCH_RULES.md 0.5 already uses.


def build_meta_dataset(daily_gex: pd.Series, daily_vxn: pd.Series) -> tuple[pd.DataFrame, list[str]]:
    print("Loading MNQ continuous front-month series, 2020-2024, building pre-market box breakout trades...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    frame = build_ny_frame(df)
    trades = build_trades(frame)
    print(f"  {len(trades)} primary-signal trades")

    trades = trades.copy()
    trades["date"] = pd.to_datetime(trades["date"])
    trades["gex"] = prior_value(daily_gex, pd.DatetimeIndex(trades["date"])).to_numpy()
    trades["vxn"] = prior_value(daily_vxn, pd.DatetimeIndex(trades["date"])).to_numpy()

    daily_close = df.groupby(df.index.tz_convert("America/New_York").date)["close"].last()
    daily_close.index = pd.to_datetime(daily_close.index)
    daily_log_ret = np.log(daily_close).diff()
    vol_20d = daily_log_ret.rolling(20).std().shift(1)
    trades["vol_20d"] = prior_value(vol_20d.dropna(), trades["date"]).to_numpy()

    trades["day_of_week"] = trades["date"].dt.dayofweek.astype(float)
    trades["direction_long"] = (trades["direction"] == 1).astype(float)
    trades["meta_label"] = (trades["pnl"] > 0).astype(int)

    feature_cols = ["gex", "vxn", "vol_20d", "day_of_week", "direction_long"]
    valid = trades[feature_cols].notna().all(axis=1)
    return trades[valid].reset_index(drop=True), feature_cols


def main():
    gex, vxn = load_gex(), load_vxn()
    trades, feature_cols = build_meta_dataset(gex, vxn)
    print(f"  {len(trades)} trades with valid meta-features")
    print(f"  meta-label distribution: {trades['meta_label'].value_counts().to_dict()} "
          f"(win rate {(trades['meta_label']==1).mean():.1%})")

    X = trades[feature_cols]
    y = trades["meta_label"]
    all_dates = [d.date() for d in trades["date"]]
    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023, 2024])

    oof_meta_pred, oof_pnl, oof_true = [], [], []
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
                                      max_samples=1.0, random_state=0, n_jobs=-1, class_weight="balanced")
        clf.fit(X[train_sel], y[train_sel])
        pred = clf.predict(X[test_sel])
        oof_meta_pred.extend(pred.tolist())
        oof_pnl.extend(trades["pnl"][test_sel].tolist())
        oof_true.extend(y[test_sel].tolist())

    oof_meta_pred = np.array(oof_meta_pred)
    oof_pnl = np.array(oof_pnl)
    oof_true = np.array(oof_true)

    f1 = f1_score(oof_true, oof_meta_pred)
    print(f"\nMeta-classifier OOS F1: {f1:.4f}")
    print(f"Meta-classifier OOS accuracy: {(oof_meta_pred == oof_true).mean():.1%} "
          f"(base rate / always-predict-win: {(oof_true == 1).mean():.1%})")

    print(f"\n{'='*70}\nRAW (unfiltered) primary signal, full OOF population\n{'='*70}")
    raw_mean, raw_p = oof_pnl.mean(), stats.ttest_1samp(oof_pnl, 0).pvalue
    print(f"n={len(oof_pnl)} mean={raw_mean:+.4f}pt p={raw_p:.4f} win_rate={(oof_pnl>0).mean():.1%}")

    print(f"\n{'='*70}\nFILTERED: only trades the meta-classifier predicts as a WIN\n{'='*70}")
    filtered = oof_pnl[oof_meta_pred == 1]
    if len(filtered) >= 10:
        filt_mean, filt_p = filtered.mean(), stats.ttest_1samp(filtered, 0).pvalue
        print(f"n={len(filtered)} ({len(filtered)/len(oof_pnl):.1%} of raw) mean={filt_mean:+.4f}pt "
              f"p={filt_p:.4f} win_rate={(filtered>0).mean():.1%}")
        print(f"vs materiality floor {MATERIALITY_POINTS}pt: "
              f"{'CLEARS' if filt_mean > MATERIALITY_POINTS and filt_p < 0.05 else 'does NOT clear'}")
        print(f"\nImprovement over raw: mean {filt_mean - raw_mean:+.4f}pt, "
              f"win rate {(filtered>0).mean() - (oof_pnl>0).mean():+.1%}")
    else:
        print(f"Only {len(filtered)} filtered trades -- too few to evaluate.")

    clf_full = RandomForestClassifier(n_estimators=N_EST, max_depth=MAX_DEPTH, max_features=MAX_FEAT,
                                       max_samples=1.0, random_state=0, n_jobs=-1, class_weight="balanced")
    clf_full.fit(X, y)
    importances = pd.Series(clf_full.feature_importances_, index=X.columns).sort_values(ascending=False)
    print(f"\nMeta-classifier feature importances (full-sample MDI, descriptive only):\n{importances}")


if __name__ == "__main__":
    main()
