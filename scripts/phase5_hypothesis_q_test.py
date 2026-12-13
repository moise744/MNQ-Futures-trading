"""Phase 5 — Hypothesis Q test. Implements
`reports/PHASE5_HYPOTHESIS_Q_PREREGISTRATION.md` EXACTLY as specified — every definition,
threshold, and decision rule was fixed before this script was written or run. Do not adjust
anything here based on the results it produces; a change after seeing output requires a new,
separately logged trial per the pre-registration's own terms.

2020-2023 development block ONLY. 2024/2025 are not touched.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from engine.variant_budget import log_trial

BLOCK_SIZE = 10
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000
CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)


def build_ny_frame(close: pd.Series) -> pd.DataFrame:
    ny_index = close.index.tz_convert("America/New_York")
    return pd.DataFrame(
        {"close": close.to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
        index=close.index,
    )


def compute_arms(frame: pd.DataFrame) -> pd.DataFrame:
    """For each trading day, find the cash-open bar (first bar >= 09:30 ET), the cash-close bar
    (last bar <= 16:00 ET), and pair each day's cash-close with the NEXT trading day's cash-open
    to compute the overnight arm. Returns one row per day with both arms' returns (overnight arm
    is NaN for the last day, which has no following session in this corpus)."""
    rows = []
    for ny_date, day_df in frame.groupby("ny_date"):
        open_bars = day_df.index[day_df["ny_time"] >= CASH_OPEN]
        close_bars = day_df.index[day_df["ny_time"] <= CASH_CLOSE]
        if len(open_bars) == 0 or len(close_bars) == 0:
            continue
        open_ts = open_bars.min()
        close_ts = close_bars.max()
        if open_ts > close_ts:
            continue  # degenerate/partial session, skip
        rows.append({
            "date": ny_date,
            "open_ts": open_ts, "open_px": frame.loc[open_ts, "close"],
            "close_ts": close_ts, "close_px": frame.loc[close_ts, "close"],
        })
    days = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    days["intraday_return"] = days["close_px"] - days["open_px"]
    days["next_open_ts"] = days["open_ts"].shift(-1)
    days["next_open_px"] = days["open_px"].shift(-1)
    days["overnight_return"] = days["next_open_px"] - days["close_px"]
    return days


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    print(f"  {len(close):,} bars")

    frame = build_ny_frame(close)
    days = compute_arms(frame)
    paired = days.dropna(subset=["overnight_return"]).copy()
    print(f"  {len(days)} trading days identified, {len(paired)} with a following session "
          f"(paired overnight+intraday sample)")

    overnight_vals = paired["overnight_return"].tolist()
    intraday_vals = paired["intraday_return"].tolist()

    print("\n=== Full sample (2020-2023) ===")
    on_res = block_bootstrap_mean(overnight_vals, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
    id_res = block_bootstrap_mean(intraday_vals, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
    diff_res = block_bootstrap_difference(overnight_vals, intraday_vals, block_size_a=BLOCK_SIZE,
                                           block_size_b=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Overnight: n={on_res.n_observations} mean={on_res.point_estimate:+.4f} "
          f"CI=[{on_res.ci_low:+.4f},{on_res.ci_high:+.4f}] p={on_res.p_value:.4f}")
    print(f"  Intraday:  n={id_res.n_observations} mean={id_res.point_estimate:+.4f} "
          f"CI=[{id_res.ci_low:+.4f},{id_res.ci_high:+.4f}] p={id_res.p_value:.4f}")
    print(f"  Difference (overnight - intraday): mean={diff_res.point_estimate:+.4f} "
          f"CI=[{diff_res.ci_low:+.4f},{diff_res.ci_high:+.4f}] p={diff_res.p_value:.4f}")

    print("\n=== Regime breakdown (2020 COVID year vs. 2021-2023) -- descriptive, per pre-registration Section 6 ===")
    paired["year"] = pd.to_datetime(paired["date"]).dt.year
    for label, sub in [("2020", paired[paired["year"] == 2020]),
                        ("2021-2023", paired[paired["year"] >= 2021])]:
        if len(sub) < 10:
            print(f"  {label}: insufficient observations ({len(sub)})")
            continue
        on_sub = block_bootstrap_mean(sub["overnight_return"].tolist(), block_size=BLOCK_SIZE,
                                       n_bootstrap=N_BOOTSTRAP, seed=0)
        id_sub = block_bootstrap_mean(sub["intraday_return"].tolist(), block_size=BLOCK_SIZE,
                                       n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: n={len(sub)}  overnight mean={on_sub.point_estimate:+.4f} p={on_sub.p_value:.4f}  "
              f"intraday mean={id_sub.point_estimate:+.4f} p={id_sub.p_value:.4f}")

    log_trial(
        hypothesis_id="H_Q_overnight_intraday_decomposition",
        description="Phase 5 Hypothesis Q: overnight-vs-intraday cash-session return decomposition on MNQ "
                     "(elevates ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md Section 4.1 to a formal trial)",
        parameters={"block_size": BLOCK_SIZE, "cash_open": "09:30 ET", "cash_close": "16:00 ET"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(paired),
        sharpe_ratio=None,
        return_series=overnight_vals,
        return_series_horizon="overnight",
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_Q_PREREGISTRATION.md Section 5) ===")
    cond1 = on_res.significant_at_05 and on_res.point_estimate > 0 and on_res.point_estimate >= MATERIALITY_POINTS
    cond2 = diff_res.significant_at_05 and diff_res.point_estimate > 0
    print(f"  Condition 1 (overnight significant, positive, >= {MATERIALITY_POINTS}pts): {cond1} "
          f"(mean={on_res.point_estimate:+.4f}, p={on_res.p_value:.4f})")
    print(f"  Condition 2 (overnight significantly > intraday): {cond2} "
          f"(diff={diff_res.point_estimate:+.4f}, p={diff_res.p_value:.4f})")
    supported = cond1 and cond2
    print(f"  H_Q: {'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
