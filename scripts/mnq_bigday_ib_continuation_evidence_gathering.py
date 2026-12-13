"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.234+)
-- Track B, second candidate: "big-day" Initial-Balance continuation --
genuinely distinct from every prior IB construction (v22.52 IB-bias,
NULL, used only which side of the IB midpoint price sat on; v22.201/202
morning-efficiency, MARGINAL/NULL, used trend SMOOTHNESS not magnitude
forecasting) and independent of both frozen candidates' own mechanisms.

The specific new idea: combine an ALREADY-VALIDATED Question-A magnitude
classifier (activity-clustering-ratio, v22.1, PROMISING/EXPLORATORY for
forward realized volatility, 6/6-year replicated) as a "today is likely
to be a big-range day" trigger, with a directional Initial-Balance
continuation bet -- deliberately targeting the FULL SESSION remainder
(not a short 5-30min window) to capture LARGER magnitude specifically on
days already forecast to have outsized moves. This is a genuinely new
combination: no prior screen conditioned an IB-continuation bet on a
magnitude classifier, and none targeted the full session specifically
for this construction.

Mechanism, named loser (Part II Sec II.6), both directions tested with
equal seriousness: TREND-DAY account -- on a day already flagged (via
elevated pre-open activity clustering) as likely to see an outsized
range, the Initial Balance's own net direction reflects genuine,
still-unfolding institutional participation that continues through the
session (the classical Market Profile "trend day" story, now
specifically conditioned on an independent, already-validated forecast
of unusual size). REVERSAL account -- a big-range day is instead driven
by an early overreaction in a thin, high-volatility opening window that
mean-reverts as broader participation arrives.

Construction: RTH-only, OHLC+volume (MNQ; volume use explicitly allowed
for this instrument per Track B's own stated constraint). Clustering
-ratio = causal trailing 30-bar Var(volume)/Mean(volume) (v22.1's own
construction, reused verbatim); a day qualifies as "big-day" if its own
clustering-ratio reading AT THE IB's OWN CLOSE (10:30 ET) is in the top
tercile of a trailing 60-day distribution (causal). IB = first 60 RTH
minutes' own net direction (close vs. open). Forward target = the
REMAINDER of the session (10:30 to 16:00 ET), signed onto the IB's own
direction, on big-days only.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

CR_WINDOW_BARS = 30
BIGDAY_WINDOW_DAYS = 60
IB_END = "10:30"
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    roll_mean = rth["volume"].rolling(CR_WINDOW_BARS, min_periods=15).mean().shift(1)
    roll_var = rth["volume"].rolling(CR_WINDOW_BARS, min_periods=15).var().shift(1)
    rth["clustering_ratio"] = roll_var / roll_mean

    rth["trade_date"] = rth.index.date
    rth["time"] = rth.index.time
    ib_end_t = pd.Timestamp(IB_END).time()

    rows = []
    for d, day_df in rth.groupby("trade_date"):
        day_df = day_df.sort_index()
        ib = day_df[day_df["time"] <= ib_end_t]
        rest = day_df[day_df["time"] > ib_end_t]
        if len(ib) < 30 or rest.empty:
            continue
        ib_open = ib.iloc[0]["open"]
        ib_close = ib.iloc[-1]["close"]
        ib_dir = np.sign(ib_close - ib_open)
        cr_at_ib_close = ib.iloc[-1]["clustering_ratio"]
        rest_close = rest.iloc[-1]["close"]
        remainder_ret = np.log(rest_close / ib_close)
        rows.append({"trade_date": pd.Timestamp(d), "ib_dir": ib_dir, "clustering_ratio": cr_at_ib_close,
                     "remainder_ret": remainder_ret})
    daily = pd.DataFrame(rows).set_index("trade_date").sort_index()
    daily["cr_threshold_hi"] = daily["clustering_ratio"].shift(1).rolling(BIGDAY_WINDOW_DAYS, min_periods=BIGDAY_WINDOW_DAYS).quantile(2 / 3)
    daily["is_bigday"] = daily["clustering_ratio"] >= daily["cr_threshold_hi"]
    return daily.dropna(subset=["ib_dir", "remainder_ret", "cr_threshold_hi"])


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block[block["ib_dir"] != 0]

    bigday = block[block["is_bigday"]]
    normalday = block[~block["is_bigday"]]
    for name, sub in [("BIG-DAY (top clustering-ratio tercile)", bigday), ("normal day", normalday)]:
        print(f"\n  {name}: n={len(sub):,}")
        if len(sub) < 20:
            print("    too few events, skipping")
            continue
        signed = (sub["remainder_ret"] * sub["ib_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "TREND-DAY (IB continuation)" if res.point_estimate > 0 else "REVERSAL"
        print(f"    remainder-of-session return signed onto IB direction: mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")
        abs_ret = sub["remainder_ret"].abs()
        print(f"    mean |remainder return| (magnitude context): {abs_ret.mean():.6f} "
              f"(vs. {block['remainder_ret'].abs().mean():.6f} across all days this block)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building big-day / IB-continuation panel...")
    daily = build_daily_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Magnitude-classifier-conditioned IB continuation, targeting the FULL session remainder --")
    print("genuinely new combination, independent of both frozen candidates.")


if __name__ == "__main__":
    main()
