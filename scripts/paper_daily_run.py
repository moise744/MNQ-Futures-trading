"""Daily paper-trading runner for the MNQ book: calls the real-time decision functions (D2N, MDEHV1, H_S hybrid) on completed RTH days and appends SIGNAL rows
to the append-only ledger. (MNQ_CAA1 filtered is wired via the engine's causal functions evaluated over the loaded minute history; entry is intraday at the flagged bar, so the ledger note carries the bar time.)

Live use: put the newest completed day's 1-minute bars in the data (either extend the Databento corpus or pass --bars-csv with columns
timestamp(UTC), open, high, low, close, volume), then run:   python scripts/paper_daily_run.py [--bars-csv F] [--ledger reports/paper_ledger.csv]
Replay/validation on existing data:   python scripts/paper_daily_run.py --replay-days 40 --dry-run
Decision layer only: no orders, no fills, no costs beyond the 1.5pt convention. Not a deployment decision."""
import argparse
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import pandas as pd

from engine import paper_ledger as PL
from engine.live_d2n import d2n_signal
from engine.live_hs_hybrid import HSHybridEngine, minute_to_daily_rows, contracts_for
from engine.live_mdehv1 import MDEHV1Engine


def load_minute(bars_csv):
    if bars_csv:
        d = pd.read_csv(bars_csv, parse_dates=["timestamp"]).set_index("timestamp").sort_index()
        d.index = d.index.tz_localize("UTC") if d.index.tz is None else d.index.tz_convert("UTC")
        return d[["open", "high", "low", "close", "volume"]]
    from engine.corpus import load_continuous_front_month
    return load_continuous_front_month(start=date(2020, 1, 1), end=date(2035, 12, 31))


