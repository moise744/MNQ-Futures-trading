"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.386+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size,
year-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

A genuinely fresh OHLC-derived condition: the single largest 1-minute
"flash move" within the overnight session (the bar with the largest
absolute return) -- distinct from every prior overnight construction
(swing-point COUNT, v22.372/381; RANGE, v22.185/382; VWAP deviation,
v22.49/50; VWAP position, v22.343 -- none isolate the single most
extreme individual bar's own direction as the signal).

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): CONTINUATION (the flash move reflects a genuine, still
-unfolding information shock that RTH continues to price in) vs.
EXHAUSTION/REVERSAL (a single-bar overnight spike on thin liquidity is a
transient overreaction that RTH corrects once deeper liquidity arrives)
-- direction not assumed in advance.

Construction: RTH-only entries/exits per Part I Sec 2's hard no
-overnight-exposure requirement; overnight session (prior RTH close
16:00 ET through today's RTH open 09:30 ET) used only to define the
signal per Part I Sec 19. flash_direction = sign of the single 1-minute
bar with the largest |log return| within the overnight window; target =
sign of the RTH open-to-close return. Primary output: P(RTH direction
matches flash_direction) tested against a null of 0.5 via a moving
-block bootstrap on the binary match indicator. Mean signed RTH return
reported alongside as effect-size context.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched -- a genuinely NEW
base mechanism, not a conditioning of an existing candidate.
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

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full = full.sort_index()

    rth_daily = rth.copy()
    rth_daily["trade_date"] = rth_daily.index.date
    rth_agg = rth_daily.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    rth_agg.index = pd.to_datetime(rth_agg.index)

    trading_dates = sorted(rth_agg.index.date)
    rows = []
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp("16:00").time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp("09:30").time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        if len(window) < 10:
            continue

        bar_ret = np.log(window["close"] / window["open"])
        idx_max = bar_ret.abs().idxmax()
        flash_ret = bar_ret.loc[idx_max]
        if flash_ret == 0:
            continue
        flash_direction = np.sign(flash_ret)

        today_ts = pd.Timestamp(today)
        if today_ts not in rth_agg.index:
            continue
        rth_open = rth_agg.loc[today_ts, "rth_open"]
        rth_close = rth_agg.loc[today_ts, "rth_close"]
        rth_ret = np.log(rth_close / rth_open)
        if rth_ret == 0:
            continue

        rows.append({
            "trade_date": today_ts, "flash_direction": flash_direction,
            "flash_magnitude": abs(flash_ret), "rth_ret": rth_ret,
            "match": 1 if np.sign(rth_ret) == flash_direction else 0,
        })
    return pd.DataFrame(rows).set_index("trade_date").sort_index()


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    print(f"  n days: {len(block):,}")
    if len(block) < 15:
        print("  too few obs, skipping")
        return

    res = block_bootstrap_mean(block["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (block["rth_ret"] * block["flash_direction"]).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  P(continuation of flash direction)={res.point_estimate:.3f} "
          f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
    print(f"  mean signed RTH return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: P(continuation of overnight flash-move direction)\n{'=' * 90}")
    for year in years:
        sub = daily[(daily.index >= pd.Timestamp(f"{year}-01-01")) & (daily.index <= pd.Timestamp(f"{year}-12-31"))]
        if len(sub) < 30:
            print(f"  {year}: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(sub)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily panel with overnight flash-move direction...")
    daily = build_daily(full, rth)
    print(f"Total usable trading days: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_year_check(daily, [2020, 2021, 2022, 2023, 2024, 2025])

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Primary output: conditional directional probability (P(continuation) vs. 50%), effect size,")
    print("year-by-year stability, and dev/validation OOS result -- per the v22.385 refined objective.")


if __name__ == "__main__":
    main()
