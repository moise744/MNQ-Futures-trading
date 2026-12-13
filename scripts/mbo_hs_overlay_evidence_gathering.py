"""MBO Microstructure Track -- H_S overlay experiment (owner directive,
2026-09-24, "New Research Direction: MNQ Information & Microstructure Edge
Discovery"): "investigate whether MBO information can distinguish H_S
value-area-breakdown days that are more likely genuine continuation vs.
more likely temporary weakness/absorption/reversion... Do not modify H_S
merely because a feature looks promising. Treat this as a formally
separated overlay experiment." Also directly answers the user's own
follow-up: can MBO order flow reveal H_S's own eventual outcome early
enough to convert it into an intraday or scalp trade, rather than the
full multi-day hold?

H_S's ENTRY SIGNAL AND EXECUTION MECHANICS ARE NOT MODIFIED ANYWHERE IN
THIS SCRIPT. Every daily bar, value-area computation, raw-signal
detection, and trade simulation reuses the project's own already-existing,
already-validated code (build_corrected_ohlc_profile, build_signals,
build_trades_with_path) verbatim. The only new work is (a) reconstructing
2026 daily bars from MBO trade prints, since the OHLCV-1m corpus does not
cover 2026, and (b) computing MBO order-flow features around each signal,
tested purely as an OVERLAY against the already-frozen outcome -- never
fed back into the signal or exit logic itself.

Disclosed scope limitation, standing since v20.7/v21.2 (RESEARCH_RULES.md Part I
Sec 3): MBO coverage is 2020 + Jan-May 2026 only. H_S's own MIN_GAP=5
raw-signal spacing means this window can only ever contain a small number
of signals (order of 10-25) -- this is an inherently small-n, likely
power-limited (BLOCKED-classification-candidate) exploratory overlay, not
a two-gate test. Every result is reported with its own n; nothing here is
escalated past what the sample size actually supports.

Two questions asked, both pre-registered before any result is seen:

  Q1 (discrimination): does the breakdown day's own RTH aggressor-signed
     order flow into the close -- specifically whether the flow "confirms"
     (aggressive selling AND price actually fell) or "is absorbed"
     (aggressive selling but price barely moved / firmed) -- predict the
     eventual multi-day H_S trade outcome (win vs loss, net points)?

  Q2 (intraday/scalp feasibility): does the very NEXT RTH session's own
     order flow (whole-session net signed flow, and the first-2-hour net
     signed flow specifically, for a genuine "could a scalper already
     tell" test) already point in the eventual trade's own winning
     direction -- i.e. is the outcome legible well before the full 5-day
     hold H_S actually uses?

Both are genuinely two-sided a priori: absorption-confirms-fade AND
absorption-confirms-continuation are both plausible market-behavior
stories (Part II Sec II.6 "name the loser" requires stating both, not
picking the one that sounds better), and next-session flow could equally
plausibly be uninformative (a genuine multi-day mechanism should not
"leak" its own outcome into the very next session) or informative (if the
mechanism the original H_S validation traces to real, front-loaded RTH
price action on hold-days 1/3/4, per the intraday-characterization work
already on record) -- reported regardless of which way it comes out.
"""
from __future__ import annotations

import re
import sys
import time
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.adapters.databento_pre import extract_signed_trade_tape, compute_trade_volume_by_instrument
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_combined_design_audit import build_signals
from scripts.hs_calibrated_hybrid_full_audit import build_trades_with_path
from scripts.hs_calibrated_extreme_skip_hybrid import CALIBRATION_END
from engine.features.significance import block_bootstrap_mean

ET = "America/New_York"
MBO_DIR = Path("data/mbo")


