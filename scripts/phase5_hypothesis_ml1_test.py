"""Phase 5 -- Hypothesis ML1 test. Implements
`reports/PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md` EXACTLY as specified --
every definition, threshold, and decision rule was fixed before this script
was written or run. Do not adjust anything here based on the results it
produces; a change after seeing output requires a new, separately logged
trial per the pre-registration's own terms.

2020-2023 development block ONLY. 2024/2025 are not touched.
"""
from __future__ import annotations

from datetime import date
from itertools import product

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestClassifier

from engine.corpus import load_continuous_front_month
from engine.features.corwin_schultz import corwin_schultz_spread
from engine.features.purged_cv import apply_purge_and_embargo, generate_annual_expanding_folds
from engine.features.session_vwap import session_id
from engine.features.triple_barrier import triple_barrier_labels
from engine.variant_budget import log_trial

# ---- Frozen parameters, per the pre-registration -----------------------------------------------
PT_MULT = SL_MULT = 2.0
MAX_HOLDING_BARS = 10
VOL_WINDOW = 20
FOMC_DATES = [
    "2020-01-29", "2020-04-29", "2020-06-10", "2020-07-29", "2020-09-16", "2020-11-05", "2020-12-16",
    "2021-01-27", "2021-03-17", "2021-04-28", "2021-06-16", "2021-07-28", "2021-09-22", "2021-11-03", "2021-12-15",
    "2022-01-26", "2022-03-16", "2022-05-04", "2022-06-15", "2022-07-27", "2022-09-21", "2022-11-02", "2022-12-14",
    "2023-02-01", "2023-03-22", "2023-05-03", "2023-06-14", "2023-07-26", "2023-09-20", "2023-11-01", "2023-12-13",
]  # reused verbatim from scripts/phase5_hypothesis_f_test.py, WebSearch-verified, not re-derived
PURGE_DAYS = 14   # ~10 trading days, calendar-day conversion consistent with prior Phase 2 usage
EMBARGO_DAYS = 17  # ~12 trading days, reusing the Phase 2 heuristic
MATERIALITY_POINTS = 2.0
GRID = list(product([200, 500], [3, 5], ["sqrt", "log2"]))  # n_estimators, max_depth, max_features
EULER_MASCHERONI = 0.5772156649


def build_daily_bars() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    sid = session_id(minute.index)
    g = minute.groupby(sid)
    daily = pd.DataFrame({
        "open": g["open"].first(), "high": g["high"].max(),
        "low": g["low"].min(), "close": g["close"].last(),
    })
    daily.index = pd.to_datetime(daily.index)
    return daily


