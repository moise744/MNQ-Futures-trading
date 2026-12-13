"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.202+)
-- continuing the fourth-independent-directional-edge search: an
asymmetric volatility-regime x direction interaction. Yesterday's own
REALIZED VOLATILITY (std of 1-min RTH log returns, a different metric
from range) combined with yesterday's own NET DIRECTION -- does a HIGH
-VOLATILITY DOWN day predict continued weakness (a "panic/momentum"
account) more strongly (or differently) than a HIGH-VOLATILITY UP day
predicts continued strength (a "blow-off exhaustion" account)? Distinct
from the already-tested SYMMETRIC leverage effect (v22.39, PROMISING/
EXPLORATORY magnitude-only, which tested |past return| -> forward
volatility, never conditioning direction on volatility THIS way) and
from the already-tested skewness-regime conditioning (v19.23,
contradicted).

Mechanism, named loser (Part II Sec II.6), all four cells tested with
equal seriousness, no asymmetry assumed in advance: HIGH-VOL-DOWN could
predict CONTINUATION (forced deleveraging/margin calls beget further
selling, a "panic doesn't resolve in one day" account) or REVERSAL (a
capitulation low, oversold bounce). HIGH-VOL-UP could predict
CONTINUATION (genuine momentum/FOMO) or REVERSAL (blow-off top,
exhaustion). LOW-VOL days (either direction) serve as a baseline
comparison, not expected to show either effect strongly.

Construction: RTH-only, pure OHLC. Yesterday's own realized volatility
(std of 1-min RTH log returns) causally terciled within each block;
yesterday's own full-session direction (sign of close-to-open return);
four groups: HIGH-VOL-UP, HIGH-VOL-DOWN, LOW-VOL-UP, LOW-VOL-DOWN.
Target = today's own full-session return, signed onto yesterday's own
direction (positive = continuation).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["log_ret_1m"] = np.log(rth["close"]).diff()

    daily = rth.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["full_ret"] = np.log(daily["rth_close"] / daily["rth_open"])
    daily["direction"] = np.sign(daily["full_ret"])

    realized_vol = rth.groupby("trade_date")["log_ret_1m"].std()
    realized_vol.index = pd.to_datetime(realized_vol.index)
    daily["realized_vol"] = realized_vol.sort_index()

    daily["today_ret_signed_onto_yesterday"] = (daily["full_ret"] * daily["direction"].shift(1))
    daily["yesterday_vol"] = daily["realized_vol"].shift(1)
    daily["yesterday_dir"] = daily["direction"].shift(1)
    return daily.dropna(subset=["today_ret_signed_onto_yesterday", "yesterday_vol", "yesterday_dir"])


def run_group(panel: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(panel):,}")
    if len(panel) < 30:
        print("    too few days, skipping")
        return
    signed = panel["today_ret_signed_onto_yesterday"].tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"    mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    threshold_hi = block["yesterday_vol"].quantile(2 / 3)
    threshold_lo = block["yesterday_vol"].quantile(1 / 3)

    high_up = block[(block["yesterday_vol"] >= threshold_hi) & (block["yesterday_dir"] > 0)]
    high_down = block[(block["yesterday_vol"] >= threshold_hi) & (block["yesterday_dir"] < 0)]
    low_up = block[(block["yesterday_vol"] <= threshold_lo) & (block["yesterday_dir"] > 0)]
    low_down = block[(block["yesterday_vol"] <= threshold_lo) & (block["yesterday_dir"] < 0)]

    run_group(high_up, "HIGH-VOL UP day (blow-off vs. momentum)")
    run_group(high_down, "HIGH-VOL DOWN day (panic vs. capitulation-bounce)")
    run_group(low_up, "LOW-VOL UP day (baseline)")
    run_group(low_down, "LOW-VOL DOWN day (baseline)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building yesterday-volatility x yesterday-direction panel...")
    panel = build_daily_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Asymmetric volatility-regime x direction interaction -- all four cells tested with equal")
    print("seriousness, no asymmetry assumed in advance (Part I Sec 71).")


if __name__ == "__main__":
    main()
