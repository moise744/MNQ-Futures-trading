"""Phase 5 -- Hypothesis ML2 test. Implements
`reports/PHASE5_HYPOTHESIS_ML2_PREREGISTRATION.md` EXACTLY as specified --
every definition, threshold, and decision rule was fixed before this script
was written or run. Do not adjust anything here based on the results it
produces; a change after seeing output requires a new, separately logged
trial per the pre-registration's own terms.

Reuses ML1's shared infrastructure (daily bars, barrier vol, grid, PSR/DSR
helpers) directly from scripts/phase5_hypothesis_ml1_test.py -- only the
feature-building function differs (two replaced features), per the
pre-registration's own "everything else held exactly fixed" design.

2020-2023 development block ONLY. 2024/2025 are not touched.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from engine.features.corwin_schultz import corwin_schultz_spread  # noqa: F401 (not used -- kept for
# reference/diffing against ML1's build_features_and_barrier_vol; ML2 does not call it)
from engine.features.purged_cv import apply_purge_and_embargo, generate_annual_expanding_folds
from engine.features.realized_vol import session_realized_volatility
from engine.features.session_vwap import session_id
from engine.features.triple_barrier import triple_barrier_labels
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_ml1_test import (
    EMBARGO_DAYS, FOMC_DATES, GRID, MATERIALITY_POINTS, MAX_HOLDING_BARS, PT_MULT, PURGE_DAYS, SL_MULT,
    VOL_WINDOW, build_daily_bars, expected_max_sharpe, per_period_psr,
)
from engine.corpus import load_continuous_front_month
from datetime import date


def build_features_ml2(daily: pd.DataFrame, minute_close: pd.Series, minute_volume: pd.Series) -> tuple[pd.DataFrame, pd.Series]:
    """Same 8 features as ML1 (trend x3, calendar x3, price_location) plus
    two REPLACED features (realized_vol_20d/60d, liquidity_relative_volume)
    in place of ML1's vol_20d/vol_60d/liquidity_cs_spread. barrier_vol is
    computed identically to ML1 -- unchanged, per the pre-registration's
    explicit isolation design (labels must stay identical between trials)."""
    close, high, low = daily["close"], daily["high"], daily["low"]
    log_ret = np.log(close).diff()
    barrier_vol = log_ret.rolling(VOL_WINDOW).std().shift(1)  # IDENTICAL to ML1 -- labels must not change

    feat = pd.DataFrame(index=daily.index)
    feat["trend_5d"] = np.log(close / close.shift(5))
    feat["trend_10d"] = np.log(close / close.shift(10))
    feat["trend_20d"] = np.log(close / close.shift(20))

    daily_rv = session_realized_volatility(minute_close)
    daily_rv = daily_rv.reindex(daily.index)
    feat["realized_vol_20d"] = daily_rv.rolling(20).mean()
    feat["realized_vol_60d"] = daily_rv.rolling(60).mean()

    sid = session_id(minute_close.index)
    session_volume = minute_volume.groupby(sid).sum()
    session_volume.index = pd.to_datetime(session_volume.index)
    session_volume = session_volume.reindex(daily.index)
    feat["liquidity_relative_volume"] = session_volume / session_volume.rolling(20).mean()

    feat["day_of_week"] = daily.index.dayofweek.astype(float)
    feat["day_of_month"] = daily.index.day.astype(float)
    roll_low, roll_high = low.rolling(20).min(), high.rolling(20).max()
    feat["price_location"] = (close - roll_low) / (roll_high - roll_low)

    fomc_ts = pd.DatetimeIndex(FOMC_DATES)
    pos_of = {ts: i for i, ts in enumerate(daily.index)}
    fomc_positions = sorted(pos_of[ts] for ts in fomc_ts if ts in pos_of)
    is_near_fomc = np.zeros(len(daily), dtype=float)
    for p in fomc_positions:
        lo, hi = max(0, p - 2), min(len(daily) - 1, p + 2)
        is_near_fomc[lo:hi + 1] = 1.0
    feat["near_fomc"] = is_near_fomc

    assert len(feat.columns) == 10, f"expected 10 features, got {len(feat.columns)}"
    return feat, barrier_vol


def main():
    print("Building session-aware daily bars, 2020-2023...")
    daily = build_daily_bars()
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    print(f"  {len(daily)} daily bars")

    features, barrier_vol = build_features_ml2(daily, minute["close"], minute["volume"])
    print(f"  {features.shape[1]} features built: {list(features.columns)}")

    print("Building triple-barrier labels (identical formula/inputs to ML1)...")
    event_index = daily.index[VOL_WINDOW + 60:]
    labels = triple_barrier_labels(daily["high"], daily["low"], daily["close"], event_index, barrier_vol,
                                    PT_MULT, SL_MULT, MAX_HOLDING_BARS)
    lab_df = pd.DataFrame([{"ts": l.event_ts, "label": l.label, "ret": l.realized_log_return,
                             "horizon": l.horizon_bars} for l in labels]).set_index("ts")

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
            train_dates = set(apply_purge_and_embargo(
                [d for d in all_dates if fold.train_start <= d < fold.train_end],
                fold.test_start, fold.test_end, PURGE_DAYS, EMBARGO_DAYS,
            ))
            train_sel = np.array([d in train_dates for d in all_dates])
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

        oof_pred, oof_ret, oof_entry_price = np.array(oof_pred), np.array(oof_ret), np.array(oof_entry_price)
        bet_mask = oof_pred != 0
        n_bets = int(bet_mask.sum())
        if n_bets < 10:
            print(f"  config {cfg_id} (n_est={n_est},depth={max_depth},feat={max_feat}): "
                  f"only {n_bets} bets, skipping")
            continue
        bet_returns_points = oof_entry_price[bet_mask] * (np.exp(oof_pred[bet_mask] * oof_ret[bet_mask]) - 1)
        sr_hat = bet_returns_points.mean() / bet_returns_points.std(ddof=1)
        bets_per_year = n_bets / 4.0
        sr_ann = sr_hat * np.sqrt(bets_per_year)
        from scipy import stats
        skew, kurt = float(stats.skew(bet_returns_points)), float(stats.kurtosis(bet_returns_points, fisher=False))
        results.append(dict(cfg_id=cfg_id, n_est=n_est, max_depth=max_depth, max_feat=max_feat,
                             n_bets=n_bets, mean_pts=bet_returns_points.mean(), sr_hat=sr_hat,
                             sr_ann=sr_ann, skew=skew, kurt=kurt, bets_per_year=bets_per_year,
                             returns=bet_returns_points.tolist()))
        print(f"  config {cfg_id} (n_est={n_est},depth={max_depth},feat={max_feat}): n_bets={n_bets} "
              f"mean={bet_returns_points.mean():+.3f}pts SR_ann={sr_ann:.3f}")

    print(f"\n{len(results)} of {len(GRID)} configurations produced enough bets to evaluate.")
    for r in results:
        log_trial(
            hypothesis_id="H_ML2_measurement_quality_check",
            description=f"Phase 5 Hypothesis ML2 config {r['cfg_id']}: RF n_estimators={r['n_est']} "
                        f"max_depth={r['max_depth']} max_features={r['max_feat']} "
                        f"(realized-vol + relative-volume features, replacing ML1's close-to-close vol "
                        f"+ Corwin-Schultz)",
            parameters={"n_estimators": r["n_est"], "max_depth": r["max_depth"], "max_features": r["max_feat"],
                        "pt_mult": PT_MULT, "sl_mult": SL_MULT, "max_holding_bars": MAX_HOLDING_BARS},
            fold_or_split="2020-2023 development block",
            phase="5", n_bets=r["n_bets"], sharpe_ratio=r["sr_ann"], return_series=r["returns"],
            return_series_horizon="triple_barrier_10d_vertical",
        )
    print(f"{len(results)} trials logged to reports/variant_budget_log.jsonl.")

    if not results:
        print("\nNo configuration produced enough bets -- H_ML2 NOT SUPPORTED (insufficient signal to evaluate).")
        return

    sr_ann_values = np.array([r["sr_ann"] for r in results])
    sigma_sr = float(sr_ann_values.std(ddof=1)) if len(results) > 1 else 0.0
    e_max_sr = expected_max_sharpe(sigma_sr, len(GRID))
    best = max(results, key=lambda r: r["sr_ann"])
    sr_star_period = e_max_sr / np.sqrt(best["bets_per_year"])
    dsr = per_period_psr(best["sr_hat"], best["n_bets"], best["skew"], best["kurt"], sr_star=sr_star_period)

    print(f"\nBest config: #{best['cfg_id']} (n_est={best['n_est']}, depth={best['max_depth']}, "
          f"feat={best['max_feat']}), SR_ann={best['sr_ann']:.3f}, mean={best['mean_pts']:+.3f} pts/bet")
    print(f"E[max SR] under {len(GRID)} trials (null): {e_max_sr:.3f}")
    print(f"DSR = {dsr:.4f}")

    supported = dsr > 0.95 and best["mean_pts"] >= MATERIALITY_POINTS
    print(f"\nDecision rule (per PHASE5_HYPOTHESIS_ML2_PREREGISTRATION.md Section 3): "
          f"DSR>0.95={dsr > 0.95}, mean>={MATERIALITY_POINTS}pts={best['mean_pts'] >= MATERIALITY_POINTS} "
          f"-> {'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")

    # Sanity cross-check against ML1: labels must be identical (same event universe/label distribution).
    print(f"\n[Sanity check] {len(X)} valid events, label distribution {y.value_counts().to_dict()} "
          f"-- must match ML1's 1,084 events / {{1: 500, -1: 465, 0: 119}} exactly.")


if __name__ == "__main__":
    main()
