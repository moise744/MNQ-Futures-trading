"""Multi-timeframe research design, third pass: a DIFFERENT higher-timeframe
regime dimension from the already-tested ADX trend/chop filter -- VIX LEVEL
(options-implied forward-looking volatility, not a backward-looking
trend-strength measure) gating the same two already-tested intraday
execution mechanisms (30min ORB; half-hour first/last-N momentum).

Mechanism (0.6): both breakout and momentum strategies need enough
realized intraday movement to overcome transaction costs and noise --
a real, common idea distinct from the trend/chop story already tested
(ADX measures directional persistence; VIX measures expected MAGNITUDE of
movement, a genuinely different regime axis). In low-VIX ("quiet")
regimes, intraday ranges may be too compressed for a breakout or momentum
signal to clear costs; in high-VIX regimes, larger realized ranges could
make the same signal more exploitable. Tested directly, not assumed.
Named loser: participants trading a breakout/momentum signal irrespective
of whether the prevailing volatility regime can actually support it.

VIX level lagged 1 day (yesterday's close, known before today's session
opens -- no lookahead), split at the sample's own median (a neutral,
non-fitted split, not optimized for effect size) into "high-VIX" and
"low-VIX" halves.

Reuses `torb_evidence_gathering.py`'s ORB construction and
`intraday_half_hour_momentum_evidence_gathering.py`'s momentum construction
exactly, for direct methodological consistency (0.11) -- only the gating
signal changes from ADX to VIX level.

Data: MNQ 1-minute OHLCV, 2020-2023 development block + VIX (already
fetched this session, `data/vix/vix_daily_2020_2023.csv`). Not a
pre-registered hypothesis test. Block-bootstrap significance throughout.
No decision rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_difference, block_bootstrap_mean

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
ORB_PROBE_MINUTES = 30
MOMENTUM_MINUTES = 30
VIX_PATH = "data/vix/vix_daily_2020_2023.csv"
N_BOOTSTRAP = 5000


def build_ny_frame(close: pd.Series) -> pd.DataFrame:
    ny_index = close.index.tz_convert("America/New_York")
    return pd.DataFrame(
        {"close": close.to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
        index=close.index,
    )


def compute_orb_trades(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < ORB_PROBE_MINUTES + 5:
            continue
        observed = session.iloc[:ORB_PROBE_MINUTES]
        rest = session.iloc[ORB_PROBE_MINUTES:]
        if len(observed) == 0 or len(rest) == 0:
            continue
        resistance, support = observed["close"].max(), observed["close"].min()
        close_px = session["close"].iloc[-1]
        rest_vals = rest["close"].to_numpy()
        above = np.where(rest_vals > resistance)[0]
        below = np.where(rest_vals < support)[0]
        first_above = above[0] if len(above) > 0 else None
        first_below = below[0] if len(below) > 0 else None
        if first_above is not None and (first_below is None or first_above < first_below):
            rows.append({"date": ny_date, "pnl": close_px - rest_vals[first_above]})
        elif first_below is not None:
            rows.append({"date": ny_date, "pnl": -(close_px - rest_vals[first_below])})
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def compute_momentum_pairs(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    dates = sorted(frame["ny_date"].unique())
    prev_close_px = None
    for ny_date in dates:
        day_df = frame[frame["ny_date"] == ny_date]
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < 2 * MOMENTUM_MINUTES:
            prev_close_px = session["close"].iloc[-1] if len(session) else prev_close_px
            continue
        p_first_end = session["close"].iloc[MOMENTUM_MINUTES - 1]
        p_last_start = session["close"].iloc[-(MOMENTUM_MINUTES + 1)]
        close_px = session["close"].iloc[-1]
        if prev_close_px is not None:
            rows.append({"date": ny_date, "r_first": p_first_end - prev_close_px,
                         "r_last": close_px - p_last_start})
        prev_close_px = close_px
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023, and VIX...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["date"], utc=True).dt.date
    vix["vix_lag1"] = vix["vix_close"].shift(1)
    median_vix = vix["vix_lag1"].median()
    print(f"  Sample median lagged VIX: {median_vix:.2f} (split point, not fitted)")

    frame = build_ny_frame(df["close"])

    print("\n" + "=" * 70)
    print("PART 1: VIX-regime-conditioned 30min ORB")
    print("=" * 70)
    orb = compute_orb_trades(frame)
    orb = orb.merge(vix[["date_only", "vix_lag1"]], left_on="date", right_on="date_only", how="left")
    orb = orb.dropna(subset=["vix_lag1"]).reset_index(drop=True)
    high_vix = orb[orb["vix_lag1"] >= median_vix]
    low_vix = orb[orb["vix_lag1"] < median_vix]

    res_all = block_bootstrap_mean(orb["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"Unconditional (consistency check): n={len(orb)}, mean={res_all.point_estimate:+.2f}pt, "
          f"p={res_all.p_value:.4f}")
    res_hv = block_bootstrap_mean(high_vix["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"High-VIX half: n={len(high_vix)}, mean={res_hv.point_estimate:+.2f}pt, p={res_hv.p_value:.4f}")
    res_lv = block_bootstrap_mean(low_vix["pnl"].tolist(), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"Low-VIX half:  n={len(low_vix)}, mean={res_lv.point_estimate:+.2f}pt, p={res_lv.p_value:.4f}")
    res_diff = block_bootstrap_difference(high_vix["pnl"].tolist(), low_vix["pnl"].tolist(),
                                           block_size_a=1, block_size_b=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"Difference (high minus low): {res_diff.point_estimate:+.2f}pt, "
          f"CI=[{res_diff.ci_low:+.2f},{res_diff.ci_high:+.2f}], p={res_diff.p_value:.4f}")
    hv2 = high_vix.copy()
    hv2["year"] = pd.to_datetime(hv2["date"]).dt.year
    print("High-VIX regime breakdown by year:")
    for yr, sub in hv2.groupby("year"):
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["pnl"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['pnl'].mean():+.2f}, naive p={p:.4f}")

    print("\n" + "=" * 70)
    print("PART 2: VIX-regime-conditioned half-hour momentum")
    print("=" * 70)
    mom = compute_momentum_pairs(frame)
    mom = mom.merge(vix[["date_only", "vix_lag1"]], left_on="date", right_on="date_only", how="left")
    mom = mom.dropna(subset=["vix_lag1", "r_first", "r_last"]).reset_index(drop=True)
    high_vix_m = mom[mom["vix_lag1"] >= median_vix]
    low_vix_m = mom[mom["vix_lag1"] < median_vix]

    res_all_m = block_bootstrap_correlation(mom["r_first"].tolist(), mom["r_last"].tolist(),
                                             block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"Unconditional (consistency check): n={len(mom)}, r={res_all_m.point_estimate:+.4f}, "
          f"p={res_all_m.p_value:.4f}")
    res_hv_m = block_bootstrap_correlation(high_vix_m["r_first"].tolist(), high_vix_m["r_last"].tolist(),
                                            block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"High-VIX half: n={len(high_vix_m)}, r={res_hv_m.point_estimate:+.4f}, p={res_hv_m.p_value:.4f}")
    res_lv_m = block_bootstrap_correlation(low_vix_m["r_first"].tolist(), low_vix_m["r_last"].tolist(),
                                            block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"Low-VIX half:  n={len(low_vix_m)}, r={res_lv_m.point_estimate:+.4f}, p={res_lv_m.p_value:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
