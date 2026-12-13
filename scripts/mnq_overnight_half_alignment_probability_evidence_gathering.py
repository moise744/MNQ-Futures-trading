"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.394+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

A genuinely fresh session-transition construction on MNQ: does the FIRST
HALF of the overnight (CME Globex) session -- 16:00 ET (RTH close) through
midnight -- carry directional momentum into the SECOND HALF -- midnight
through 09:30 ET (RTH open)? Distinct from every prior overnight
construction (full-overnight return v19.21 MARGINAL; overnight range
v22.185 magnitude; overnight swing-density v22.372/381 magnitude; overnight
VWAP deviation/position/slope v22.49/50/338/343; the intraday pre-lull/
post-lull alignment v22.392, which splits the RTH midday lull, not the
overnight session) -- this is the first screen to split the OVERNIGHT
session itself into two sub-windows and test alignment between them.

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): CONTINUATION (the first half's own move reflects a genuine,
still-unfolding directional shift that persists into the thinner, more
Asia/early-Europe-dominated second half) vs. EXHAUSTION/REVERSAL (the
first half's own move, occurring in the immediate post-RTH-close
liquidity air-pocket, overextends and is partially unwound once deeper
overnight participation from London arrives) -- direction not assumed
in advance.

Construction: for each RTH trading day, first_half_direction = sign of
the log return from the first to the last bar in [16:00 ET prior day,
24:00 ET prior day); second_half_direction = sign of the log return from
the first to the last bar in [00:00 ET today, 09:30 ET today). Primary
output: P(second half matches first half's own direction) tested against
a null of 0.5 via block-bootstrap on the binary match indicator.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1` remain frozen
and are not touched or conditioned by this genuinely new, independent
screen.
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

RTH_START, RTH_END = "09:30", "16:00"
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_half_alignment(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full = full.sort_index()

    trading_dates = sorted(set(rth.index.tz_convert("America/New_York").date))
    rows = []
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]

        first_half_start = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        midnight = pd.Timestamp.combine(today, pd.Timestamp("00:00").time()).tz_localize("America/New_York")
        second_half_end = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")

        first_window = full.loc[first_half_start:midnight]
        first_window = first_window[(first_window.index > first_half_start) & (first_window.index < midnight)]
        second_window = full.loc[midnight:second_half_end]
        second_window = second_window[(second_window.index >= midnight) & (second_window.index < second_half_end)]

        if len(first_window) < 2 or len(second_window) < 2:
            continue

        first_ret = np.log(first_window["close"].iloc[-1] / first_window["open"].iloc[0])
        second_ret = np.log(second_window["close"].iloc[-1] / second_window["open"].iloc[0])
        if first_ret == 0 or second_ret == 0:
            continue

        rows.append({
            "trade_date": pd.Timestamp(today),
            "first_ret": first_ret,
            "second_ret": second_ret,
        })
    daily = pd.DataFrame(rows).set_index("trade_date").sort_index()
    daily["match"] = (np.sign(daily["second_ret"]) == np.sign(daily["first_ret"])).astype(int)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    print(f"  n days: {len(block):,}")
    if len(block) < 15:
        print("  too few obs, skipping")
        return

    res = block_bootstrap_mean(block["match"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (block["second_ret"] * np.sign(block["first_ret"])).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  P(second half continues first half's direction)={res.point_estimate:.3f} "
          f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
    print(f"  mean signed second-half return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: P(overnight half-alignment continuation)\n{'=' * 90}")
    for year in years:
        sub = daily[(daily.index >= pd.Timestamp(f"{year}-01-01")) & (daily.index <= pd.Timestamp(f"{year}-12-31"))]
        if len(sub) < 30:
            print(f"  {year}: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub["match"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(sub)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily panel with overnight first-half/second-half direction alignment...")
    daily = build_daily_half_alignment(full, rth)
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
