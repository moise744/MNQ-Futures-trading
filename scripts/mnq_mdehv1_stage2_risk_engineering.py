"""Stage 2 risk-engineering work on MNQ_MDEHV1 (multi-day extreme-move
reversal, HIGH-volume-conditioned, 3-day hold; formally registered as
MNQ-OHLC Trial #3, v22.165, PROMISING/EXPLORATORY, NOT SUPPORTED --
Gate 2 validation individually underpowered at n=52, not a robustness/
cost/sign-instability problem). This is the "multi-day extreme-move
reversal risk-engineering problem" the owner explicitly named as the
next research decision once the alternative-sampling track closed
(v22.320).

The registered construction's own single biggest, still-unaddressed
practical gap (flagged repeatedly, v22.129/131/132/153/154, never
resolved): at the ORIGINAL 5-day hold, max single-trade adverse
excursion reached 1,340-2,734 points -- dwarfing the average net payoff
-- and no ordinary (percentile-based or structural) stop cleanly worked
(v22.131's own confirmed-entry attempt made things WORSE, mirroring the
identical lesson already learned for MNQ_CAA1's own stop-delay tests).
Shortening to 3 days (v22.132) and HIGH-volume-conditioning (v22.133)
improved the risk-adjusted shape but did not itself resolve the tail-
risk question at the FINAL, registered construction -- this script
closes that gap directly, mirroring the MNQ_CAA1 catastrophic-stop
precedent (v22.33) rather than re-litigating the mechanism itself.

The registered entry/exit/direction/threshold are entirely FROZEN and
unmodified throughout (Part II Sec II.1/II.9: capital and stop design
are Stage 2 questions, never Stage 1 mechanism modifications). No new
hypothesis is tested; this is Stage 2 execution/risk engineering on an
already-registered Stage 1 trial (MNQ-OHLC ledger, 3/60 used) -- no
additional variant budget consumed.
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
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import (
    EXTREME_DECILE, build_daily_closes, build_signal,
)
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import (
    build_daily_volume, build_volume_zscore,
)

HOLD_DAYS = 3
BLOCK_SIZE = 5
ROUND_TURN_COST_POINTS = 1.5
POINT_VALUE_USD = 2.0  # MNQ Micro: $2/point
RISK_PCT = 0.01
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
CATASTROPHIC_MULTIPLES = [2.0, 3.0, 4.0]


def get_highvol_trades(signal: pd.DataFrame, vol_z: pd.Series, daily_hilo: pd.DataFrame,
                        start: str, end: str) -> pd.DataFrame:
    """Reproduces the exact frozen MNQ_MDEHV1 event population + per-trade path stats
    (entry date, direction, entry price, exit price, MAE, MFE, gross P&L points)."""
    valid = signal.loc[(signal.index >= start) & (signal.index <= end)].dropna(subset=["z"])
    lo, hi = valid["z"].quantile(EXTREME_DECILE), valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])
    vol_hi_thresh = events["vol_z"].quantile(2 / 3)
    high_events = events[events["vol_z"] >= vol_hi_thresh]

    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)
    rows = []
    for ts, row in high_events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HOLD_DAYS >= n:
            continue
        fade_dir = -row["direction"]
        entry = daily_hilo["close"].iloc[pos]
        window = daily_hilo.iloc[pos + 1:pos + 1 + HOLD_DAYS]
        if len(window) == 0:
            continue
        if fade_dir == 1:
            mfe = window["high"].max() - entry
            mae = entry - window["low"].min()
        else:
            mfe = entry - window["low"].min()
            mae = window["high"].max() - entry
        exit_price = window["close"].iloc[-1]
        exit_date = window.index[-1]
        gross = (exit_price - entry) * fade_dir
        rows.append({
            "entry_date": ts, "exit_date": exit_date, "direction": fade_dir,
            "gross_pnl_pt": gross, "mae_pt": max(mae, 0.0), "mfe_pt": max(mfe, 0.0),
        })
    return pd.DataFrame(rows)


def apply_catastrophic_stop(trades: pd.DataFrame, stop_pt: float) -> pd.DataFrame:
    """Caps the net P&L for any trade whose own realized MAE would have hit the stop
    (daily-resolution approximation, same convention as this program's own MAE/MFE work
    throughout the multi-day family -- intrabar/intraday timing within the window is not
    separately modeled, a disclosed limitation of daily-bar-only data)."""
    out = trades.copy()
    stopped = out["mae_pt"] >= stop_pt
    out["capped_gross_pnl_pt"] = np.where(stopped, -stop_pt, out["gross_pnl_pt"])
    out["stopped_out"] = stopped
    return out


def report_block(label: str, net: np.ndarray):
    res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  {label}: n={len(net)}, net_mean={res.point_estimate:+.1f}pt, p={res.p_value:.4f} [{sig}], "
          f"win_rate={(net>0).mean():.1%}, worst={net.min():+.1f}pt")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    dev = get_highvol_trades(signal, vol_z, daily_hilo, DEV_START, DEV_END)
    val = get_highvol_trades(signal, vol_z, daily_hilo, VAL_START, VAL_END)
    print(f"\nDev trades: n={len(dev)}, Validation trades: n={len(val)}")

    # ---- 1. Baseline (no stop), gross and net of disclosed cost ----
    print(f"\n{'=' * 90}\n1. BASELINE (no stop) -- gross and net of {ROUND_TURN_COST_POINTS}pt disclosed cost\n{'=' * 90}")
    for label, trades in [("DEVELOPMENT", dev), ("VALIDATION", val)]:
        gross = trades["gross_pnl_pt"].to_numpy()
        net = gross - ROUND_TURN_COST_POINTS
        print(f"\n  {label} -- gross:")
        report_block("gross", gross)
        print(f"  {label} -- net of cost:")
        report_block("net", net)
        print(f"  {label} -- MAE p50/p75/p90/p95/max: "
              f"{np.percentile(trades['mae_pt'],50):.1f} / {np.percentile(trades['mae_pt'],75):.1f} / "
              f"{np.percentile(trades['mae_pt'],90):.1f} / {np.percentile(trades['mae_pt'],95):.1f} / "
              f"{trades['mae_pt'].max():.1f} pt")

    # ---- 2. Catastrophic-only stop, frozen from DEV p95 MAE, applied unchanged to validation ----
    dev_p95_mae = float(np.percentile(dev["mae_pt"], 95))
    print(f"\n{'=' * 90}\n2. CATASTROPHIC STOP -- frozen basis: dev-block p95 MAE = {dev_p95_mae:.1f}pt "
          f"(dev max={dev['mae_pt'].max():.1f}pt, val max={val['mae_pt'].max():.1f}pt = "
          f"{val['mae_pt'].max()/dev_p95_mae:.2f}x dev p95)\n{'=' * 90}")
    best_mult_summary = {}
    for mult in CATASTROPHIC_MULTIPLES:
        stop_pt = mult * dev_p95_mae
        print(f"\n  --- {mult:.0f}x dev p95 = {stop_pt:.1f}pt (${stop_pt*POINT_VALUE_USD:.0f}/contract) ---")
        for label, trades in [("DEVELOPMENT", dev), ("VALIDATION", val)]:
            capped = apply_catastrophic_stop(trades, stop_pt)
            n_stopped = int(capped["stopped_out"].sum())
            net = capped["capped_gross_pnl_pt"].to_numpy() - ROUND_TURN_COST_POINTS
            print(f"    {label}: stopped out {n_stopped}/{len(capped)} ({100*n_stopped/len(capped):.1f}%)")
            report_block(f"    {label} capped-net", net)
            best_mult_summary[(mult, label)] = (net.mean(), net.min())

    # ---- 3. Position sizing under the capped worst-case loss (1% risk convention) ----
    print(f"\n{'=' * 90}\n3. IMPLIED CAPITAL (1% risk convention, {POINT_VALUE_USD:.0f}$/pt, 1 contract)\n{'=' * 90}")
    pooled = pd.concat([dev, val], ignore_index=True)
    uncapped_worst_usd = pooled["mae_pt"].max() * POINT_VALUE_USD
    print(f"  Uncapped historical worst-case loss (pooled 2020-2025 MAE max): "
          f"{pooled['mae_pt'].max():.1f}pt = ${uncapped_worst_usd:.2f}/contract -> "
          f"implied account @ 1% risk = ${uncapped_worst_usd/RISK_PCT:,.0f}")
    for mult in CATASTROPHIC_MULTIPLES:
        stop_pt = mult * dev_p95_mae
        capped_usd = stop_pt * POINT_VALUE_USD
        print(f"  {mult:.0f}x dev-p95 catastrophic stop ({stop_pt:.1f}pt = ${capped_usd:.2f}/contract) -> "
              f"implied account @ 1% risk = ${capped_usd/RISK_PCT:,.0f}")

    # ---- 4. Monthly P&L, pooled 2020-2025, baseline (no stop) and best catastrophic-stop candidate ----
    print(f"\n{'=' * 90}\n4. MONTHLY P&L (pooled 2020-2025), net of {ROUND_TURN_COST_POINTS}pt cost, $ terms, 1 contract\n{'=' * 90}")
    stop_pt_3x = 3.0 * dev_p95_mae
    pooled_capped = apply_catastrophic_stop(pooled, stop_pt_3x)
    pooled_capped["net_usd"] = (pooled_capped["capped_gross_pnl_pt"] - ROUND_TURN_COST_POINTS) * POINT_VALUE_USD
    pooled_capped["month"] = pd.to_datetime(pooled_capped["entry_date"]).dt.to_period("M")
    monthly = pooled_capped.groupby("month")["net_usd"].agg(["sum", "count"])
    n_pos = int((monthly["sum"] > 0).sum())
    n_neg = int((monthly["sum"] < 0).sum())
    n_zero_or_flat = len(monthly) - n_pos - n_neg
    print(f"  Active months: {len(monthly)}, positive: {n_pos} ({100*n_pos/len(monthly):.1f}%), "
          f"negative: {n_neg} ({100*n_neg/len(monthly):.1f}%), flat: {n_zero_or_flat}")
    print(f"  Total net P&L (3x-dev-p95-capped, pooled): ${pooled_capped['net_usd'].sum():,.2f}")
    print(f"  Mean/trade: ${pooled_capped['net_usd'].mean():+.2f}, n trades: {len(pooled_capped)}")
    print(f"  Worst single month: ${monthly['sum'].min():+.2f} ({monthly['sum'].idxmin()})")
    print(f"  Best single month: ${monthly['sum'].max():+.2f} ({monthly['sum'].idxmax()})")
    yearly = pooled_capped.copy()
    yearly["year"] = pd.to_datetime(yearly["entry_date"]).dt.year
    yr_pnl = yearly.groupby("year")["net_usd"].sum()
    print(f"\n  Yearly net P&L: {dict(yr_pnl.round(2))}")
    print(f"  Years net-positive: {(yr_pnl > 0).sum()}/{len(yr_pnl)}")

    print(f"\n{'=' * 90}\nStage 2 risk-engineering conclusion (not a new formal trial)")
    print("=" * 90)
    print("Registered MNQ_MDEHV1 entry/exit/direction/threshold entirely frozen throughout.")
    print("Catastrophic stop derived from dev-block p95 MAE only, frozen, applied unchanged to validation.")


if __name__ == "__main__":
    main()