# ---------------------------------------------------------------------------
# STEP 0: self-test the ONE genuinely new piece (MBO -> minute-bar
# reconstruction) against a hand-built synthetic day before trusting it on
# real 2026 data. The signed-trade-tape extractor itself was already
# verified against the slow to_df() reference path on a real day (exact
# match, see conversation record) -- this checks the bar-aggregation logic
# specifically: OHLC and volume must aggregate correctly, and a trade
# exactly on a minute boundary must not double-count or drop.
# ---------------------------------------------------------------------------
def _self_test_minute_bar_construction():
    # synthetic trades: 3 in minute 0, 2 in minute 1 (one exactly on the
    # minute-1 boundary timestamp), signed sizes chosen so the aggregate is
    # hand-checkable.
    rows = [
        (0,                     1, 100.0, 5,  5),   # 00:00:00.000000000
        (30_000_000_000,        1, 102.0, 3, -3),   # 00:00:30
        (55_000_000_000,        1, 101.0, 2,  2),   # 00:00:55  -> minute-0 close=101, high=102, low=100, vol=10, signed=4
        (60_000_000_000,        1, 103.0, 4,  4),   # 00:01:00  -> minute-1 first
        (90_000_000_000,        1, 99.0,  1, -1),   # 00:01:30  -> minute-1 close=99, high=103, low=99, vol=5, signed=3
    ]
    df = pd.DataFrame(rows, columns=["ts", "iid", "price", "size", "signed"])
    df["ts"] = pd.to_datetime(df["ts"], utc=True)
    df = df.set_index("ts").sort_index()
    g = df.groupby(pd.Grouper(freq="1min"))
    bars = pd.DataFrame({
        "open": g["price"].first(), "high": g["price"].max(),
        "low": g["price"].min(), "close": g["price"].last(),
        "volume": g["size"].sum(),
    }).dropna(subset=["close"])
    assert len(bars) == 2, f"expected 2 minute bars, got {len(bars)}"
    b0, b1 = bars.iloc[0], bars.iloc[1]
    assert b0["open"] == 100.0 and b0["high"] == 102.0 and b0["low"] == 100.0 and b0["close"] == 101.0 and b0["volume"] == 10
    assert b1["open"] == 103.0 and b1["high"] == 103.0 and b1["low"] == 99.0 and b1["close"] == 99.0 and b1["volume"] == 5
    flow_bins = df.groupby(pd.Grouper(freq="1min"))["signed"].sum()
    assert flow_bins.iloc[0] == 4 and flow_bins.iloc[1] == 3
    print("Self-test passed (MBO->minute-bar OHLCV + signed-flow aggregation correct on a synthetic boundary case).")


# ---------------------------------------------------------------------------
# Fast 2026 daily-bar reconstruction from MBO (verified extractor, no RTH
# filter here -- H_S's own daily profile is built on the FULL continuous
# Globex session, confirmed empirically: load_continuous_front_month
# returns ~1380 bars/day, 00:00-23:59 UTC, not RTH-restricted).
# ---------------------------------------------------------------------------
def mbo_day_trades(path: Path) -> pd.DataFrame:
    vols = compute_trade_volume_by_instrument(str(path))
    if not vols:
        return pd.DataFrame()
    front = max(vols, key=vols.get)
    rows = extract_signed_trade_tape(str(path), instrument_ids={front})
    if not rows:
        return pd.DataFrame()
    df = pd.DataFrame(rows, columns=["ts", "iid", "price", "size", "signed"])
    df["ts"] = pd.to_datetime(df["ts"], utc=True)
    return df.set_index("ts").sort_index()


def minute_bars_from_trades(trades: pd.DataFrame) -> pd.DataFrame:
    if trades.empty:
        return pd.DataFrame()
    g = trades.groupby(pd.Grouper(freq="1min"))
    bars = pd.DataFrame({
        "open": g["price"].first(), "high": g["price"].max(),
        "low": g["price"].min(), "close": g["price"].last(),
        "volume": g["size"].sum(),
    }).dropna(subset=["close"])
    return bars


