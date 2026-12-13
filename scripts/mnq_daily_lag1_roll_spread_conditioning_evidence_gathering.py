"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.365+)
-- Track B, a fresh conditioning of the daily lag-1 return autocorrelation
candidate (v22.364, MARGINAL for REVERSAL) using yesterday's own DAILY-
AGGREGATE Roll-implied illiquidity (the same intraday estimator already
validated as a magnitude classifier, v22.290-291, here averaged across
an entire trading day for the first time) -- a genuinely new combination,
not a rescue of v22.364's own already-classified result (Part I Sec 12).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-illiquidity account -- a day's own move that occurred
under thin, illiquid conditions is more likely to have been a mechanical
dislocation (wide effective spreads, thin resting liquidity), more
likely to mean-revert once genuine two-sided liquidity reasserts the
next day. LOW-illiquidity account -- a day's own move under genuinely
liquid, well-supported conditions reflects real, still-unfolding
information, more likely to continue.

Construction: RTH-only, pure OHLC. Reuses the identical intraday Roll-
spread estimator already validated (v22.290) verbatim (trailing 20-bar
rolling covariance of consecutive close-to-close price changes);
day_roll_illiquidity = the average intraday Roll-spread reading across
all RTH bars in a given day; prior_day_illiquidity terciled within each
block. Reuses the daily lag-1 direction/session-return construction
from v22.364 verbatim.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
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

ROLL_WINDOW = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_roll_spread(rth: pd.DataFrame) -> pd.Series:
    """Reuses the identical per-day rolling-covariance construction already
    validated as a magnitude classifier (v22.290) -- no cross-day contamination,
    shifted by one bar so the current bar's own change never leaks into its own
    reference window."""
    dP = rth["close"].diff()
    dP_prior = dP.shift(1)

    def roll_cov(g: pd.DataFrame) -> pd.Series:
        cov = g["dP"].rolling(ROLL_WINDOW, min_periods=ROLL_WINDOW).cov(g["dP_prior"])
        return cov.shift(1)

    tmp = pd.DataFrame({"dP": dP, "dP_prior": dP_prior, "trade_date": rth["trade_date"]})
    cov_by_day = tmp.groupby("trade_date", group_keys=False).apply(roll_cov)
    return 2 * np.sqrt(np.clip(-cov_by_day, 0, None))


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["roll_spread"] = compute_roll_spread(rth)

    daily = rth.groupby("trade_date").agg(
        open=("open", "first"), close=("close", "last"), day_illiq=("roll_spread", "mean")
    )
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["session_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    daily["prior_dir"] = np.sign(daily["session_ret"].shift(1))
    daily["prior_day_illiq"] = daily["day_illiq"].shift(1)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block.dropna(subset=["prior_dir", "session_ret", "prior_day_illiq"])
    block = block[block["prior_dir"] != 0]
    if len(block) < 30:
        print("  too few obs, skipping")
        return
    terciles = pd.qcut(block["prior_day_illiq"], 3, labels=["LOW_illiquidity", "MID", "HIGH_illiquidity"])
    block = block.assign(tercile=terciles)
    for tname in ["LOW_illiquidity", "MID", "HIGH_illiquidity"]:
        sub = block[block["tercile"] == tname]
        print(f"  -- {tname} (n={len(sub):,}) --")
        for name, sign in [("CONTINUATION", 1), ("REVERSAL", -1)]:
            signed = (sub["session_ret"] * sub["prior_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    {name}: mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sigflag}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily lag-1 return + Roll-spread illiquidity conditioning signal...")
    daily = build_daily(rth)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily lag-1 return reversal (v22.364, MARGINAL), conditioned on yesterday's own")
    print("DAILY-AGGREGATE Roll-implied illiquidity -- a genuinely new combination.")


if __name__ == "__main__":
    main()
