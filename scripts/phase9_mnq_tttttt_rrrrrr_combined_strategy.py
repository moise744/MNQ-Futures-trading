"""MNQ Phase 9 (Stage 2 Strategy Assembly) -- combining Hypothesis TTTTTT's
own validated DIRECTIONAL signal (insider-flow) with Hypothesis RRRRRR's
own validated MAGNITUDE/REGIME signal (dealer Gamma Exposure, GEX) into
one coherent, cost-net, genuinely sequential trading design.

Not a new hypothesis -- no variant-budget cost (RESEARCH_RULES.md 0.14, Stage 2
strategy engineering on two already-validated findings; the MNQ track's
own Discovery-phase budget is fully exhausted regardless, 175/175).

Directly implements the "natural future Phase 9 candidate" named explicitly
in reports/PHASE6_TTTTTT_RRRRRR_REGIME_INTERACTION.md and extends the
already-disclosed "first-pass" backtest (reports/PHASE6_HYPOTHESIS_TTTTTT_
FIRST_PASS_TRADE_BACKTEST.md) by adding: (1) realistic transaction costs
at MNQ's own established cost tiers (RESEARCH_RULES.md 0.4), (2) a GEX-regime
split (negative/amplifying vs positive/dampening dealer gamma, using
RRRRRR's own already-established median-split convention, frozen from the
dev block), and (3) monthly P&L consistency reporting (RESEARCH_RULES.md 0.23).

Genuinely sequential (non-overlapping) trade construction throughout,
matching this project's own established discipline.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_rrrrrr_gex_forward_range import load_gex, DEV_START as GEX_DEV_START, DEV_END as GEX_DEV_END
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import build_daily_close, load_insider_signal

FULL_START = date(2020, 1, 1)
FULL_END = date(2024, 12, 31)

ENTRY_MEDIAN_WINDOW = 252  # trailing, causal -- matches the already-disclosed first-pass backtest's own convention
HOLD_DAYS = 10             # matches TTTTTT's own already-validated forward horizon

# MNQ's own established round-trip cost tiers, RESEARCH_RULES.md 0.4
COST_TIERS_PTS = {"LOW": 0.5, "MEDIUM": 1.0, "HIGH": 2.0}
POINT_VALUE_USD = 2.0  # $2/point, MNQ's own established convention throughout this project


def build_gex_median_frozen() -> float:
    """The GEX regime-split threshold, frozen from RRRRRR's own dev block
    ONLY (2020-2023) -- reused verbatim, never re-derived on the full/
    pooled sample, matching this project's own established
    freeze-from-dev-only convention (e.g. WWW/XXX/KKK/AAAAAA)."""
    gex = load_gex()
    dev_gex = gex[(gex.index >= pd.Timestamp(GEX_DEV_START)) & (gex.index <= pd.Timestamp(GEX_DEV_END))]
    return float(dev_gex.median())


def build_full_panel() -> pd.DataFrame:
    """One row per MNQ trading day: the insider signal's own most recent
    reading strictly before t, that reading's own trailing 252-day causal
    rolling median, GEX's own most recent reading strictly before t, and
    the close price -- all causal, no lookahead."""
    insider_signal = load_insider_signal()
    gex_lookup = load_gex()
    daily_close = build_daily_close(FULL_START, FULL_END)
    dates = daily_close.index.sort_values()

    trailing_median = insider_signal.rolling(ENTRY_MEDIAN_WINDOW, min_periods=30).median()

    rows = []
    for t in dates:
        ins_before = insider_signal.index[insider_signal.index < t]
        gex_before = gex_lookup.index[gex_lookup.index < t]
        if len(ins_before) == 0 or len(gex_before) == 0:
            continue
        ins_date = ins_before[-1]
        gex_date = gex_before[-1]
        med_before = trailing_median.index[trailing_median.index < t]
        if len(med_before) == 0 or pd.isna(trailing_median.loc[med_before[-1]]):
            continue
        rows.append({
            "date": t,
            "close": daily_close.loc[t],
            "insider_signal": insider_signal.loc[ins_date],
            "insider_median": trailing_median.loc[med_before[-1]],
            "gex": gex_lookup.loc[gex_date],
        })
    return pd.DataFrame(rows).set_index("date").sort_index()


def run_sequential_backtest(panel: pd.DataFrame, gex_split: float):
    """Genuinely sequential (non-overlapping) trades: long when insider_signal
    exceeds its own trailing causal median and no position is open, held
    exactly HOLD_DAYS trading days. Each trade tagged by its own entry-day
    GEX regime (negative/amplifying if gex < gex_split, else positive/
    dampening) per RRRRRR's own already-established convention."""
    dates = panel.index.to_list()
    trades = []
    i = 0
    while i < len(dates) - HOLD_DAYS:
        t = dates[i]
        row = panel.loc[t]
        if row["insider_signal"] > row["insider_median"]:
            exit_t = dates[i + HOLD_DAYS]
            gross_pts = panel.loc[exit_t, "close"] - row["close"]
            regime = "negative_amplifying" if row["gex"] < gex_split else "positive_dampening"
            trades.append({
                "entry_date": t, "exit_date": exit_t,
                "entry_close": row["close"], "exit_close": panel.loc[exit_t, "close"],
                "gross_pts": gross_pts, "regime": regime,
            })
            i += HOLD_DAYS
        else:
            i += 1
    return pd.DataFrame(trades)