def build_2026_daily_inputs():
    files = sorted(f for f in MBO_DIR.iterdir() if "2026" in f.name)
    all_bars, trades_by_date = [], {}
    t0 = time.time()
    for i, f in enumerate(files):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if not m:
            continue
        d = m.group(1)
        trades = mbo_day_trades(f)
        if trades.empty:
            continue
        bars = minute_bars_from_trades(trades)
        if bars.empty:
            continue
        all_bars.append(bars)
        trades_by_date[d] = trades
        if (i + 1) % 20 == 0:
            print(f"  2026 daily-bar build: {i + 1}/{len(files)} days, {time.time() - t0:.0f}s elapsed", flush=True)
    minute_2026 = pd.concat(all_bars).sort_index() if all_bars else pd.DataFrame()
    print(f"  2026 daily-bar build DONE: {len(files)} files -> {len(minute_2026)} minute bars, {time.time() - t0:.0f}s", flush=True)
    return minute_2026, trades_by_date


# ---------------------------------------------------------------------------
# Order-flow features around one signal: RTH-only (the tradable, liquid
# window), on the trigger day itself and the next N trading sessions.
# Reuses the same aggressor-sign convention as the running Hypothesis
# Family #1 screen; deliberately does NOT feed anything back into H_S's own
# signal/exit logic (overlay only).
# ---------------------------------------------------------------------------
def rth_flow_features(trades: pd.DataFrame) -> dict:
    if trades.empty:
        return {"signed_flow": np.nan, "n_trades": 0, "rth_return": np.nan,
                "first2h_signed_flow": np.nan}
    ny = trades.index.tz_convert(ET)
    rth = trades[(ny.time >= pd.Timestamp("09:30").time()) & (ny.time <= pd.Timestamp("16:00").time())]
    if rth.empty:
        return {"signed_flow": np.nan, "n_trades": 0, "rth_return": np.nan,
                "first2h_signed_flow": np.nan}
    rth_ny = rth.index.tz_convert(ET)
    first2h = rth[rth_ny.time <= pd.Timestamp("11:30").time()]
    return {
        "signed_flow": float(rth["signed"].sum()),
        "n_trades": int(len(rth)),
        "rth_return": float(rth["price"].iloc[-1] - rth["price"].iloc[0]),
        "first2h_signed_flow": float(first2h["signed"].sum()) if not first2h.empty else np.nan,
    }


