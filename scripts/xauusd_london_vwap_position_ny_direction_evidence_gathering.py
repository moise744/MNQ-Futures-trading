"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.405+)
-- Track B, under the v22.385 conditional-directional-probability
objective: a genuinely fresh XAU/USD BASE mechanism -- the London
session's own VWAP POSITION within its own range (a close-location-value
analogue applied to the entire session's own volume-weighted average,
not a single bar's own close), predicting the immediately-following NEW
YORK session's own direction. Mirrors MNQ's own overnight-VWAP-position
screen (v22.343, NULL) but built and parameterized entirely fresh on
XAU/USD's own London/NY session pair -- genuinely distinct from every
prior XAU/USD London-NY construction: the level-break screen (v22.70,
NULL, uses London's own high/low as a breakout LEVEL) and the direction-
alignment screen (v22.393, NULL, uses London's own OPEN-TO-CLOSE return
sign, not VWAP's own positioning within the range) neither test this
specific pressure-positioning measure.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: a HIGH London-VWAP-position (VWAP sits close to the
session's own high) reflects London's own volume having concentrated
near the top of its own range -- genuine buying pressure absorbed and
held elevated, not merely a brief spike -- favoring CONTINUATION into NY
(a structural change in fair value that NY's own deeper participation
continues to price in). The REVERSAL account holds the opposite: London
is itself a thinner session than NY (the world's deepest gold trading
window, via COMEX), so volume concentrated near one extreme during
London may reflect an overextended, thin-liquidity imbalance rather than
genuine value discovery, favoring mean-reversion once NY's own deeper
liquidity reasserts.

Construction: causal-ordering verified first (London's own last bar
strictly precedes NY's own first bar on the same UTC date, per the
v22.373 standing discipline -- already confirmed safe for this exact
session pair in v22.393, re-verified here independently). London VWAP =
volume-weighted average of typical price over the full London window;
position = (vwap - low) / (high - low), computed once per session,
fully known before NY begins (causal). Top/bottom tercile position
(extreme concentration near one end) defines the event; forward return
= NY's own open-to-close return, signed onto CONTINUATION (matching the
position's own implied direction) and REVERSAL (against it). Reports
both the hit-rate/probability metric and the mean-return metric per the
v22.385 framing.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Standard dev 2020-2022/validation 2023-2025 split.
MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1 entirely untouched
(XAUUSD_ARLB1 remains ARTIFACT per v22.373).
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

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def verify_causal_ordering(full: pd.DataFrame) -> None:
    """Direct timestamp-ordering check, per the v22.373 standing lesson."""
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date
    london = full[full["session"] == "london"]
    ny = full[full["session"] == "new_york"]

    london_last = london.groupby("utc_date")["timestamp"].max()
    ny_first = ny.groupby("utc_date")["timestamp"].min()
    merged = pd.DataFrame({"london_last": london_last, "ny_first": ny_first}).dropna()
    violations = (merged["london_last"] >= merged["ny_first"]).sum()
    print(f"  Causal-ordering check: {len(merged):,} dates checked, {violations} violations "
          f"(london's own last bar AFTER ny's own first bar) -- {'PASS' if violations == 0 else 'FAIL'}")
    if violations > 0:
        raise RuntimeError("Causal-ordering check FAILED -- construction is not safe, aborting per v22.373 discipline")


def build_daily(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date
    full["typical"] = (full["high"] + full["low"] + full["close"]) / 3.0

    london = full[full["session"] == "london"].copy()
    ny = full[full["session"] == "new_york"].copy()

    # London VWAP position within its own range, causal (fully known before NY begins)
    london["tp_vol"] = london["typical"] * london["volume"]
    lon_agg = london.groupby("utc_date").agg(
        london_high=("high", "max"), london_low=("low", "min"),
        tp_vol_sum=("tp_vol", "sum"), vol_sum=("volume", "sum"),
    )
    lon_agg = lon_agg[(lon_agg["vol_sum"] > 0) & (lon_agg["london_high"] > lon_agg["london_low"])]
    lon_agg["london_vwap"] = lon_agg["tp_vol_sum"] / lon_agg["vol_sum"]
    lon_agg["vwap_pos"] = (lon_agg["london_vwap"] - lon_agg["london_low"]) / (lon_agg["london_high"] - lon_agg["london_low"])

    ny_daily = ny.groupby("utc_date").agg(ny_open=("open", "first"), ny_close=("close", "last"))
    ny_daily["ny_ret"] = np.log(ny_daily["ny_close"] / ny_daily["ny_open"])

    daily = lon_agg[["vwap_pos"]].join(ny_daily[["ny_ret"]], how="inner")
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    return daily.dropna(subset=["vwap_pos", "ny_ret"])


def run_group(sub: pd.DataFrame, label: str, implied_sign: int):
    n = len(sub)
    if n < 20:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    cont_match = (np.sign(sub["ny_ret"]) == implied_sign).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (sub["ny_ret"] * implied_sign * 10000).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0)
    sig_p = "SIG" if prob_res.p_value < 0.05 else "ns"
    sig_r = "SIG" if ret_res.p_value < 0.05 else "ns"
    print(f"    {label}: n={n}, P(continuation)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig_p}] "
          f"| mean signed NY return={ret_res.point_estimate:+.2f}bp p={ret_res.p_value:.4f} [{sig_r}]")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": ret_res.point_estimate, "ret_p": ret_res.p_value}


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    lo = block["vwap_pos"].quantile(1 / 3)
    hi = block["vwap_pos"].quantile(2 / 3)
    low_g = block[block["vwap_pos"] <= lo]
    high_g = block[block["vwap_pos"] >= hi]
    print(f"  n total: {len(block):,} (low n={len(low_g):,}, high n={len(high_g):,})")
    print("  LOW-position (VWAP near session low, implied direction DOWN):")
    run_group(low_g, "low", -1)
    print("  HIGH-position (VWAP near session high, implied direction UP):")
    run_group(high_g, "high", 1)


def run_year(daily: pd.DataFrame, year: int, group: str):
    yr = daily[daily.index.year == year]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    lo = yr["vwap_pos"].quantile(1 / 3)
    hi = yr["vwap_pos"].quantile(2 / 3)
    sub = yr[yr["vwap_pos"] >= hi] if group == "high" else yr[yr["vwap_pos"] <= lo]
    sign = 1 if group == "high" else -1
    if len(sub) < 8:
        print(f"  {year}: too few obs in group ({len(sub)}), skipping")
        return
    cont_match = (np.sign(sub["ny_ret"]) == sign).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=2, n_bootstrap=2000, seed=0, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: n={len(sub)} P(continuation)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute corpus (2019-2026)...")
    full = load_range("2019-01-01", "2026-08-31")

    print("Verifying causal ordering of London -> NY on the same UTC date (v22.373 discipline)...")
    verify_causal_ordering(full)

    print("Building daily London-VWAP-position x NY-direction panel...")
    daily = build_daily(full)
    print(f"Total usable trading days: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication, HIGH-position group\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "high")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("London VWAP position -> NY direction, both accounts tested. Question B, probability-first per v22.385.")


if __name__ == "__main__":
    main()
