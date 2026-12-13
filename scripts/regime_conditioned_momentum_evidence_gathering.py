"""Multi-timeframe research design, second pass: same higher-timeframe
regime signal as `regime_conditioned_orb_evidence_gathering.py` (daily
Wilder's ADX, lagged 1 day, standard textbook thresholds), applied to a
DIFFERENT lower-timeframe execution mechanism -- first-30-minutes-predicts-
last-30-minutes momentum (the Gao/Han/Li/Zhou-style construction tested
unconditionally and found null in `intraday_half_hour_momentum_evidence_
gathering.py`). Regime conditioning didn't rescue the ORB breakout
mechanism (clean, wrong-signed null); this asks the same, genuinely
distinct question of a structurally different mechanism, per RESEARCH_RULES.md
0.19 (a different execution mechanism under the same regime filter is a
materially different variant, not a re-run).

Mechanism (0.6): intraday momentum (early-session information persisting
into the close) is plausibly a trending-regime phenomenon -- in a
choppy/range-bound higher-timeframe regime, the day's own price action is
more likely to mean-revert intraday, working against a momentum
continuation story; in a trending regime, directional persistence is more
plausible. Tested directly. Named loser: momentum traders who don't check
whether the higher-timeframe context actually favors continuation.

Reuses `engine/features/adx.py` (not rebuilt) and the exact regime
thresholds/lag convention from the ORB regime test for direct
methodological consistency (0.11).

Data: MNQ 1-minute OHLCV, 2020-2023 development block, cash session
(09:30-16:00 ET). Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the variant
budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.adx import adx
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_difference

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
FIRST_LAST_MINUTES = 30  # matches the already-tested GHLZ-style half-hour construction
ADX_PERIOD = 14
TRENDING_THRESHOLD = 25.0
CHOPPY_THRESHOLD = 20.0
N_BOOTSTRAP = 5000


def build_ny_frame(close: pd.Series) -> pd.DataFrame:
    ny_index = close.index.tz_convert("America/New_York")
    return pd.DataFrame(
        {"close": close.to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
        index=close.index,
    )


def compute_momentum_pairs(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    dates = sorted(frame["ny_date"].unique())
    prev_close_px = None
    for ny_date in dates:
        day_df = frame[frame["ny_date"] == ny_date]
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < 2 * FIRST_LAST_MINUTES:
            prev_close_px = session["close"].iloc[-1] if len(session) else prev_close_px
            continue
        p_first_end = session["close"].iloc[FIRST_LAST_MINUTES - 1]
        p_last_start = session["close"].iloc[-(FIRST_LAST_MINUTES + 1)]
        close_px = session["close"].iloc[-1]
        if prev_close_px is not None:
            rows.append({"date": ny_date, "r_first": p_first_end - prev_close_px,
                         "r_last": close_px - p_last_start})
        prev_close_px = close_px
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def main():
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    print("Computing daily OHLC bars and Wilder's ADX(14) for the higher-timeframe regime signal...")
    daily = df.resample("1D").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    daily["adx"] = adx(daily["high"], daily["low"], daily["close"], period=ADX_PERIOD)
    daily["adx_lag1"] = daily["adx"].shift(1)
    daily["date_only"] = daily.index.date

    frame = build_ny_frame(df["close"])
    pairs = compute_momentum_pairs(frame)
    pairs = pairs.merge(daily[["date_only", "adx_lag1"]], left_on="date", right_on="date_only", how="left")
    pairs = pairs.dropna(subset=["adx_lag1", "r_first", "r_last"]).reset_index(drop=True)
    print(f"  {len(pairs)} days with valid r_first/r_last and lagged ADX")

    print(f"\n=== Unconditional baseline (consistency check vs. already-known-null half-hour momentum result) ===")
    res_all = block_bootstrap_correlation(pairs["r_first"].tolist(), pairs["r_last"].tolist(),
                                           block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(pairs)}, r={res_all.point_estimate:+.4f}, p={res_all.p_value:.4f}")

    trending = pairs[pairs["adx_lag1"] > TRENDING_THRESHOLD]
    choppy = pairs[pairs["adx_lag1"] < CHOPPY_THRESHOLD]
    print(f"\n=== Check 1: momentum conditional on TRENDING regime (lagged ADX > {TRENDING_THRESHOLD}) ===")
    res_t = block_bootstrap_correlation(trending["r_first"].tolist(), trending["r_last"].tolist(),
                                         block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(trending)}, r={res_t.point_estimate:+.4f}, p={res_t.p_value:.4f}")

    print(f"\n=== Check 2: momentum conditional on CHOPPY regime (lagged ADX < {CHOPPY_THRESHOLD}) ===")
    res_c = block_bootstrap_correlation(choppy["r_first"].tolist(), choppy["r_last"].tolist(),
                                         block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(choppy)}, r={res_c.point_estimate:+.4f}, p={res_c.p_value:.4f}")

    print(f"\n=== Check 3: economic significance in the trending subset (sign(r_first) trades r_last) ===")
    from engine.features.significance import block_bootstrap_mean
    side = np.sign(trending["r_first"])
    pnl = (side * trending["r_last"]).to_numpy()
    pnl_valid = pnl[side != 0]
    res_pnl = block_bootstrap_mean(list(pnl_valid), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={res_pnl.n_observations}, mean P&L={res_pnl.point_estimate:+.3f}pt, p={res_pnl.p_value:.4f}")

    print(f"\n=== Check 4: regime breakdown by year (trending subset) ===")
    trending2 = trending.copy()
    trending2["year"] = pd.to_datetime(trending2["date"]).dt.year
    for yr, sub in trending2.groupby("year"):
        if len(sub) < 15:
            continue
        r, p = stats.pearsonr(sub["r_first"], sub["r_last"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
