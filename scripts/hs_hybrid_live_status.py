"""Replay the H_S calibrated-hybrid live engine over all available completed MNQ trading days and print
the CURRENT state: open positions with their live stop levels, today's action list, and whether the
latest bar generated an entry.  Live use: append the newest completed day's minute bars to the corpus,
run this, and place/adjust the orders it lists at that day's close.  Decision layer only -- no costs,
no order routing.  Usage: python scripts/hs_hybrid_live_status.py [--base-contracts N]"""
import argparse, sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.corpus import load_continuous_front_month
from engine.live_hs_hybrid import HSHybridEngine, minute_to_daily_rows, contracts_for


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--base-contracts", type=int, default=10)
    a = ap.parse_args()
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2035, 12, 31))
    rows = minute_to_daily_rows(minute)
    eng = HSHybridEngine(first_trade_date=None)
    last_actions = []
    for r in rows:
        last_actions = eng.on_daily_bar(r)
    print(f"Data through {rows[-1].date} ({len(rows)} completed trading days)")
    print(f"Actions at the last completed close ({rows[-1].date}):")
    for x in last_actions or []:
        extra = f" size_mult={x.size_mult:.3f} -> {contracts_for(x.size_mult, a.base_contracts)} contracts" if x.kind == "ENTER" else ""
        print(f"  {x.kind:11s} price={x.price:,.2f}" + (f" stop={x.stop:,.2f}" if x.stop is not None else "") + (f" [{x.reason}]" if x.reason else "") + extra)
    if not last_actions: print("  (none)")
    print(f"Open positions: {len(eng.positions)}")
    for p in eng.positions:
        print(f"  entered {p.entry_date} @ {p.entry_close:,.2f}  stop {p.stop:,.2f}  armed={p.armed}  days_held={len(eng.closes)-1-p.entry_idx}")


if __name__ == "__main__":
    main()
