"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.404+)
-- Track B, under the v22.385 conditional-directional-probability
objective: a genuinely fresh DIRECTIONAL (Question B) test of the
daily-aggregate Roll (1984) implied bid-ask spread -- already validated
as a magnitude classifier predicting forward realized volatility
(intraday, v22.290-291) and as a day-to-day illiquidity-persistence
classifier (v22.399, PROMISING/EXPLORATORY for magnitude) -- but never
itself tested as a standalone predictor of TOMORROW's own directional
return. Distinct from every prior Roll-spread combination this program
has run: the intraday spike/level direction screens (v22.292, v22.302)
operate at 1-minute bar resolution within a session; the conditioning
screens (v22.331/332/333/335/336, v22.366) pair Roll-spread with an
ALREADY-EXISTING candidate's own event population. This screen asks the
question fresh, at full daily resolution, unconditioned on any other
mechanism.

Mechanism, both tested with equal seriousness: HIGH-illiquidity day
(mechanical dislocation account -- an unusually illiquid session reflects
thin, forced liquidity provision, and the following day's own return is
more likely to REVERT as normal liquidity conditions reassert) vs.
LOW-illiquidity day (no comparable claim -- included as the natural
contrast group, not itself predicted to show an effect) vs. the
alternative CONTINUATION account (illiquidity reflects genuine, still-
unresolved information flow that continues into the next session).

Construction: reuses `build_panel()` from
mnq_roll_implied_spread_volatility_evidence_gathering.py verbatim; daily
mean Roll spread causally normalized by a trailing 20-day rolling
average (shifted one day, matching v22.399's own convention exactly),
terciled within each block. Forward target = the FOLLOWING trading day's
own full RTH-session (open-to-close) return, signed onto direction.
Reports both the hit-rate/probability metric and the mean-return metric
per the v22.385 framing.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Standard dev 2020-2022/validation 2023-2025 split.
MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1 entirely untouched.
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
from mnq_roll_implied_spread_volatility_evidence_gathering import build_panel

TRAILING_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    panel = build_panel(rth)
    illiq = panel.groupby("trade_date")["roll_spread"].mean().to_frame("day_roll_spread")
    illiq.index = pd.to_datetime(list(illiq.index))
    illiq = illiq.sort_index()
    illiq["trailing_avg"] = illiq["day_roll_spread"].rolling(TRAILING_DAYS, min_periods=TRAILING_DAYS).mean().shift(1)
    illiq["illiq_ratio"] = illiq["day_roll_spread"] / illiq["trailing_avg"]

    rth2 = rth.copy()
    rth2["trade_date"] = rth2.index.date
    grp = rth2.groupby("trade_date")
    daily_ret = grp.agg(day_open=("open", "first"), day_close=("close", "last"))
    daily_ret["day_ret"] = np.log(daily_ret["day_close"]) - np.log(daily_ret["day_open"])
    daily_ret.index = pd.to_datetime(list(daily_ret.index))
    daily_ret = daily_ret.sort_index()

    merged = illiq.join(daily_ret[["day_ret"]], how="inner")
    merged["next_day_ret"] = merged["day_ret"].shift(-1)
    return merged.dropna(subset=["illiq_ratio", "next_day_ret"])


def run_group(sub: pd.DataFrame, label: str):
    n = len(sub)
    if n < 20:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    prob_res = block_bootstrap_mean((sub["next_day_ret"] > 0).astype(float).tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, null_value=0.5)
    ret_res = block_bootstrap_mean((sub["next_day_ret"] * 10000).tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000)
    sig_p = "SIG" if prob_res.p_value < 0.05 else "ns"
    sig_r = "SIG" if ret_res.p_value < 0.05 else "ns"
    print(f"    {label}: n={n}, P(up)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig_p}] | mean={ret_res.point_estimate:+.2f}bp p={ret_res.p_value:.4f} [{sig_r}]")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": ret_res.point_estimate, "ret_p": ret_res.p_value}


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    lo = block["illiq_ratio"].quantile(1 / 3)
    hi = block["illiq_ratio"].quantile(2 / 3)
    low_g = block[block["illiq_ratio"] <= lo]
    high_g = block[block["illiq_ratio"] > hi]
    print(f"  n total: {len(block)}")
    print("  LOW-illiquidity days -> next-day return:")
    run_group(low_g, "low")
    print("  HIGH-illiquidity days -> next-day return:")
    run_group(high_g, "high")


def run_year(daily: pd.DataFrame, year: int, group_filter):
    yr = daily[daily.index.year == year]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    lo = yr["illiq_ratio"].quantile(1 / 3)
    hi = yr["illiq_ratio"].quantile(2 / 3)
    sub = yr[yr["illiq_ratio"] > hi] if group_filter == "high" else yr[yr["illiq_ratio"] <= lo]
    if len(sub) < 8:
        print(f"  {year}: too few obs in group ({len(sub)}), skipping")
        return
    prob_res = block_bootstrap_mean((sub["next_day_ret"] > 0).astype(float).tolist(), block_size=2, n_bootstrap=2000, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: n={len(sub)} P(up)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily Roll-spread illiquidity level x next-day direction panel...")
    daily = build_daily(rth)
    print(f"Total usable trading days: {len(daily)}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication, HIGH-illiquidity group only\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "high")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily-aggregate Roll-spread illiquidity level -> tomorrow's directional return, unconditioned.")


if __name__ == "__main__":
    main()
