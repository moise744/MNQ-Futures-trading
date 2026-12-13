"""XAU/USD track (RESEARCH_RULES.md v22.201+) -- cross-instrument test of the
morning trend-efficiency continuation idea just tested on MNQ (v22.201,
sign-consistent but NULL). XAU/USD has no single "RTH morning" the way
MNQ does, so the natural analogue is the LONDON session (gold's own
historical primary trading hub, already used as the session-open
reference for `XAUUSD_ARLB1`) as the "trend-forming" window, testing
whether its own efficiency predicts continuation into the NY session
that follows it.

Mechanism, named loser, identical framing to the MNQ screen: HIGH
-EFFICIENCY/TREND-DAY (a smooth London session reflects genuine
conviction, favoring continuation into NY) vs. LOW-EFFICIENCY/CHOPPY
(a choppy London session carries no real directional information).

Construction: NY-session-only target, London-session-only predictor
window (both already-established session labels). ER = |net London
move| / path length (sum of absolute 1-min moves) over the London
session; target = NY-session return (NY close vs. London close),
signed onto the London session's own net direction, terciled by ER.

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
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date

    london = full[full["session"] == "london"].sort_values("timestamp")
    ny = full[full["session"] == "new_york"].sort_values("timestamp")

    rows = []
    for d, day_df in london.groupby("utc_date"):
        if len(day_df) < 30:
            continue
        london_open = day_df.iloc[0]["open"]
        london_close = day_df.iloc[-1]["close"]
        net_move = london_close - london_open
        path_length = day_df["close"].diff().abs().dropna().sum()
        if path_length <= 0:
            continue
        er = abs(net_move) / path_length

        ny_day = ny[ny["utc_date"] == d]
        if ny_day.empty:
            continue
        ny_close = ny_day.iloc[-1]["close"]
        ny_ret = np.log(ny_close / london_close)
        rows.append({"utc_date": pd.Timestamp(d), "er": er, "net_move_dir": np.sign(net_move),
                     "ny_signed_ret": ny_ret * np.sign(net_move)})
    return pd.DataFrame(rows).set_index("utc_date")


def run_group(panel: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(panel):,}")
    if len(panel) < 30:
        print("    too few days, skipping")
        return
    signed = panel["ny_signed_ret"].tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (trend day)" if res.point_estimate > 0 else "REVERSAL"
    print(f"    mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    block = block[block["net_move_dir"] != 0]
    threshold_lo = block["er"].quantile(1 / 3)
    threshold_hi = block["er"].quantile(2 / 3)
    high_er = block[block["er"] >= threshold_hi]
    low_er = block[block["er"] <= threshold_lo]
    run_group(high_er, "HIGH London efficiency (smooth trend)")
    run_group(low_er, "LOW London efficiency (choppy)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")

    print("Building London-efficiency / NY-continuation panel...")
    panel = build_daily_panel(full)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Cross-instrument test of MNQ's own v22.201 finding (sign-consistent but NULL), built fresh.")


if __name__ == "__main__":
    main()
