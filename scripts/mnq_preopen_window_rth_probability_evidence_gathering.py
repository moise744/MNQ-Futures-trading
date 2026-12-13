"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.388+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

A genuinely fresh OHLC-derived condition: the PRE-OPEN window's own net
direction -- specifically the last 30 minutes immediately before the RTH
open (09:00-09:29 ET) -- predicting RTH's own direction. Distinct from
the already-tested full-overnight-return screen (v19.21, MARGINAL, uses
the ENTIRE overnight session from the prior RTH close) and the "late
overnight extreme" screen (v22.218, NULL, which tests WHICH EXTREME --
high or low -- occurred later, not the pre-open window's own net
return). The premarket hour immediately preceding the open is when
institutional order flow for the opening auction is most actively
forming; this asks whether ITS OWN net direction specifically (not the
whole overnight session's) carries more or less forward information than
the full-session version already found only MARGINAL.

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): CONTINUATION (the pre-open window reflects the freshest,
most information-relevant positioning immediately ahead of the open,
carrying forward into RTH) vs. EXHAUSTION/REVERSAL (a thin, last-minute
premarket move overshoots and RTH corrects it once deeper liquidity
arrives) -- direction not assumed in advance.

Construction: RTH-only entries/exits per Part I Sec 2; overnight/pre
-open data used only to define the signal per Part I Sec 19. pre_open_
direction = sign of the log return from 09:00 ET to 09:29 ET (the last
bar before RTH open); target = sign of the RTH open-to-close return.
Primary output: P(RTH direction matches pre_open_direction) tested
against a null of 0.5 via block-bootstrap on the binary match indicator.
Mean signed RTH return reported alongside as effect-size context.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched -- a genuinely NEW
base mechanism.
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

PREOPEN_START, PREOPEN_END = "09:00", "09:29"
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
    for today in trading_dates:
        start_ts = pd.Timestamp.combine(today, pd.Timestamp(PREOPEN_START).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(PREOPEN_END).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        if len(window) < 10:
            continue

        pre_open_ret = np.log(window["close"].iloc[-1] / window["open"].iloc[0])
        if pre_open_ret == 0:
            continue

        today_ts = pd.Timestamp(today)
        rth_open = rth_agg.loc[today_ts, "rth_open"]
        rth_close = rth_agg.loc[today_ts, "rth_close"]
        rth_ret = np.log(rth_close / rth_open)
        if rth_ret == 0:
            continue

        rows.append({
            "trade_date": today_ts, "pre_open_direction": np.sign(pre_open_ret),
            "pre_open_magnitude": abs(pre_open_ret), "rth_ret": rth_ret,
            "match": 1 if np.sign(rth_ret) == np.sign(pre_open_ret) else 0,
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
    signed_ret = (block["rth_ret"] * block["pre_open_direction"]).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  P(continuation of pre-open direction)={res.point_estimate:.3f} "
          f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
    print(f"  mean signed RTH return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: P(continuation of pre-open window direction)\n{'=' * 90}")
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

    print("Building daily panel with pre-open window direction...")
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
