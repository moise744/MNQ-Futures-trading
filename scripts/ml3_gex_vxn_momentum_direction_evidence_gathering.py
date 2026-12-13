"""Free (no variant-budget cost) Discovery-phase screen -- a disciplined,
small-feature-set machine-learning test of whether MNQ's own newly-
validated MAGNITUDE predictors (GEX, VXN), combined with MNQ's own
short-term momentum, carry DIRECTIONAL information a single linear test
cannot capture (an interaction effect between volatility regime and
momentum, not a kitchen-sink combination of every candidate this
session has tried).

Directly motivated by the owner's own explicit question: "we have found
volatility things... what if we use machine learning? we remain with
direction, right?" This is the disciplined version of that idea, per
RESEARCH_RULES.md 0.5's own strict requirements for ML work:
  - REUSES this project's own already-established, disciplined ML
    infrastructure verbatim (`engine.features.triple_barrier`,
    `engine.features.purged_cv`), the exact same machinery Hypothesis
    ML1/ML2 already used successfully (from the archived pre-GEX/VXN
    era of this project) -- not reinvented, per RESEARCH_RULES.md 0.11.
  - A SMALL, curated, mechanism-motivated feature set (4 features, not
    a kitchen-sink of every candidate this session has tested) --
    "undirected feature mining across arbitrary indicator libraries" is
    exactly what RESEARCH_RULES.md 0.5 warns against most forcefully.
  - Purged + embargoed annual-expanding-fold walk-forward CV, matching
    ML1's own already-verified methodology exactly.
  - PSR reported alongside the raw Sharpe, matching this project's own
    "PSR first, then DSR" standard convention.

Feature set, each independently motivated (not chosen post-hoc):
  gex        -- dealer Gamma Exposure, known as of the prior close
                (RRRRRR's own already-validated magnitude predictor;
                mechanistically directional too -- negative gamma means
                dealers are FORCED to trade WITH price direction,
                amplifying whatever move is underway).
  vxn        -- CBOE Nasdaq-100 Volatility Index, known as of the prior
                close (AAAAAAA's own already-validated magnitude
                predictor).
  own_range_5d -- MNQ's own trailing 5-day average RTH range, known as
                of the prior close (a short causal magnitude measure in
                the spirit of the already-validated NNNNNN/trailing-
                range family, but at a materially shorter, disclosed
                window than that family's own already-closed
                constructions -- not a re-test of any of them).
  trend_5d   -- MNQ's own trailing 5-day log return (momentum), the
                feature whose OWN predictive power a genuine interaction
                with the volatility-regime features above would reveal
                -- naming convention matches ML1's own already-used
                "trend_5d" feature exactly (RESEARCH_RULES.md 0.11 reuse), a
                different underlying instrument/era's data, not a
                re-test of ML1 itself.

Target: the SAME triple-barrier labeling convention ML1 already used
(2.0-sigma symmetric barriers on a causal 20-day volatility estimate,
10-day max holding) -- reused verbatim rather than invented fresh, per
RESEARCH_RULES.md 0.11, since this is a genuinely different feature set on a
genuinely different (much shorter) sample window (GEX/VXN data do not
extend back before 2020), not a re-specification of ML1's own already-
closed result.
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

from engine.features.purged_cv import apply_purge_and_embargo, generate_annual_expanding_folds
from engine.features.triple_barrier import triple_barrier_labels
from scripts.inside_day_breakout_direction_evidence_gathering import build_daily_ohlc
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

GEX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "squeezemetrics_dix_gex.csv"
VXN_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "vxn_daily_full_history.csv"

PT_MULT = SL_MULT = 2.0
MAX_HOLDING_BARS = 10
VOL_WINDOW = 20
PURGE_DAYS = 14
EMBARGO_DAYS = 17
MATERIALITY_POINTS = 2.0
GRID = [(200, 3, "sqrt"), (200, 5, "sqrt"), (500, 3, "log2")]  # a small, disclosed 3-config grid,
# NOT ML1's own full 8-config grid -- a smaller feature set (4 vs 10) and a smaller sample (GEX/VXN
# both start in 2020) warrant a correspondingly smaller hyperparameter search, avoiding an
# unnecessarily large multiple-testing footprint for a free Discovery-phase screen.


def load_gex() -> pd.Series:
    gex = pd.read_csv(GEX_PATH)
    gex["date"] = pd.to_datetime(gex["date"])
    gex = gex.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return gex.set_index("date")["gex"]


def load_vxn() -> pd.Series:
    vxn = pd.read_csv(VXN_PATH)
    vxn["date"] = pd.to_datetime(vxn["date"])
    vxn = vxn.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return vxn.set_index("date")["close"]


def prior_value(lookup: pd.Series, dates: pd.DatetimeIndex) -> pd.Series:
    """For each date, the most recent lookup value STRICTLY BEFORE it -- never same-day or later."""
    lookup_dates = lookup.index.sort_values()
    out = {}
    for t in dates:
        before = lookup_dates[lookup_dates < t]
        out[t] = lookup.loc[before[-1]] if len(before) > 0 else np.nan
    return pd.Series(out).reindex(dates)


def build_features(daily: pd.DataFrame, gex: pd.Series, vxn: pd.Series) -> pd.DataFrame:
    close, high, low = daily["close"], daily["high"], daily["low"]
    rth_range = high - low
    feat = pd.DataFrame(index=daily.index)
    feat["gex"] = prior_value(gex, daily.index)
    feat["vxn"] = prior_value(vxn, daily.index)
    feat["own_range_5d"] = rth_range.rolling(5).mean().shift(1)  # trailing 5d avg range, strictly before today
    feat["trend_5d"] = np.log(close / close.shift(5))
    assert len(feat.columns) == 4, f"expected 4 features, got {len(feat.columns)}"
    return feat


def per_period_psr(sr_hat, t, skew, kurt, sr_star=0.0):
    denom = np.sqrt(max(1 - skew * sr_hat + ((kurt - 1) / 4) * sr_hat**2, 1e-12))
    return float(stats.norm.cdf((sr_hat - sr_star) * np.sqrt(t - 1) / denom))


def main():
    print("Loading MNQ RTH bars, dev block 2020-2023, aggregating to daily...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    daily = build_daily_ohlc(rth)
    daily = daily.set_index("trading_date")
    daily.index = pd.to_datetime(daily.index)
    print(f"  {len(daily)} daily bars")

    print("Loading GEX and VXN...")
    gex, vxn = load_gex(), load_vxn()

    features = build_features(daily, gex, vxn)
    print(f"  {features.shape[1]} features built: {list(features.columns)}")

    log_ret = np.log(daily["close"]).diff()
    barrier_vol = log_ret.rolling(VOL_WINDOW).std().shift(1)

    print("Building triple-barrier labels...")
    event_index = daily.index[max(VOL_WINDOW, 5) + 5:]
    labels = triple_barrier_labels(daily["high"], daily["low"], daily["close"], event_index, barrier_vol,
                                    PT_MULT, SL_MULT, MAX_HOLDING_BARS)
    lab_df = pd.DataFrame([{"ts": l.event_ts, "label": l.label, "ret": l.realized_log_return}
                            for l in labels]).set_index("ts")

    valid = lab_df["label"].notna() & features.reindex(lab_df.index).notna().all(axis=1)
    X = features.reindex(lab_df.index)[valid]
    y = lab_df["label"][valid].astype(int)
    ret = lab_df["ret"][valid]
    entry_price = daily["close"].reindex(lab_df.index)[valid]
    n_censored = (~lab_df["label"].notna()).sum()
    print(f"  {len(X)} valid labeled events ({n_censored} right-censored/dropped); "
          f"label distribution: {y.value_counts().to_dict()}")

    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023])
    all_dates = [d.date() for d in X.index]

    results = []
    for cfg_id, (n_est, max_depth, max_feat) in enumerate(GRID, start=1):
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

            clf = RandomForestClassifier(n_estimators=n_est, max_depth=max_depth, max_features=max_feat,
                                          max_samples=1.0, random_state=0, n_jobs=-1)
            clf.fit(X[train_sel], y[train_sel])
            pred = clf.predict(X[test_sel])
            oof_pred.extend(pred.tolist())
            oof_ret.extend(ret[test_sel].tolist())
            oof_entry_price.extend(entry_price[test_sel].tolist())

        oof_pred = np.array(oof_pred)
        oof_ret = np.array(oof_ret)
        oof_entry_price = np.array(oof_entry_price)
        bet_mask = oof_pred != 0
        n_bets = int(bet_mask.sum())
        if n_bets < 10:
            print(f"  config {cfg_id} (n_est={n_est},depth={max_depth},feat={max_feat}): "
                  f"only {n_bets} bets, skipping")
            continue
        bet_returns_points = oof_entry_price[bet_mask] * (
            np.exp(oof_pred[bet_mask] * oof_ret[bet_mask]) - 1
        )
        sr_hat = bet_returns_points.mean() / bet_returns_points.std(ddof=1)
        bets_per_year = n_bets / 4.0
        sr_ann = sr_hat * np.sqrt(bets_per_year)
        skew, kurt = float(stats.skew(bet_returns_points)), float(stats.kurtosis(bet_returns_points, fisher=False))
        psr = per_period_psr(sr_hat, n_bets, skew, kurt)
        t_stat, t_p = stats.ttest_1samp(bet_returns_points, 0)
        results.append(dict(cfg_id=cfg_id, n_est=n_est, max_depth=max_depth, max_feat=max_feat,
                             n_bets=n_bets, mean_pts=bet_returns_points.mean(), sr_hat=sr_hat,
                             sr_ann=sr_ann, psr=psr, t_p=t_p))
        print(f"  config {cfg_id} (n_est={n_est},depth={max_depth},feat={max_feat}): n_bets={n_bets} "
              f"mean={bet_returns_points.mean():+.3f}pts SR_ann={sr_ann:.3f} PSR={psr:.4f} t_p={t_p:.4f}")

    print(f"\n{len(results)} of {len(GRID)} configurations produced enough bets to evaluate.")
    if results:
        best = max(results, key=lambda r: r["sr_ann"])
        print(f"Best config: {best}")

        # Feature importance from a single fit on the full dev block (descriptive only, per ML1's own
        # already-established convention -- reported for interpretability, not as a separate test).
        clf_full = RandomForestClassifier(n_estimators=best["n_est"], max_depth=best["max_depth"],
                                           max_features=best["max_feat"], max_samples=1.0,
                                           random_state=0, n_jobs=-1)
        clf_full.fit(X, y)
        importances = pd.Series(clf_full.feature_importances_, index=X.columns).sort_values(ascending=False)
        print(f"\nFeature importances (full-dev-block fit, descriptive only):\n{importances}")


if __name__ == "__main__":
    main()
