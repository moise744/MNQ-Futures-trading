"""Free (no variant-budget cost) Discovery-phase screen -- META-LABELING
(Lopez de Prado's own explicitly self-attributed original contribution,
AFML Chapter 3), the second AFML technique flagged as read-but-never-
empirically-applied in this project's own reading notes
(`reports/PHASE1_AFML_NOTES.md`, Q3.1: "Does meta-labeling's claimed
overfitting-limiting and F1-improving property actually hold when
tested on this project's own MNQ research? ... open until Phase 5+.").

Directly per the owner's own explicit "be dynamic in all angles"
direction, and directly motivated by ml3/ml4's own finding that raw ML
direction-prediction from volatility features alone does not work: the
architecture AFML actually recommends for exactly this situation is
NOT "predict direction from scratch with ML" -- it is "keep a
mechanism-first, explainable PRIMARY signal (RESEARCH_RULES.md 0.6's own
name-the-loser standard), and use ML only for a SECONDARY accept/reject
filter on that already-existing signal" (RESEARCH_RULES.md 0.5's own now-
formalized ML Discovery Workflow, applied here to a genuinely different
architecture than ml3/ml4's own raw-prediction approach).

Primary signal, reused verbatim (RESEARCH_RULES.md 0.11): Hypothesis JJJJJJJ's
own EMA-pullback-and-resume trend-continuation trigger
(`ema_pullback_trend_continuation_evidence_gathering.py`) -- already
formally closed as NOT SUPPORTED (a real dev-block signal, p=0.0136,
that decayed on 2024 validation, mean collapsing ~7x). Genuinely NEW
research question here, not a re-test of that closed hypothesis
(RESEARCH_RULES.md 0.7/0.22): does a SECONDARY ML filter, trained on volatility-
regime meta-features known at each trade's own entry time, identify a
SUBSET of these already-fired trades that performs better out-of-sample
than the raw, unconditioned signal? This is architecturally distinct
from JJJJJJJ's own closed question ("does the raw signal work") --
meta-labeling never asks the primary model to find direction, it asks a
secondary model whether to trust a specific instance of a signal that
already exists.

Meta-features (known causally at each trade's own entry): gex, vxn,
vol_20d (this project's own already-validated volatility/regime
predictors -- the same three GEX/VXN/vol_20d features ml3/ml4 already
showed carry no useful RAW directional information on their own; the
meta-labeling question is whether they instead carry FILTERING
information, a materially different, AFML-motivated question), plus the
primary signal's own direction (long/short) and day-of-week.

F1 scoring for the meta-classifier's own CV selection (AFML's own
explicit recommendation for meta-labeling specifically, since a
trivial always-reject classifier scores misleadingly well on raw
accuracy under class imbalance -- reused from this project's own
already-documented Chapter 9 reading, not invented fresh).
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

from engine.features.purged_cv import apply_purge_and_embargo, generate_annual_expanding_folds
from scripts.ema_pullback_trend_continuation_evidence_gathering import build_trades
from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex, load_vxn, prior_value
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

N_EST, MAX_DEPTH, MAX_FEAT = 300, 4, "sqrt"
PURGE_DAYS = 14
EMBARGO_DAYS = 17
MATERIALITY_POINTS = 0.5  # matching this signal's own already-established 1-minute-frequency-class
# floor (JJJJJJJ's own pre-registration, itself matching the SSS/WWW precedent), not reverse-engineered.


def build_meta_dataset(daily_gex: pd.Series, daily_vxn: pd.Series) -> pd.DataFrame:
    print("Loading MNQ RTH bars, 2020-2024, building EMA-pullback primary-signal trades...")
    rth = build_rth_bars(date(2020, 1, 1), date(2024, 12, 31))
    trades = build_trades(rth)
    print(f"  {len(trades)} primary-signal trades")

    trades = trades.copy()
    trades["date"] = pd.to_datetime(trades["date"])
    trades["gex"] = prior_value(daily_gex, pd.DatetimeIndex(trades["date"])).to_numpy()
    trades["vxn"] = prior_value(daily_vxn, pd.DatetimeIndex(trades["date"])).to_numpy()

    # vol_20d: trailing 20-day realized daily-return volatility, known strictly before each trade's own date.
    daily_close = rth.groupby("trading_date")["close"].last()
    daily_close.index = pd.to_datetime(daily_close.index)
    daily_log_ret = np.log(daily_close).diff()
    vol_20d = daily_log_ret.rolling(20).std().shift(1)
    trades["vol_20d"] = prior_value(vol_20d.dropna(), trades["date"]).to_numpy()
    # (prior_value already enforces strict-before; vol_20d itself is already shifted -- this double
    # -causality is intentional and conservative, not redundant: prior_value finds the latest available
    # daily bar strictly before the trade's own date, matching gex/vxn's own convention exactly.)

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
    print(f"\nMeta-classifier OOS F1 (predicting win/loss of an already-fired primary signal): {f1:.4f}")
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
        print(f"\nImprovement over raw: mean +{filt_mean - raw_mean:+.4f}pt, "
              f"win rate +{(filtered>0).mean() - (oof_pnl>0).mean():+.1%}")
    else:
        print(f"Only {len(filtered)} filtered trades -- too few to evaluate.")

    # Feature importance for the meta-classifier (a single full-sample fit, descriptive only).
    clf_full = RandomForestClassifier(n_estimators=N_EST, max_depth=MAX_DEPTH, max_features=MAX_FEAT,
                                       max_samples=1.0, random_state=0, n_jobs=-1, class_weight="balanced")
    clf_full.fit(X, y)
    importances = pd.Series(clf_full.feature_importances_, index=X.columns).sort_values(ascending=False)
    print(f"\nMeta-classifier feature importances (full-sample MDI, descriptive only):\n{importances}")


if __name__ == "__main__":
    main()
