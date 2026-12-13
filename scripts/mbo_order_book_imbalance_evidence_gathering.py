"""MBO Microstructure Track -- Order-Book Depth IMBALANCE, a genuinely new
hypothesis family not yet tried anywhere in this track. Distinct from
everything already tested: Hypothesis Family #1 used TRADE FLOW (executed
volume), the H_S depth overlay used FILL-vs-CANCEL ratios at one specific
price level. This uses RESTING liquidity imbalance across the top of the
book -- a STATE variable, sampled at regular intervals, not an event.

OBI = (bid_depth - ask_depth) / (bid_depth + ask_depth), computed over the
TOP 5 resting price levels on each side (a standard, disclosed choice --
the full book is dominated by distant, less economically relevant resting
size; classic order-book-imbalance research, e.g. Cont/Kukanov/Stoikov
2014, uses near-touch depth, not the whole book).

Sampled every 5 minutes through the RTH session, both periods. A modest
subset (every ~3rd day) of the already-established 40-day-per-period
absorption-test sample is reused for continuity, disclosed explicitly as
a sampling choice for tractability -- full-book-state-over-time replay is
heavier than any trade-tape-only work this track has done so far.

Pre-registered, both directions stated with equal seriousness:
  BULLISH-PRESSURE account: OBI>0 (more resting bids than asks) reflects
    genuine buying interest building -> predicts price UP.
  WALL-ABOUT-TO-BREAK account: OBI>0 reflects a large passive bid wall
    that is itself the target of an eventual sweep (adverse selection --
    resting size attracts, not repels, aggressive flow) -> predicts price
    DOWN, or at least no reliable up-move.
Both reported regardless of which way the data points.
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
from engine.features.significance import block_bootstrap_mean, block_bootstrap_correlation

MBO_DIR = Path("data/mbo")
ET = "America/New_York"
TOP_N = 5
HORIZONS = {"5m": 1, "15m": 3, "30m": 6}


def top_n_depth(levels: dict, n: int, best_fn) -> int:
    """Sum of resting size over the best `n` price levels on one side.
    `best_fn` picks ascending (asks) or descending (bids) price order.
    `levels` values may be either plain ints (the self-test's own simplified
    mock) or real `engine.book_builder.PriceLevel` objects (own `.total_size`
    attribute) -- real usage caught this distinction the first time this ran
    against actual BookBuilder output, not covered by the original mock-only
    self-test; handled explicitly here rather than silently coercing."""
    prices = best_fn(levels.keys())[:n]
    total = 0
    for p in prices:
        v = levels[p]
        total += v.total_size if hasattr(v, "total_size") else v
    return total


def _self_test():
    """Synthetic book: bids at 100(50),99(30),98(20),97(10),96(5),95(1) --
    top-5 bid depth = 50+30+20+10+5 = 115 (96's own 1-lot excluded, 6th
    level). Asks at 101(20),102(10),103(5) -- top-5 ask depth = 35 (only
    3 levels exist). OBI = (115-35)/(115+35) = 80/150 = 0.5333."""
    bids = {100: 50, 99: 30, 98: 20, 97: 10, 96: 5, 95: 1}
    asks = {101: 20, 102: 10, 103: 5}
    bid_depth = top_n_depth(bids, TOP_N, lambda ks: sorted(ks, reverse=True))
    ask_depth = top_n_depth(asks, TOP_N, lambda ks: sorted(ks))
    assert bid_depth == 115, f"expected 115, got {bid_depth}"
    assert ask_depth == 35, f"expected 35, got {ask_depth}"
    obi = (bid_depth - ask_depth) / (bid_depth + ask_depth)
    assert abs(obi - 80 / 150) < 1e-9, f"expected {80/150}, got {obi}"
    print("Self-test passed (top-N depth aggregation and OBI formula correct on a synthetic boundary case).")


def replay_day_obi(path: Path) -> pd.DataFrame | None:
    vols = compute_trade_volume_by_instrument(str(path))
    if not vols:
        return None
    front = max(vols, key=vols.get)

    builder = BookBuilder(strict=False)
    rows = []
    current_minute = None
    last_price = None

    for event in iter_canonical_events(str(path)):
        builder.apply_event(event)
        book = builder.books.get(front)
        if book is None:
            continue
        for m in event.mutations:
            if m.instrument_id != front:
                continue
            if m.action == CanonicalAction.TRADE and m.price is not None:
                last_price = m.price
                ts = pd.Timestamp(m.ts_event, unit="ns", tz="UTC").tz_convert(ET)
                if not (pd.Timestamp("09:30").time() <= ts.time() <= pd.Timestamp("16:00").time()):
                    continue
                minute = ts.floor("min")
                if current_minute is None:
                    current_minute = minute
                elif minute >= current_minute + pd.Timedelta(minutes=5):
                    current_minute = minute.floor("5min")
                    bid_depth = top_n_depth(book.bids, TOP_N, lambda ks: sorted(ks, reverse=True))
                    ask_depth = top_n_depth(book.asks, TOP_N, lambda ks: sorted(ks))
                    if bid_depth + ask_depth > 0:
                        obi = (bid_depth - ask_depth) / (bid_depth + ask_depth)
                        rows.append({"ts": current_minute, "close": last_price,
                                     "bid_depth": bid_depth, "ask_depth": ask_depth, "obi": obi})
    if not rows:
        return None
    return pd.DataFrame(rows)


def main():
    _self_test()

    # 2026 files were found (this session, live) to take ~35x longer than 2020 files for a
    # FULL order-book replay (2020: ~2.5 min/file; 2026: ~90+ min/file) -- almost certainly
    # reflecting genuinely heavier message/mutation traffic in 2026. The original 13-day-per-
    # period plan is not tractable for 2026 at that rate; reduced to 2 days here, disclosed
    # explicitly, and 2020's own already-completed 13-day run is reused from disk rather than
    # repeated. This per-file cost asymmetry is itself a disclosed, real finding, not hidden.
    results_bins = {"2020": pd.read_csv("reports/_mbo_cache/obi_bins_2020.csv")}
    print(f"[2020] reusing already-completed run: {len(results_bins['2020'])} snapshots, "
          f"{results_bins['2020']['date'].nunique()} days", flush=True)

    for period, cache_path in [("2026", "reports/_mbo_cache/absorption_bins_2026.parquet")]:
        cached = pd.read_parquet(cache_path)
        all_dates = sorted(cached["date"].unique())
        sample_dates = all_dates[::3][:2]   # reduced from 14 -> 2 days, disclosed tractability cut
        print(f"\n[{period}] sampling {len(sample_dates)} of {len(all_dates)} available dates for OBI replay "
              f"(reduced sample -- 2026 files are far heavier to fully reconstruct)...", flush=True)

        all_files = {}
        for f in MBO_DIR.iterdir():
            m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
            if m:
                all_files[m.group(1)] = f

        all_bins = []
        for d in sample_dates:
            d_str = str(d)
            f = all_files.get(d_str)
            if f is None:
                print(f"  {d_str}: no MBO file, skip", flush=True)
                continue
            bins = replay_day_obi(f)
            if bins is None or len(bins) < 10:
                print(f"  {d_str}: insufficient OBI bins, skip", flush=True)
                continue
            bins["date"] = d_str
            all_bins.append(bins)
            print(f"  {d_str}: {len(bins)} OBI snapshots, mean OBI={bins['obi'].mean():+.3f}", flush=True)

        pooled = pd.concat(all_bins, ignore_index=True) if all_bins else pd.DataFrame()
        pooled.to_csv(f"reports/_mbo_cache/obi_bins_{period}.csv", index=False)
        results_bins[period] = pooled
        print(f"[{period}] pooled OBI snapshots: {len(pooled)}", flush=True)

    print("\n" + "=" * 90)
    print("OBI vs FORWARD RETURN")
    print("=" * 90)
    all_results = []
    for period, pooled in results_bins.items():
        if pooled.empty:
            continue
        rows = []
        for day, g in pooled.groupby("date"):
            g = g.reset_index(drop=True)
            n = len(g)
            for i in range(n):
                for h_label, h in HORIZONS.items():
                    j = i + h
                    if j >= n:
                        continue
                    fwd = g["close"].iloc[j] - g["close"].iloc[i]
                    rows.append({"horizon": h_label, "obi": g["obi"].iloc[i], "fwd": fwd})
        df = pd.DataFrame(rows)
        for h in HORIZONS:
            sub = df[df.horizon == h]
            if len(sub) < 10:
                continue
            corr = block_bootstrap_correlation(sub["obi"].tolist(), sub["fwd"].tolist(), 5)
            lo, hi = sub["obi"].quantile([1 / 3, 2 / 3])
            low_obi = sub[sub.obi <= lo]["fwd"].to_numpy()
            high_obi = sub[sub.obi >= hi]["fwd"].to_numpy()
            r_low = block_bootstrap_mean(low_obi.tolist(), 5) if len(low_obi) >= 8 else None
            r_high = block_bootstrap_mean(high_obi.tolist(), 5) if len(high_obi) >= 8 else None
            print(f"[{period}] {h}: n={len(sub)} corr(OBI,fwd)={corr.point_estimate:+.4f} p={corr.p_value:.3f} | "
                  f"LOW-OBI tercile mean={low_obi.mean():+.2f} "
                  f"{'p=' + f'{r_low.p_value:.3f}' if r_low else 'n/a'} | "
                  f"HIGH-OBI tercile mean={high_obi.mean():+.2f} "
                  f"{'p=' + f'{r_high.p_value:.3f}' if r_high else 'n/a'}", flush=True)
            all_results.append((period, h, len(sub), corr.point_estimate, corr.p_value,
                                 low_obi.mean(), high_obi.mean()))

    out = pd.DataFrame(all_results, columns=["period", "horizon", "n", "corr", "p", "low_obi_mean", "high_obi_mean"])
    out.to_csv("reports/_mbo_cache/obi_results.csv", index=False)
    print("\nDone.")


if __name__ == "__main__":
    main()
