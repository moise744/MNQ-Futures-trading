"""Does real MBO order-flow TOXICITY in the 30 minutes immediately before
D2N's own entry (09:30-09:59 ET, before the ~10:00 ET entry bar) discriminate
D2N's own eventual winning trades from losing ones?

Motivation: D2N (`reports/MBO_D2N_2026_OOS_TEST.md`, PROMISING/EXPLORATORY,
robustness-swept RESEARCH_RULES.md v22.458) is a pure OHLC rule -- it has never
been combined with real order-flow information. This is a genuinely new
combination of two things already built this session (D2N's own real
signal population, from `reports/_mbo_cache/d2n_2020_2026_oos_test.csv`;
real aggressor-signed order-flow measurement, from the already-verified
`extract_signed_trade_tape`) that has not yet been tried anywhere in this
project. D2N's own entry/exit rule is entirely unmodified -- this only
asks whether pre-entry order flow, measured on the entry day itself
before the trade is placed (fully causal -- a live trader could observe
this and decide whether to skip a given day's D2N signal), discriminates
outcome.

Toxicity, VPIN-style: |sum(signed_flow)| / sum(|trade size|) over the
09:30-09:59 ET window of the entry day -- a magnitude measure of how
one-sided pre-entry flow was, independent of direction. Also tracked
separately: the SIGNED net flow itself (buy- vs sell-leaning).

Pre-registered, both directions stated with equal seriousness before any
result is seen:
  HIGH toxicity = INFORMED/GENUINE-MOVE account: strong one-sided flow
    right before entry reflects real, still-unfolding information --
    D2N's own long/reversal bet is LESS likely to work against it ->
    HIGH toxicity predicts WORSE D2N outcomes.
  HIGH toxicity = CLIMACTIC/EXHAUSTION account: a strong one-sided burst
    right before the open reflects capitulation, favoring the exhaustion
    D2N's own reversal thesis depends on -> HIGH toxicity predicts BETTER
    D2N outcomes.
Both reported regardless of which way the data points.

Disclosed small-n limitation, same as every other test in this track:
n is the same ~23 (2020) + ~13 (2026) = ~36 D2N signals already on record
-- reported honestly, BLOCKED/NULL are valid outcomes.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.adapters.databento_pre import extract_signed_trade_tape, compute_trade_volume_by_instrument
from engine.features.significance import block_bootstrap_mean, block_bootstrap_correlation

MBO_DIR = Path("data/mbo")
ET = "America/New_York"


# ---------------------------------------------------------------------------
# Self-test on a hand-built synthetic sequence before trusting this on real
# data: 4 trades in the 09:30-09:59 window -- sizes/signs (+5, -3, +2, -8),
# net signed = 5-3+2-8 = -4, total |size| = 5+3+2+8 = 18,
# toxicity = |−4|/18 = 0.2222. A 5th trade at 10:05 (outside the window)
# must NOT be counted.
# ---------------------------------------------------------------------------
def _self_test():
    rows = [
        (pd.Timestamp("2024-01-02 09:35", tz=ET), 5, 5),
        (pd.Timestamp("2024-01-02 09:40", tz=ET), 3, -3),
        (pd.Timestamp("2024-01-02 09:50", tz=ET), 2, 2),
        (pd.Timestamp("2024-01-02 09:58", tz=ET), 8, -8),
        (pd.Timestamp("2024-01-02 10:05", tz=ET), 100, 100),  # outside window, must be excluded
    ]
    df = pd.DataFrame(rows, columns=["ts", "size", "signed"]).set_index("ts")
    window = df.between_time("09:30", "09:59")
    assert len(window) == 4, f"expected 4 trades in window, got {len(window)}"
    net_signed = window["signed"].sum()
    total_abs = window["size"].sum()
    toxicity = abs(net_signed) / total_abs if total_abs > 0 else float("nan")
    assert net_signed == -4, f"expected net_signed=-4, got {net_signed}"
    assert total_abs == 18, f"expected total_abs=18, got {total_abs}"
    assert abs(toxicity - 4 / 18) < 1e-9, f"expected {4/18}, got {toxicity}"
    print("Self-test passed (pre-entry toxicity/net-flow window accounting correct, 10:05 trade correctly excluded).")


def compute_preentry_features(path: Path) -> dict | None:
    vols = compute_trade_volume_by_instrument(str(path))
    if not vols:
        return None
    front = max(vols, key=vols.get)
    rows = extract_signed_trade_tape(str(path), instrument_ids={front})
    if not rows:
        return None
    df = pd.DataFrame(rows, columns=["ts", "iid", "price", "size", "signed"])
    df["ts"] = pd.to_datetime(df["ts"], utc=True).dt.tz_convert(ET)
    df = df.set_index("ts").sort_index()
    window = df.between_time("09:30", "09:59")
    if window.empty:
        return None
    net_signed = float(window["signed"].sum())
    total_abs = float(window["size"].sum())
    toxicity = abs(net_signed) / total_abs if total_abs > 0 else np.nan
    return {"toxicity": toxicity, "net_signed_flow": net_signed, "n_trades": len(window), "total_volume": total_abs}


def main():
    _self_test()

    d2n = pd.read_csv("reports/_mbo_cache/d2n_2020_2026_oos_test.csv", parse_dates=["breakdown_date", "entry_date"])
    print(f"Loaded {len(d2n)} D2N signals (both periods).", flush=True)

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
        feat = compute_preentry_features(f)
        if feat is None:
            print(f"  {entry_str}: no pre-entry-window trades, skip", flush=True)
            continue
        feat["entry_date"] = entry_str
        feat["gross_pts"] = r["gross_pts"]
        feat["period"] = "2020" if entry_str.startswith("2020") else "2026"
        rows.append(feat)
        print(f"  {entry_str} ({feat['period']}) toxicity={feat['toxicity']:.3f} "
              f"net_flow={feat['net_signed_flow']:+.0f} outcome={feat['gross_pts']:+.1f}pt", flush=True)

    out = pd.DataFrame(rows)
    out.to_csv("reports/_mbo_cache/d2n_preentry_toxicity.csv", index=False)
    print(f"\nn with usable pre-entry features: {len(out)} of {len(d2n)}", flush=True)

    print("\n" + "=" * 90)
    print("Q1: toxicity MAGNITUDE (|net flow|/total volume) vs outcome")
    print("=" * 90)
    tox = out.dropna(subset=["toxicity", "gross_pts"])
    print(tox[["period", "entry_date", "toxicity", "net_signed_flow", "gross_pts"]].to_string())
    lo, hi = tox["toxicity"].quantile([1 / 3, 2 / 3])
    low_tox = tox[tox["toxicity"] <= lo]
    high_tox = tox[tox["toxicity"] >= hi]
    for label, sub in [("LOW toxicity tercile", low_tox), ("HIGH toxicity tercile", high_tox)]:
        v = sub["gross_pts"].to_numpy()
        if len(v) >= 3:
            res = block_bootstrap_mean(v.tolist(), min(3, len(v)))
            print(f"  {label}: n={len(v)} mean={v.mean():+.1f}pt win={100*np.mean(v>0):.0f}% p={res.p_value:.3f}")
        else:
            print(f"  {label}: n={len(v)} (too few for a test)")
    if len(tox) >= 4:
        res_corr = block_bootstrap_correlation(tox["toxicity"].tolist(), tox["gross_pts"].tolist(), 3)
        print(f"\n  toxicity vs outcome, block-bootstrap correlation (n={len(tox)}): "
              f"r={res_corr.point_estimate:+.3f} p={res_corr.p_value:.3f}")

    print("\n" + "=" * 90)
    print("Q2: SIGNED pre-entry flow direction vs outcome (does net buying/selling before entry matter)")
    print("=" * 90)
    net_buy = tox[tox["net_signed_flow"] > 0]
    net_sell = tox[tox["net_signed_flow"] < 0]
    for label, sub in [("NET BUYING pre-entry", net_buy), ("NET SELLING pre-entry", net_sell)]:
        v = sub["gross_pts"].to_numpy()
        if len(v) >= 3:
            res = block_bootstrap_mean(v.tolist(), min(3, len(v)))
            print(f"  {label}: n={len(v)} mean={v.mean():+.1f}pt win={100*np.mean(v>0):.0f}% p={res.p_value:.3f}")
        else:
            print(f"  {label}: n={len(v)} (too few for a test)")

    print("\nDone.")


if __name__ == "__main__":
    main()
