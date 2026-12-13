"""Discovery-phase evidence-gathering: SESSION-WINDOWED MBO order-flow
imbalance -- does order flow specifically during the FIRST HOUR of the
cash session (09:30-10:30 ET, when informed positioning is often
concentrated -- the same "information digestion" window already grounding
this session's TORB and half-hour-momentum candidates) predict the REST
of that same day's return better than the already-tested full-day OFI
(`MBO_ORDER_FLOW_IMBALANCE_EVIDENCE_GATHERING.md`, comprehensively null
for both single-day and accumulated 5-day full-session OFI)?

Genuinely multi-timeframe in spirit (0.16, owner-directed): the signal is
built from a narrow early-session MBO window; the target is the REMAINDER
of that same day (intraday OHLCV), a different timeframe/data source than
the signal itself. Reuses the verified extraction + corrected side-mapping
from `mbo_order_flow_imbalance_evidence_gathering.py` exactly, adding only
a time-of-day filter on the trade tape.

Mechanism (0.6): if early-session order flow reflects genuine overnight-
information digestion (the same story already used for Gao/Han/Li/Zhou's
half-hour momentum and TORB, both null on OHLCV alone), the underlying
MBO-level flow -- a more direct measure than price action -- might carry
signal even where the OHLCV-only versions didn't. Tested directly, not
assumed. Named loser: same as the full-day OFI candidate.

Data: MNQ MBO, 2020 (full year, all available days) + MNQ 1-minute OHLCV
for the intraday target. Discovery/falsification only per RESEARCH_RULES.md 0.8.
Not a pre-registered hypothesis test. Block-bootstrap significance. No
decision rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, datetime, time, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import databento as db
import databento_dbn as dbn
import numpy as np
import pandas as pd

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
_PRICE_SCALE = 1e9
_UNDEF_PRICE = 9223372036854775807
_UNDEF_SIZE = 4294967295
_SIDE_MAP = {dbn.Side.BID: "BID", dbn.Side.ASK: "ASK", dbn.Side.NONE: "NONE"}
NY_TZ = ZoneInfo("America/New_York")
WINDOW_START = time(9, 30)
WINDOW_END = time(10, 30)
CASH_CLOSE = time(16, 0)


def dominant_outright_instrument(path: Path) -> int:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    return max(outright_volumes, key=outright_volumes.get)


def windowed_ofi_for_day(path: Path) -> dict:
    """First-hour (09:30-10:30 ET) OFI using the empirically-verified side mapping (BID=buy,
    ASK=sell, per `mbo_order_flow_imbalance_evidence_gathering.py`'s own boundary-case correction)."""
    dominant = dominant_outright_instrument(path)
    store = db.DBNStore.from_file(str(path))
    buy_vol = sell_vol = n_trades = 0
    for rec in store:
        if not isinstance(rec, dbn.MBOMsg):
            continue
        if rec.action != dbn.Action.TRADE or rec.size == _UNDEF_SIZE or rec.price == _UNDEF_PRICE:
            continue
        if rec.instrument_id != dominant:
            continue
        ts_ny = datetime.fromtimestamp(rec.ts_event / 1e9, tz=timezone.utc).astimezone(NY_TZ)
        if not (WINDOW_START <= ts_ny.time() < WINDOW_END):
            continue
        side = _SIDE_MAP.get(rec.side, "UNKNOWN")
        n_trades += 1
        if side == "BID":
            buy_vol += rec.size
        elif side == "ASK":
            sell_vol += rec.size
    total = buy_vol + sell_vol
    ofi = (buy_vol - sell_vol) / total if total > 0 else np.nan
    return {"n_trades": n_trades, "buy_vol": buy_vol, "sell_vol": sell_vol, "ofi": ofi}


def main():
    all_files = sorted(DATA_DIR.glob("glbx-mdp3-mnq-mbo-2020-*.dbn.zst"))
    print(f"{len(all_files)} total 2020 MBO daily files available")
    file_dates = {}
    for f in all_files:
        d_str = f.stem.split("mbo-")[1].replace(".dbn", "")
        file_dates[date.fromisoformat(d_str)] = f

    print("\n=== Boundary check: first-hour OFI on the same verification day used before ===")
    result = windowed_ofi_for_day(file_dates[date(2020, 1, 2)])
    print(f"  2020-01-02: {result}")
    assert result["n_trades"] > 0, "No trades in the first-hour window -- extraction broken"
    assert -1.0 <= result["ofi"] <= 1.0, "OFI outside valid range"
    print("  Boundary check passed.\n")

    print("=== Full 2020 run: first-hour OFI for every available day ===")
    rows = []
    dates_sorted = sorted(file_dates.keys())
    for i, d in enumerate(dates_sorted):
        try:
            r = windowed_ofi_for_day(file_dates[d])
            r["date"] = d
            rows.append(r)
        except Exception as e:
            print(f"  {d}: ERROR ({e}), skipped")
        if (i + 1) % 30 == 0:
            print(f"  ...processed {i+1}/{len(dates_sorted)}")

    ofi_days = pd.DataFrame(rows).dropna(subset=["ofi"])
    print(f"\n  {len(ofi_days)} days with valid first-hour OFI")
    print(f"  OFI distribution: mean={ofi_days['ofi'].mean():+.4f}, std={ofi_days['ofi'].std():.4f}")

    print("\nLoading MNQ 1-minute OHLCV for intraday targets...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31))
    ny_index = minute.index.tz_convert("America/New_York")
    frame = pd.DataFrame({"close": minute["close"].to_numpy(), "ny_time": ny_index.time,
                          "ny_date": ny_index.date}, index=minute.index)

    targets = []
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= WINDOW_START) & (day_df["ny_time"] <= CASH_CLOSE)]
        window_end_bars = session[session["ny_time"] <= WINDOW_END]
        if len(window_end_bars) == 0 or len(session) == 0:
            continue
        p_1030 = window_end_bars["close"].iloc[-1]
        p_close = session["close"].iloc[-1]
        targets.append({"date": ny_date, "rest_of_day_ret": p_close - p_1030})
    targets_df = pd.DataFrame(targets)

    panel = ofi_days.merge(targets_df, on="date", how="inner").sort_values("date").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    print("\n=== Check 1: first-hour OFI predicting the REST OF THAT SAME DAY's return "
          "(10:30-16:00 ET) -- genuinely multi-timeframe (MBO signal -> intraday OHLCV target) ===")
    res1 = block_bootstrap_correlation(panel["ofi"].tolist(), panel["rest_of_day_ret"].tolist(), block_size=1,
                                        n_bootstrap=5000, seed=0)
    print(f"  n={len(panel)}, r={res1.point_estimate:+.4f}, p={res1.p_value:.4f}, "
          f"CI=[{res1.ci_low:+.4f},{res1.ci_high:+.4f}]")

    print("\n=== Check 2: extreme first-hour-OFI days only (top decile), rest-of-day return vs. baseline ===")
    threshold = panel["ofi"].quantile(0.90)
    extreme = panel[panel["ofi"] >= threshold]
    res2 = block_bootstrap_mean(extreme["rest_of_day_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    baseline = panel["rest_of_day_ret"].mean()
    print(f"  n={len(extreme)}, mean={res2.point_estimate:+.2f} (baseline={baseline:+.2f}), p={res2.p_value:.4f}")

    print("\n=== Check 3: economic significance -- trading rule (sign(ofi) trades rest_of_day_ret) ===")
    side = np.sign(panel["ofi"])
    pnl = (side * panel["rest_of_day_ret"]).to_numpy()
    res3 = block_bootstrap_mean(list(pnl[side != 0]), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  n={res3.n_observations}, mean P&L={res3.point_estimate:+.2f}pt, p={res3.p_value:.4f}")

    print("\nDiscovery-phase, MBO 2020-only (falsification, never calibration, per RESEARCH_RULES.md 0.8). "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
