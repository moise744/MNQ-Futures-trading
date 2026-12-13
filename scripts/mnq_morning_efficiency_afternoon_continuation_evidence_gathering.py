"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.200+)
-- a fresh intraday application of Kaufman's Efficiency Ratio concept
(already used for the overnight session, v22.187/200), now applied
WITHIN the RTH session itself: does the MORNING session's own trend
efficiency (net move / total path length traveled, a measure of how
smooth vs. choppy the trend was, NOT merely which side of a midpoint
price sits on) predict the AFTERNOON's own continuation? Genuinely
distinct from the already-tested Initial Balance screen (v22.52, NULL),
which classified bias purely by which side of the first-60-minute
range's own midpoint price sat on, never examining HOW that morning
move was achieved.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-EFFICIENCY/TREND-DAY account -- a smooth, low-noise
morning trend (high ER) reflects genuine, broadly-shared directional
conviction (the classical Market Profile "trend day" signature),
favoring CONTINUATION into the afternoon, with counter-trend fade
traders the losing side. LOW-EFFICIENCY/CHOPPY-MORNING account (equally
plausible) -- a choppy, low-ER morning suggests indecision that
resolves once real afternoon participation and information arrive,
favoring a fresh, unrelated afternoon direction (no persistence either
way) rather than continuation of a noisy morning move.

Construction: RTH-only, pure OHLC. Morning window = 09:30-10:30 ET (60
minutes, matching the Initial Balance screen's own window for direct
comparability). ER = |close(10:30) - open(09:30)| / sum(|1-min log
return|) over that window (bounded [0,1], Kaufman's own standard
definition). Target = afternoon return (16:00 close vs. 10:30 price),
signed onto the morning's own net direction (not efficiency itself --
efficiency conditions the strength of the signal, direction comes from
the morning's own realized move). Morning-ER terciled within each
block; forward afternoon return tested separately per tercile.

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

MORNING_END = "10:30"
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["time"] = rth.index.time
    morning_end_t = pd.Timestamp(MORNING_END).time()

    rows = []
    for d, day_df in rth.groupby("trade_date"):
        day_df = day_df.sort_index()
        morning = day_df[day_df["time"] <= morning_end_t]
        afternoon = day_df[day_df["time"] > morning_end_t]
        if len(morning) < 30 or afternoon.empty:
            continue
        morning_open = morning.iloc[0]["open"]
        morning_close = morning.iloc[-1]["close"]
        net_move = morning_close - morning_open
        one_min_moves = morning["close"].diff().abs().dropna()
        path_length = one_min_moves.sum()
        if path_length <= 0:
            continue
        er = abs(net_move) / path_length
        afternoon_close = afternoon.iloc[-1]["close"]
        afternoon_ret = np.log(afternoon_close / morning_close)
        rows.append({"trade_date": pd.Timestamp(d), "er": er, "net_move_dir": np.sign(net_move),
                     "afternoon_signed_ret": afternoon_ret * np.sign(net_move)})
    return pd.DataFrame(rows).set_index("trade_date")


def run_group(panel: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(panel):,}")
    if len(panel) < 30:
        print("    too few days, skipping")
        return
    signed = panel["afternoon_signed_ret"].tolist()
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
    run_group(high_er, "HIGH morning efficiency (smooth trend)")
    run_group(low_er, "LOW morning efficiency (choppy)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building morning-efficiency / afternoon-continuation panel...")
    panel = build_daily_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Kaufman's Efficiency Ratio applied to the RTH morning session itself -- genuinely distinct")
    print("from the already-tested Initial Balance screen (v22.52, NULL), which used midpoint side only.")


if __name__ == "__main__":
    main()
