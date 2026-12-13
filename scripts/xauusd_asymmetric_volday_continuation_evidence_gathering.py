"""XAU/USD track (RESEARCH_RULES.md v22.203+) -- cross-instrument test of the
asymmetric volatility-day x direction interaction just tested on MNQ
(v22.203, MARGINAL for the HIGH-VOL-DOWN capitulation-bounce cell).
Built and parameterized independently on XAU/USD's own NY-session data,
no assumption the MNQ result transfers (Part I Sec 2/22).

Mechanism, named loser, identical framing to the MNQ screen, all four
cells tested with equal seriousness: HIGH-VOL-DOWN -> CONTINUATION
(forced deleveraging) vs. REVERSAL (capitulation bounce); HIGH-VOL-UP
-> CONTINUATION (momentum) vs. REVERSAL (blow-off exhaustion).

Construction: NY-session-only, pure OHLC. Yesterday's own realized
volatility (std of 1-min NY-session log returns) causally terciled;
yesterday's own full-NY-session direction; four groups; target = today's
own full NY-session return, signed onto yesterday's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    ny["log_ret_1m"] = np.log(ny["close"]).diff()

    daily = ny.groupby("trade_date").agg(ny_open=("open", "first"), ny_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["full_ret"] = np.log(daily["ny_close"] / daily["ny_open"])
    daily["direction"] = np.sign(daily["full_ret"])

    realized_vol = ny.groupby("trade_date")["log_ret_1m"].std()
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

    run_group(high_up, "HIGH-VOL UP day")
    run_group(high_down, "HIGH-VOL DOWN day (capitulation-bounce?)")
    run_group(low_up, "LOW-VOL UP day (baseline)")
    run_group(low_down, "LOW-VOL DOWN day (baseline)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Building yesterday-volatility x yesterday-direction panel...")
    panel = build_daily_panel(ny)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Cross-instrument test of MNQ's own v22.203 finding, built fresh, not assumed to transfer.")


if __name__ == "__main__":
    main()