def decisions(minute):
    """Return {day: [(strategy, direction, note)]} for every completed RTH day (single pass)."""
    from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
    from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes
    from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import build_daily_volume
    from hs_regenerate_monthly_performance import build_corrected_ohlc_profile
    from hs_combined_design_audit import build_signals
    out = {}
    # D2N
    _, prof = build_signals(build_corrected_ohlc_profile(minute))
    for _, r in prof.dropna(subset=["prior_val"]).iterrows():
        if d2n_signal(float(r["close"]), float(r["high"]), float(r["low"]), float(r["prior_val"])):
            out.setdefault(r["date_only"], []).append(("D2N", "LONG", "enter next RTH session at the 10:00 ET bar close; exit last RTH close; no stop"))
    # MDEHV1 (causal)
    rth = to_rth(minute)
    close = build_daily_closes(rth)
    vol = build_daily_volume(rth).reindex(close.index)
    eng = MDEHV1Engine()
    for ts in close.index:
        s = eng.on_daily_bar(ts, close[ts], vol[ts])
        if s is not None:
            out.setdefault(ts.date(), []).append(("MDEHV1", "LONG" if s.direction > 0 else "SHORT", "fade 3-day move at RTH close; exit close of the 3rd following session; no stop; z=%.2f volz=%.2f" % (s.z, s.vol_z)))
    # H_S hybrid
    hs = HSHybridEngine(first_trade_date=None)
    for r in minute_to_daily_rows(minute):
        for a in hs.on_daily_bar(r) or []:
            if a.kind == "ENTER":
                out.setdefault(r.date, []).append(("H_S", "LONG", "enter at close %.2f stop %.2f size_mult %.3f (%d contracts at base 10)" % (a.price, a.stop, a.size_mult, contracts_for(a.size_mult, 10))))
    # NDC2 (MARGINAL, paper-only, v22.491): big-range down day -> next-session long 10:00 close -> RTH close
    from engine.live_ndc2 import ndc2_signal
    dd = rth.groupby(rth.index.date).agg(c=("close", "last"), h=("high", "max"), l=("low", "min"))
    cl_, rg_ = dd["c"].tolist(), (dd["h"] - dd["l"]).tolist()
    for i, dte in enumerate(dd.index):
        if ndc2_signal(cl_[:i + 1], rg_[:i + 1]):
            out.setdefault(dte, []).append(("NDC2", "LONG", "PAPER-ONLY (marginal): enter next RTH session at the 10:00 ET bar close; exit last RTH close; no stop"))
    # MNQ_CAA1 (LOW-overnight-range filtered) -- engine causal functions, parity-checked v22.485 (459/459 timestamps+directions)
    from engine.live_signals import find_absorption_tests_causal, mnq_caa1_causal_orange_threshold, mnq_caa1_causal_vol_threshold
    from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
    r2 = rth.copy(); r2["trade_date"] = r2.index.date
    hi = r2.groupby("trade_date").high.max(); lo = r2.groupby("trade_date").low.min(); ds = sorted(hi.index)
    ph = {ds[i]: hi[ds[i - 1]] for i in range(1, len(ds))}; pl = {ds[i]: lo[ds[i - 1]] for i in range(1, len(ds))}
    r2["prior_day_high"] = r2.trade_date.map(ph); r2["prior_day_low"] = r2.trade_date.map(pl)
    r2["vol_ratio"] = r2.volume / r2.volume.rolling(20 * 390, min_periods=390).mean().shift(1)
    ev = find_absorption_tests_causal(r2, mnq_caa1_causal_vol_threshold(r2["vol_ratio"]))
    o = build_daily_overnight_range(minute, r2); o["a"] = o.overnight_range.shift(1).rolling(20).mean()
    dr = o.overnight_range / o.a; ot = mnq_caa1_causal_orange_threshold(dr)
    ev["t"] = pd.to_datetime(ev.trade_date); ev["r"] = ev.t.map(dr); ev["c"] = ev.t.map(ot)
    ev = ev[(ev.test_dir != 0) & ev.r.notna() & ev.c.notna() & (ev.r <= ev.c)]
    for ts, r in ev.iterrows():
        out.setdefault(r["trade_date"], []).append(("CAA1", "LONG" if r["test_dir"] > 0 else "SHORT", "signal at %s ET bar close %.2f; LIMIT %s %.2f (1 tick better), cancel if unfilled after 1 min; exit 15 min after fill; no stop (rule card v23.50)" % (ts.tz_convert("America/New_York").strftime("%H:%M"), r["close"], "BUY" if r["test_dir"] > 0 else "SELL", r["close"] - 0.25 if r["test_dir"] > 0 else r["close"] + 0.25)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bars-csv")
    ap.add_argument("--ledger", default=str(ROOT / "reports" / "paper_ledger.csv"))
    ap.add_argument("--replay-days", type=int, default=1, help="evaluate the last N completed days (1 = live use)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    minute = load_minute(a.bars_csv)
    dec = decisions(minute)
    days = sorted({d.date() if hasattr(d, "date") and not isinstance(d, date) else d for d in minute.tz_convert("America/New_York").index.date})
    window = days[-a.replay_days:]
    print("Data through %s; evaluating %d completed day(s): %s .. %s" % (days[-1], len(window), window[0], window[-1]))
    n = 0
    for d in window:
        for strat, direction, note in dec.get(d, []):
            n += 1
            print("  %s  %-7s %-5s %s" % (d, strat, direction, note))
            if not a.dry_run:
                try:
                    sd = str(d) + (" " + note.split(" at ")[1][:5] if strat == "CAA1" else "")   # CAA1 can fire several times a day; time keeps the ledger key unique
                    PL.append(a.ledger, kind="SIGNAL", strategy=strat, signal_date=sd, planned_entry_date="next RTH session", direction=direction, contracts=1,
                              note=note + ("  [replay]" if a.replay_days > 1 else ""))
                except ValueError as e:
                    print("     skipped:", e)
    print("signals in window: %d%s" % (n, "  (dry run, nothing written)" if a.dry_run else ""))


if __name__ == "__main__":
    main()