def main():
    _self_test_minute_bar_construction()

    print("\nSTEP 1: 2020 daily profile + raw H_S signals (existing OHLCV-1m corpus)...", flush=True)
    minute_2020 = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31))
    profile_2020 = build_corrected_ohlc_profile(minute_2020)
    eff_2020_full, profile_2020 = build_signals(profile_2020)
    eff_2020 = eff_2020_full[eff_2020_full["date_only"] <= CALIBRATION_END].copy().reset_index(drop=True)
    print(f"  2020 raw MIN_GAP-spaced H_S signals: {len(eff_2020)}", flush=True)
    print(eff_2020[["date_only", "close"]].to_string(), flush=True)

    print("\nSTEP 2: 2026 daily profile + raw H_S signals (MBO reconstruction, fast extractor)...", flush=True)
    minute_2026, trades_2026_by_date = build_2026_daily_inputs()
    minute_seed = load_continuous_front_month(start=date(2025, 10, 1), end=date(2025, 12, 31))
    minute_combined = pd.concat([minute_seed, minute_2026]).sort_index()
    minute_combined = minute_combined[~minute_combined.index.duplicated(keep="first")]
    profile_2026 = build_corrected_ohlc_profile(minute_combined)
    eff_2026_full, profile_2026 = build_signals(profile_2026)
    eff_2026 = eff_2026_full[eff_2026_full["date_only"] >= date(2026, 1, 1)].copy().reset_index(drop=True)
    print(f"  2026 (Jan-May) raw MIN_GAP-spaced H_S signals: {len(eff_2026)}", flush=True)
    print(eff_2026[["date_only", "close"]].to_string(), flush=True)

    # Persist the daily profiles + raw-signal tables (incl. prior_val) so any
    # later, deeper follow-up (e.g. order-book depth AT the VAL level via
    # BookBuilder/QueuePromotionClassifier) can reuse them directly instead
    # of repeating the expensive 2026 MBO daily-bar reconstruction above.
    profile_2020.to_parquet("reports/_mbo_cache/hs_profile_2020.parquet")
    profile_2026.to_parquet("reports/_mbo_cache/hs_profile_2026.parquet")
    eff_2020.to_parquet("reports/_mbo_cache/hs_eff_2020.parquet")
    eff_2026.to_parquet("reports/_mbo_cache/hs_eff_2026.parquet")
    print("  saved profile_2020/2026 and eff_2020/2026 to reports/_mbo_cache/ for reuse", flush=True)

    print("\nSTEP 3: replay H_S's own unmodified entry/stop/trail/time-exit mechanics, unit size, on every raw signal...", flush=True)
    tdf_2020 = build_trades_with_path(eff_2020, profile_2020, size_fn=lambda b: 1.0)
    tdf_2026 = build_trades_with_path(eff_2026, profile_2026, size_fn=lambda b: 1.0)
    tdf_2020["period"] = "2020"
    tdf_2026["period"] = "2026"
    tdf = pd.concat([tdf_2020, tdf_2026], ignore_index=True)
    print(f"  total tradeable signals (unit size, mechanism unmodified): {len(tdf)}", flush=True)
    print(tdf[["period", "entry_date", "exit_date", "hold_days", "was_stopped", "gross_pts"]].to_string(), flush=True)

    print("\nSTEP 4: MBO order-flow features around each signal...", flush=True)
    all_files = {}
    for f in MBO_DIR.iterdir():
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if m:
            all_files[m.group(1)] = f

    profile_by_period = {"2020": profile_2020, "2026": profile_2026}
    rows = []
    for _, t in tdf.iterrows():
        period = t["period"]
        profile = profile_by_period[period]
        entry_row = int(t["entry_row"])
        entry_date = profile["date_only"].iloc[entry_row]
        trigger_date_str = str(entry_date)

        # trigger-day RTH flow (the breakdown close itself)
        if period == "2026":
            trigger_trades = trades_2026_by_date.get(trigger_date_str, pd.DataFrame())
        else:
            f = all_files.get(trigger_date_str)
            trigger_trades = mbo_day_trades(f) if f is not None else pd.DataFrame()
        trig_feat = rth_flow_features(trigger_trades)

        # next 3 sessions
        fwd_feats = []
        for offset in range(1, 4):
            j = entry_row + offset
            if j >= len(profile):
                fwd_feats.append(None)
                continue
            fwd_date_str = str(profile["date_only"].iloc[j])
            if period == "2026":
                fwd_trades = trades_2026_by_date.get(fwd_date_str, pd.DataFrame())
            else:
                f = all_files.get(fwd_date_str)
                fwd_trades = mbo_day_trades(f) if f is not None else pd.DataFrame()
            fwd_feats.append(rth_flow_features(fwd_trades))

        rows.append({
            "period": period, "entry_date": entry_date, "outcome_pts": t["gross_pts"],
            "outcome_win": t["gross_pts"] > 0, "was_stopped": t["was_stopped"], "hold_days": t["hold_days"],
            "trig_signed_flow": trig_feat["signed_flow"], "trig_rth_return": trig_feat["rth_return"],
            "trig_n_trades": trig_feat["n_trades"],
            "next1_signed_flow": fwd_feats[0]["signed_flow"] if fwd_feats[0] else np.nan,
            "next1_first2h_signed_flow": fwd_feats[0]["first2h_signed_flow"] if fwd_feats[0] else np.nan,
            "next1_rth_return": fwd_feats[0]["rth_return"] if fwd_feats[0] else np.nan,
            "next2_signed_flow": fwd_feats[1]["signed_flow"] if fwd_feats[1] else np.nan,
            "next3_signed_flow": fwd_feats[2]["signed_flow"] if fwd_feats[2] else np.nan,
        })
        print(f"  {trigger_date_str} ({period}) outcome={t['gross_pts']:+.2f}pt "
              f"trig_flow={trig_feat['signed_flow']:+.0f} "
              f"next1_flow={fwd_feats[0]['signed_flow'] if fwd_feats[0] else float('nan'):+.0f}", flush=True)

    out = pd.DataFrame(rows)
    out.to_csv("reports/_mbo_cache/hs_overlay_signals.csv", index=False)

    print("\n" + "=" * 90)
    print("Q1: breakdown-day RTH order flow vs. eventual outcome (sign match, mean diff)")
    print("=" * 90)
    out["breakdown_confirmed"] = (out["trig_signed_flow"] < 0) & (out["trig_rth_return"] < 0)  # aggressive selling AND price actually fell
    out["breakdown_absorbed"] = (out["trig_signed_flow"] < 0) & (out["trig_rth_return"] >= 0)  # aggressive selling but price didn't fall
    print(out[["period", "entry_date", "outcome_pts", "trig_signed_flow", "trig_rth_return",
               "breakdown_confirmed", "breakdown_absorbed"]].to_string())
    for label, mask in [("CONFIRMED (sell flow + price fell)", out["breakdown_confirmed"]),
                         ("ABSORBED (sell flow but price held/rose)", out["breakdown_absorbed"])]:
        sub = out[mask]["outcome_pts"].dropna().values
        if len(sub) >= 3:
            res = block_bootstrap_mean(sub, min(3, len(sub)))
            print(f"  {label}: n={len(sub)} mean_outcome_pts={sub.mean():+.2f} p={res.p_value:.3f} win_rate={np.mean(sub>0):.2f}")
        else:
            print(f"  {label}: n={len(sub)} (too few for any test)")

    print("\n" + "=" * 90)
    print("Q2: does next-session order flow already point toward the eventual outcome?")
    print("=" * 90)
    valid = out.dropna(subset=["next1_signed_flow", "outcome_pts"])
    # H_S is a SHORT-mechanism (breaks below VAL, reverts UP -- outcome_pts>0 means price rose back up,
    # a long-favorable resolution). So "next-session flow points the right way" = next1_signed_flow > 0
    # (aggressive buying) co-occurring with an eventual winning (outcome_pts>0) trade.
    valid["next1_points_right_way"] = np.sign(valid["next1_signed_flow"]) == np.sign(valid["outcome_pts"])
    valid["first2h_points_right_way"] = np.sign(valid["next1_first2h_signed_flow"]) == np.sign(valid["outcome_pts"])
    n = len(valid)
    hit_full = valid["next1_points_right_way"].mean() if n else float("nan")
    hit_2h = valid["first2h_points_right_way"].dropna()
    print(valid[["period", "entry_date", "outcome_pts", "next1_signed_flow", "next1_first2h_signed_flow",
                 "next1_points_right_way", "first2h_points_right_way"]].to_string())
    print(f"\nn={n}  next-session (full RTH) flow sign matches eventual outcome sign: "
          f"{int(valid['next1_points_right_way'].sum())}/{n} = {hit_full:.2f}  (chance = 0.50)")
    if len(hit_2h):
        print(f"n={len(hit_2h)}  first-2-hours-only flow sign matches eventual outcome sign: "
              f"{int(hit_2h.sum())}/{len(hit_2h)} = {hit_2h.mean():.2f}  (chance = 0.50)")

    print("\nDone. Full per-signal table saved to reports/_mbo_cache/hs_overlay_signals.csv")


if __name__ == "__main__":
    main()
