"""D2N -- a genuinely MBO-native realistic transaction-cost estimate,
replacing the flat, already-existing 1.5-point round-turn assumption used
in `reports/MBO_D2N_2026_OOS_TEST.md` with a real order-book-derived one.

Owner directive (2026-09-24), deliverable 9: "every candidate that
survives initial statistical testing must eventually be evaluated with
realistic commissions, spread, slippage, entry delay, exit assumptions,
liquidity constraints, and position size... A gross microstructure edge
that disappears after realistic execution costs is not a deployable
edge." D2N (PROMISING/EXPLORATORY, `reports/D2N_CONSOLIDATED_EVIDENTIARY_
RECORD.md`) is the one candidate in this MBO track that has actually
survived initial testing -- this is the first genuinely MBO-native cost
estimate applied to it (or to anything in this track), rather than a
reused flat assumption.

Method: reconstruct the REAL order book (`BookBuilder`, forward-only,
`strict=False` for the same already-documented reason as every other
full-book replay this session) at each of D2N's own 36 real entry
moments (the ~10:00 ET bar's own close), then compute what a market BUY
order of a given size would ACTUALLY have cost to fill by walking the
real resting ASK-side depth -- the volume-weighted average fill price
minus the best bid (a conservative "cost from mid-ish reference" measure;
best-bid is used rather than a literal mid-price since it is the more
conservative, unambiguous reference this project's own book-builder work
already exposes directly). This captures BOTH the quoted spread AND any
additional walk-the-book cost for size beyond what sits at the inside.

D2N's own entry/exit rule is entirely unmodified -- this measures
execution cost only, does not change the signal.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.adapters.databento_pre import iter_canonical_events, compute_trade_volume_by_instrument
from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction

MBO_DIR = Path("data/mbo")
ET = "America/New_York"
SIZES = [1, 5, 10]   # contracts -- 1 matches this project's own standing "unit size" convention
POINT_VALUE_USD = 2.0


def walk_ask_side(asks: dict, size: int) -> float | None:
    """VWAP fill price for a market BUY of `size` contracts, walking
    resting ASK levels from lowest price up. Returns None if insufficient
    resting depth exists to fill the full size (a genuine liquidity-
    constraint finding, not silently ignored)."""
    remaining = size
    cost = 0.0
    for price in sorted(asks.keys()):
        avail = asks[price]
        take = min(remaining, avail)
        cost += take * price
        remaining -= take
        if remaining <= 0:
            break
    if remaining > 0:
        return None
    return cost / size


def _self_test():
    """Synthetic ask book: 100.00 x3, 100.25 x2, 100.50 x10.
    Walking size=1 -> VWAP=100.00. size=3 -> VWAP=100.00 (all at best).
    size=5 -> (3*100.00 + 2*100.25)/5 = 100.10. size=20 -> insufficient
    depth (only 15 resting) -> None."""
    asks = {100.00: 3, 100.25: 2, 100.50: 10}
    assert walk_ask_side(asks, 1) == 100.00
    assert walk_ask_side(asks, 3) == 100.00
    r5 = walk_ask_side(asks, 5)
    assert abs(r5 - 100.10) < 1e-9, f"expected 100.10, got {r5}"
    assert walk_ask_side(asks, 20) is None
    print("Self-test passed (ask-side book-walk VWAP-cost accounting correct on a synthetic boundary case).")


def entry_moment_book_state(path: Path, entry_bar_index: int = 29) -> dict | None:
    """Causal, forward-only replay from session start up to (and including)
    the entry bar's own close -- stops as soon as that bar's own final
    trade is seen, so this is materially faster than a full-day replay."""
    vols = compute_trade_volume_by_instrument(str(path))
    if not vols:
        return None
    front = max(vols, key=vols.get)

    builder = BookBuilder(strict=False)
    bar_count = 0
    current_minute = None
    result = None

    for event in iter_canonical_events(str(path)):
        builder.apply_event(event)
        book = builder.books.get(front)
        if book is None:
            continue
        for m in event.mutations:
            if m.instrument_id != front or m.action != CanonicalAction.TRADE or m.price is None:
                continue
            ts = pd.Timestamp(m.ts_event, unit="ns", tz="UTC").tz_convert(ET)
            if ts.time() < pd.Timestamp("09:30").time():
                continue
            minute = ts.floor("min")
            if current_minute is None:
                current_minute = minute
            elif minute != current_minute:
                bar_count += 1
                current_minute = minute
                if bar_count == entry_bar_index:
                    best_bid = book.best_bid()
                    best_ask = book.best_ask()
                    asks_snapshot = {px: lvl.total_size for px, lvl in book.asks.items()}
                    fills = {sz: walk_ask_side(asks_snapshot, sz) for sz in SIZES}
                    result = {
                        "best_bid": best_bid, "best_ask": best_ask,
                        "spread": (best_ask - best_bid) if (best_bid and best_ask) else None,
                        "last_trade_price": m.price,
                        **{f"vwap_fill_{sz}": fills[sz] for sz in SIZES},
                    }
                    return result
    return result


def main():
    _self_test()

    d2n = pd.read_csv("reports/_mbo_cache/d2n_2020_2026_oos_test.csv", parse_dates=["breakdown_date", "entry_date"])
    print(f"Loaded {len(d2n)} D2N signals.", flush=True)

    all_files = {}
    for f in MBO_DIR.iterdir():
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if m:
            all_files[m.group(1)] = f

    rows = []
    for _, r in d2n.iterrows():
        entry_str = r["entry_date"].strftime("%Y-%m-%d")
        f = all_files.get(entry_str)
        if f is None:
            print(f"  {entry_str}: no MBO file, skip", flush=True)
            continue
        state = entry_moment_book_state(f)
        if state is None or state.get("best_bid") is None or state.get("best_ask") is None:
            print(f"  {entry_str}: no usable book state at entry, skip", flush=True)
            continue
        state["entry_date"] = entry_str
        state["period"] = "2020" if entry_str.startswith("2020") else "2026"
        state["gross_pts"] = r["gross_pts"]
        rows.append(state)
        print(f"  {entry_str} ({state['period']}) bid={state['best_bid']:.2f} ask={state['best_ask']:.2f} "
              f"spread={state['spread']:.3f} vwap_fill_1={state['vwap_fill_1']}", flush=True)

    out = pd.DataFrame(rows)
    out.to_csv("reports/_mbo_cache/d2n_realistic_cost.csv", index=False)
    print(f"\nn with usable book state: {len(out)} of {len(d2n)}", flush=True)

    print("\n" + "=" * 90)
    print("REALISTIC MBO-DERIVED COST vs. THE ALREADY-USED FLAT 1.5pt ASSUMPTION")
    print("=" * 90)
    FLAT_ASSUMPTION = 1.5
    for sz in SIZES:
        col = f"vwap_fill_{sz}"
        # slippage = (VWAP fill price for a BUY) - best_bid, a conservative
        # "cost above the passive/bid-side reference" measure that captures
        # both the quoted spread and any walk-the-book cost for this size.
        slip = out[col] - out["best_bid"]
        slip = slip.dropna()
        print(f"\nSize={sz} contract(s): n={len(slip)} (of {len(out)}; NaN = insufficient resting depth to fill)")
        if len(slip):
            print(f"  mean slippage: {slip.mean():+.4f}pt  median: {slip.median():+.4f}pt  "
                  f"max: {slip.max():+.4f}pt  min: {slip.min():+.4f}pt")
            print(f"  vs. flat assumption ({FLAT_ASSUMPTION}pt): "
                  f"{'REALISTIC COST IS LARGER' if slip.mean() > FLAT_ASSUMPTION else 'realistic cost is smaller'}")

    print(f"\nSpread alone (best_ask - best_bid): mean={out['spread'].mean():+.4f}pt  "
          f"median={out['spread'].median():+.4f}pt  max={out['spread'].max():+.4f}pt")

    # apply the size=1 realistic cost to D2N's own gross outcome, both periods
    out["realistic_slip_1"] = out["vwap_fill_1"] - out["best_bid"]
    out["net_realistic"] = out["gross_pts"] - out["realistic_slip_1"]
    print("\n" + "=" * 90)
    print("D2N NET-OF-REALISTIC-COST OUTCOME (1 contract), by period")
    print("=" * 90)
    for period, sub in [("2020", out[out.period == "2020"]), ("2026", out[out.period == "2026"]), ("combined", out)]:
        sub = sub.dropna(subset=["net_realistic"])
        if len(sub) == 0:
            continue
        print(f"{period}: n={len(sub)} mean_gross={sub['gross_pts'].mean():+.1f} "
              f"mean_realistic_slip={sub['realistic_slip_1'].mean():+.3f} "
              f"mean_net_realistic={sub['net_realistic'].mean():+.1f} "
              f"(vs. flat-1.5pt net would be {sub['gross_pts'].mean()-FLAT_ASSUMPTION:+.1f})")

    print("\nDone. Full per-signal table saved to reports/_mbo_cache/d2n_realistic_cost.csv")


if __name__ == "__main__":
    main()