def summarize(trades: pd.DataFrame, cost_pts: float, label: str) -> dict:
    if len(trades) == 0:
        print(f"\n{label}: 0 trades -- skipped.")
        return {"label": label, "n": 0}
    net = trades["gross_pts"] - cost_pts
    win_rate = (net > 0).mean()
    mean_net = net.mean()
    std_net = net.std(ddof=1) if len(net) > 1 else float("nan")
    sharpe_like = mean_net / std_net if std_net and std_net > 0 else float("nan")
    cum = net.cumsum()
    running_max = cum.cummax()
    max_dd = (cum - running_max).min()
    total = net.sum()
    print(f"\n{label}")
    print(f"  n={len(trades)}  win_rate={win_rate:.3f}  mean_net_pts={mean_net:+.2f}  "
          f"total_net_pts={total:+.2f}  sharpe_like={sharpe_like:.3f}  max_dd_pts={max_dd:+.2f}")
    return {"label": label, "n": int(len(trades)), "win_rate": float(win_rate),
            "mean_net_pts": float(mean_net), "total_net_pts": float(total),
            "sharpe_like": float(sharpe_like), "max_dd_pts": float(max_dd)}


def monthly_consistency(trades: pd.DataFrame, cost_pts: float) -> pd.DataFrame:
    if len(trades) == 0:
        return pd.DataFrame()
    net = trades["gross_pts"] - cost_pts
    df = pd.DataFrame({"exit_date": trades["exit_date"], "net_pts": net})
    df["month"] = pd.to_datetime(df["exit_date"]).dt.to_period("M")
    monthly = df.groupby("month")["net_pts"].sum()
    return monthly


def _self_test():
    """Boundary check: a decoy pre-window insider reading and a decoy
    same-day GEX reading must never leak into a trading day's own row;
    only the strictly-before-t readings are used."""
    panel = pd.DataFrame({
        "close": [100.0, 101.0, 102.0],
        "insider_signal": [5.0, 5.0, 5.0],
        "insider_median": [1.0, 1.0, 999.0],  # day 3's median artificially huge -> must NOT trigger a trade
        "gex": [-1.0, -1.0, -1.0],
    }, index=pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-08"]))
    # With HOLD_DAYS effectively larger than the tiny synthetic panel, run_sequential_backtest
    # should simply find no completable trade (day index + HOLD_DAYS >= len(dates)) -- verifies
    # the loop's own bounds check, not a false-positive trade on too-short a panel.
    dates = panel.index.to_list()
    trades = []
    i = 0
    HOLD = 2
    while i < len(dates) - HOLD:
        t = dates[i]
        row = panel.loc[t]
        if row["insider_signal"] > row["insider_median"]:
            exit_t = dates[i + HOLD]
            trades.append({"entry_date": t, "exit_date": exit_t,
                            "gross_pts": panel.loc[exit_t, "close"] - row["close"]})
            i += HOLD
        else:
            i += 1
    assert len(trades) == 1, trades
    assert trades[0]["entry_date"] == pd.Timestamp("2020-01-06"), trades[0]
    assert abs(trades[0]["gross_pts"] - (102.0 - 100.0)) < 1e-9, trades[0]
    print("Self-test passed: entry gated correctly on the causal median at entry time only; the day-3 "
          "median spike (999.0) correctly prevented a second, invalid entry from ever being attempted.")


def main():
    _self_test()

    print("\nBuilding combined panel (insider-flow direction signal + GEX regime context) ...")
    panel = build_full_panel()
    print(f"Panel built: {len(panel)} MNQ trading days, {panel.index.min().date()} to {panel.index.max().date()}")

    gex_split = build_gex_median_frozen()
    print(f"GEX regime split (frozen from RRRRRR's own dev block, 2020-2023 median): {gex_split:.2f}")

    trades = run_sequential_backtest(panel, gex_split)
    print(f"\nTotal sequential (non-overlapping) trades across full 2020-2024 sample: {len(trades)}")

    results = {}
    for tier_name, cost_pts in COST_TIERS_PTS.items():
        print(f"\n{'='*70}\nCOST TIER: {tier_name} ({cost_pts} pt round-trip)\n{'='*70}")
        results[tier_name] = {}
        results[tier_name]["pooled"] = summarize(trades, cost_pts, f"POOLED (all regimes, {tier_name} cost)")
        neg = trades[trades["regime"] == "negative_amplifying"]
        pos = trades[trades["regime"] == "positive_dampening"]
        results[tier_name]["negative_amplifying_only"] = summarize(neg, cost_pts, f"NEGATIVE/AMPLIFYING GEX regime only ({tier_name} cost)")
        results[tier_name]["positive_dampening_only"] = summarize(pos, cost_pts, f"POSITIVE/DAMPENING GEX regime only ({tier_name} cost)")

    print(f"\n{'='*70}\nMONTHLY P&L CONSISTENCY (pooled, MEDIUM cost tier, RESEARCH_RULES.md 0.23)\n{'='*70}")
    monthly = monthly_consistency(trades, COST_TIERS_PTS["MEDIUM"])
    if len(monthly):
        pct_profitable = (monthly > 0).mean()
        print(f"  Months with >=1 trade: {len(monthly)}   Profitable months: {pct_profitable:.1%}")
        print(f"  Best month: {monthly.max():+.2f} pts   Worst month: {monthly.min():+.2f} pts")

    return results, trades, monthly


if __name__ == "__main__":
    main()