def build_features_and_barrier_vol(daily: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    close, high, low = daily["close"], daily["high"], daily["low"]
    log_ret = np.log(close).diff()

    barrier_vol = log_ret.rolling(VOL_WINDOW).std().shift(1)  # strictly BEFORE the event day, per pre-reg

    feat = pd.DataFrame(index=daily.index)
    feat["trend_5d"] = np.log(close / close.shift(5))
    feat["trend_10d"] = np.log(close / close.shift(10))
    feat["trend_20d"] = np.log(close / close.shift(20))
    feat["vol_20d"] = log_ret.rolling(20).std()          # through event day inclusive (a feature, not the
    feat["vol_60d"] = log_ret.rolling(60).std()           # barrier -- pre-reg allows "at or before close")
    # Corwin-Schultz is indexed at t using (t, t+1)'s own high/low -- shift(1) so the value used for day i's
    # decision is the pair ending AT day i (days i-1,i), never touching day i+1. Caught before running, not
    # after: using the raw indexed series directly here would have been a genuine lookahead leak.
    feat["liquidity_cs_spread"] = corwin_schultz_spread(high, low).shift(1)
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


def per_period_psr(sr_hat, t, skew, kurt, sr_star=0.0):
    denom = np.sqrt(max(1 - skew * sr_hat + ((kurt - 1) / 4) * sr_hat**2, 1e-12))
    return float(stats.norm.cdf((sr_hat - sr_star) * np.sqrt(t - 1) / denom))


def expected_max_sharpe(sigma_sr, n_trials):
    n_trials = max(n_trials, 2)
    term1 = (1 - EULER_MASCHERONI) * stats.norm.ppf(1 - 1.0 / n_trials)
    term2 = EULER_MASCHERONI * stats.norm.ppf(1 - 1.0 / (n_trials * np.e))
    return float(sigma_sr * (term1 + term2))


def main():
    print("Building session-aware daily bars, 2020-2023...")
    daily = build_daily_bars()
    print(f"  {len(daily)} daily bars")

    features, barrier_vol = build_features_and_barrier_vol(daily)
    print(f"  {features.shape[1]} features built: {list(features.columns)}")

    print("Building triple-barrier labels...")
    event_index = daily.index[VOL_WINDOW + 60:]  # skip warmup for the longest (60d) rolling feature
    labels = triple_barrier_labels(daily["high"], daily["low"], daily["close"], event_index, barrier_vol,
                                    PT_MULT, SL_MULT, MAX_HOLDING_BARS)
    lab_df = pd.DataFrame([{"ts": l.event_ts, "label": l.label, "ret": l.realized_log_return,
                             "horizon": l.horizon_bars} for l in labels]).set_index("ts")

    valid = lab_df["label"].notna() & features.reindex(lab_df.index).notna().all(axis=1)
    X = features.reindex(lab_df.index)[valid]
    y = lab_df["label"][valid].astype(int)
    ret = lab_df["ret"][valid]
    entry_price = daily["close"].reindex(lab_df.index)[valid]  # each event's OWN price level, for a
    # correct log-return -> points conversion below (MNQ moved from ~8,000 to ~17,000 across 2020-2023;
    # a single fixed conversion constant would misstate points for most events -- caught before running)
    n_censored = (~lab_df["label"].notna()).sum()
    print(f"  {len(X)} valid labeled events ({n_censored} right-censored/dropped); "
          f"label distribution: {y.value_counts().to_dict()}")

    folds = generate_annual_expanding_folds([2020, 2021, 2022, 2023])
    all_dates = [d.date() for d in X.index]

    results = []
    for cfg_id, (n_est, max_depth, max_feat) in enumerate(GRID, start=1):
        oof_pred, oof_ret, oof_entry_price, oof_ts = [], [], [], []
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
            oof_ts.extend(X.index[test_sel].tolist())

        oof_pred = np.array(oof_pred)
        oof_ret = np.array(oof_ret)
        oof_entry_price = np.array(oof_entry_price)
        bet_mask = oof_pred != 0
        n_bets = int(bet_mask.sum())
        if n_bets < 10:
            print(f"  config {cfg_id} (n_est={n_est},depth={max_depth},feat={max_feat}): "
                  f"only {n_bets} bets, skipping")
            continue
        # points = entry_price * (exp(signed_log_return) - 1), using each event's OWN price level --
        # NOT a fixed conversion constant (MNQ's price level moved ~2x across the dev block).
        bet_returns_points = oof_entry_price[bet_mask] * (
            np.exp(oof_pred[bet_mask] * oof_ret[bet_mask]) - 1
        )
        sr_hat = bet_returns_points.mean() / bet_returns_points.std(ddof=1)
        bets_per_year = n_bets / 4.0
        sr_ann = sr_hat * np.sqrt(bets_per_year)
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
            hypothesis_id="H_ML1_multivariate_regime_conditioning",
            description=f"Phase 5 Hypothesis ML1 config {r['cfg_id']}: RF n_estimators={r['n_est']} "
                        f"max_depth={r['max_depth']} max_features={r['max_feat']}",
            parameters={"n_estimators": r["n_est"], "max_depth": r["max_depth"], "max_features": r["max_feat"],
                        "pt_mult": PT_MULT, "sl_mult": SL_MULT, "max_holding_bars": MAX_HOLDING_BARS},
            fold_or_split="2020-2023 development block",
            phase="5", n_bets=r["n_bets"], sharpe_ratio=r["sr_ann"], return_series=r["returns"],
            return_series_horizon="triple_barrier_10d_vertical",
        )
    print(f"{len(results)} trials logged to reports/variant_budget_log.jsonl.")

    if not results:
        print("\nNo configuration produced enough bets -- H_ML1 NOT SUPPORTED (insufficient signal to evaluate).")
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
    print(f"\nDecision rule (per PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md Section 9): "
          f"DSR>0.95={dsr > 0.95}, mean>={MATERIALITY_POINTS}pts={best['mean_pts'] >= MATERIALITY_POINTS} "
          f"-> {'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
