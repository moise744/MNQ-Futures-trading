"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.359+)
-- Track B, an eighteenth fresh BASE mechanism this segment: Wyckoff's
own "Effort vs. Result" concept -- does the morning's own net price move
(the "result") relative to the volume behind it (the "effort") predict
whether the rest of the session continues that move? Genuinely distinct
from Kaufman's own morning Efficiency Ratio (v22.201, NULL, a PATH-
LENGTH-normalized measure of price smoothness, no volume involved) and
from the Initial-Balance-bias screen (v22.52, NULL, which uses which
side of the IB midpoint price sits on, not the morning's own net move
normalized by volume).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness, for EACH volume-efficiency regime separately (no
asymmetry assumed in advance): "LOW EFFORT, HIGH RESULT" (a large net
move on comparatively LOW volume) account -- CONTINUATION (a genuinely
efficient, low-resistance move reflects a real imbalance that continues
easily); "HIGH EFFORT, LOW RESULT" (heavy volume producing comparatively
little net movement) account -- REVERSAL/EXHAUSTION (churning volume
that fails to move price is a classic absorption signature, the
initial direction's own conviction spent).

Construction: RTH-only, OHLC+volume. Morning window = RTH open through
10:30 ET (first 60 minutes, matching the Initial-Balance convention).
effort_result_ratio = |morning net price move| / (morning total volume,
causally normalized by a trailing 20-day average of the SAME 60-minute
morning-window volume, shifted one day, no lookahead) -- HIGH ratio =
low-effort/high-result, LOW ratio = high-effort/low-result, terciled
within each block. Direction = sign(morning net move). Forward return
= remainder-of-session (10:30-16:00 ET), signed onto direction.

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

MORNING_END_HHMM = (10, 30)
AVG_WINDOW_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    morning_mask = (rth.index.hour < MORNING_END_HHMM[0]) | (
        (rth.index.hour == MORNING_END_HHMM[0]) & (rth.index.minute < MORNING_END_HHMM[1])
    )
    morning = rth[morning_mask]
    afternoon = rth[~morning_mask]

    m_open = morning.groupby("trade_date")["open"].first()
    m_close = morning.groupby("trade_date")["close"].last()
    m_vol = morning.groupby("trade_date")["volume"].sum()
    a_open = afternoon.groupby("trade_date")["open"].first()
    a_close = afternoon.groupby("trade_date")["close"].last()

    daily = pd.DataFrame({"m_open": m_open, "m_close": m_close, "m_vol": m_vol}).join(
        pd.DataFrame({"a_open": a_open, "a_close": a_close}), how="inner"
    )
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()

    daily["net_move"] = daily["m_close"] - daily["m_open"]
    daily["trailing_avg_vol"] = daily["m_vol"].rolling(AVG_WINDOW_DAYS, min_periods=AVG_WINDOW_DAYS).mean().shift(1)
    # causal volume ratio (today's own morning volume vs. its own trailing average) -- the
    # "effort" denominator; a HIGH effort_result_ratio = large net move per unit of (normalized)
    # volume = low-effort/high-result, a LOW ratio = high-effort/low-result (churn/absorption)
    daily["vol_ratio"] = daily["m_vol"] / daily["trailing_avg_vol"].replace(0, np.nan)
    daily["effort_result_ratio"] = daily["net_move"].abs() / daily["vol_ratio"].replace(0, np.nan)
    daily["direction"] = np.sign(daily["net_move"])
    daily["afternoon_ret"] = np.log(daily["a_close"]) - np.log(daily["a_open"])
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block.dropna(subset=["effort_result_ratio", "afternoon_ret", "direction"])
    block = block[block["direction"] != 0]
    if len(block) < 30:
        print("  too few obs, skipping")
        return

    terciles = pd.qcut(block["effort_result_ratio"], 3, labels=["LOW_effort_HIGH_result", "MID", "HIGH_effort_LOW_result"])
    block = block.assign(tercile=terciles)

    for tname in ["LOW_effort_HIGH_result", "MID", "HIGH_effort_LOW_result"]:
        sub = block[block["tercile"] == tname]
        print(f"  -- {tname} (n={len(sub):,}) --")
        for name, sign in [("CONTINUATION", 1), ("REVERSAL", -1)]:
            signed = (sub["afternoon_ret"] * sub["direction"] * sign).to_numpy()
            if len(signed) < 15:
                print(f"    {name}: too few obs")
                continue
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    {name}: mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sigflag}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building Effort-vs-Result signal...")
    daily = build_daily(rth)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Wyckoff's Effort-vs-Result: morning net move relative to volume behind it, predicting")
    print("the afternoon -- never before tested in this program.")


if __name__ == "__main__":
    main()
