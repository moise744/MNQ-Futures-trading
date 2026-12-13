"""D2N -- trade-level MAE/MFE analysis, the one remaining disclosed gap
flagged in `reports/MBO_D2N_2026_OOS_TEST.md` before any formal-
registration case for this candidate could be considered (RESEARCH_RULES.md
Part I Sec 15: "move beyond average returns... this is the concrete data
a genuine stop and exit methodology must be derived from").

D2N holds for a single RTH session only (enter ~10:00 ET, flat at that
same session's own close) -- MAE/MFE here means the running adverse/
favorable excursion, in real per-minute high/low terms, from the entry
bar through the session's own close. LONG-only (D2N is always long).

D2N's own entry/exit rule is entirely unmodified -- this is descriptive
trade-level diagnostics on the already-frozen, unregistered candidate,
not a new hypothesis and not a stop-design proposal.
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.adapters.databento_pre import extract_signed_trade_tape, compute_trade_volume_by_instrument
from scripts.hs_daytrading_family import rth_days
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END

MBO_DIR = Path("data/mbo")
ET = "America/New_York"
ENTRY_BAR = 29   # ~10:00 ET, D2N's own original frozen entry bar


def _self_test():
    """Synthetic session: entry at bar index 2 (price=100). Subsequent
    bars' own high/low: bar3 (105,98), bar4 (110,95), bar5 (108,103).
    MFE = max(105,110,108) - 100 = 10. MAE = 100 - min(98,95,103) = 5."""
    highs = [100, 100, 100, 105, 110, 108]
    lows = [100, 100, 100, 98, 95, 103]
    entry_bar = 2
    entry_price = 100.0
    fwd_high = max(highs[entry_bar + 1:])
    fwd_low = min(lows[entry_bar + 1:])
    mfe = fwd_high - entry_price
    mae = entry_price - fwd_low
    assert mfe == 10, f"expected MFE=10, got {mfe}"
    assert mae == 5, f"expected MAE=5, got {mae}"
    print("Self-test passed (MAE/MFE running-excursion accounting correct on a synthetic boundary case).")


def mbo_minute_bars(path: Path) -> pd.DataFrame | None:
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
    rth = df.between_time("09:30", "16:00")
    if rth.empty:
        return None
    g = rth.groupby(pd.Grouper(freq="1min"))
    bars = pd.DataFrame({"high": g["price"].max(), "low": g["price"].min(), "close": g["price"].last()}).dropna()
    return bars


def main():
    _self_test()

    d2n = pd.read_csv("reports/_mbo_cache/d2n_2020_2026_oos_test.csv", parse_dates=["breakdown_date", "entry_date"])
    print(f"Loaded {len(d2n)} D2N signals.", flush=True)

    print("Loading 2020 RTH minute bars (OHLCV, real high/low)...", flush=True)
    minute_2020 = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    days_2020 = rth_days(minute_2020)

    all_files = {}
    for f in MBO_DIR.iterdir():
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if m:
            all_files[m.group(1)] = f

    rows = []
    for _, r in d2n.iterrows():
        entry_date = r["entry_date"].date()
        entry_str = entry_date.strftime("%Y-%m-%d")
        period = "2020" if entry_str.startswith("2020") else "2026"
        if period == "2020":
            g = days_2020.get(entry_date)
            if g is None or len(g) <= ENTRY_BAR + 1:
                print(f"  {entry_str}: insufficient 2020 RTH bars, skip", flush=True)
                continue
            highs = g["high"].to_numpy()
            lows = g["low"].to_numpy()
            entry_price = float(g["close"].iloc[ENTRY_BAR])
        else:
            f = all_files.get(entry_str)
            if f is None:
                print(f"  {entry_str}: no MBO file, skip", flush=True)
                continue
            bars = mbo_minute_bars(f)
            if bars is None or len(bars) <= ENTRY_BAR + 1:
                print(f"  {entry_str}: insufficient 2026 MBO-derived bars, skip", flush=True)
                continue
            highs = bars["high"].to_numpy()
            lows = bars["low"].to_numpy()
            entry_price = float(bars["close"].iloc[ENTRY_BAR])

        fwd_high = float(np.max(highs[ENTRY_BAR + 1:]))
        fwd_low = float(np.min(lows[ENTRY_BAR + 1:]))
        mfe = fwd_high - entry_price
        mae = entry_price - fwd_low
        rows.append({"period": period, "entry_date": entry_str, "entry_price": entry_price,
                     "mfe": mfe, "mae": mae, "gross_pts": r["gross_pts"]})
        print(f"  {entry_str} ({period}) entry={entry_price:.2f} MFE={mfe:+.1f} MAE={mae:+.1f} "
              f"outcome={r['gross_pts']:+.1f}", flush=True)

    out = pd.DataFrame(rows)
    out.to_csv("reports/_mbo_cache/d2n_mae_mfe.csv", index=False)
    print(f"\nn with usable MAE/MFE: {len(out)} of {len(d2n)}", flush=True)

    print("\n" + "=" * 90)
    print("MAE/MFE SUMMARY")
    print("=" * 90)
    for period, sub in [("2020", out[out.period == "2020"]), ("2026", out[out.period == "2026"]), ("combined", out)]:
        if len(sub) == 0:
            continue
        mfe_mae_ratio = sub["mfe"].mean() / sub["mae"].mean() if sub["mae"].mean() > 0 else np.nan
        print(f"\n{period}: n={len(sub)}")
        print(f"  mean MFE={sub['mfe'].mean():+.1f}  median MFE={sub['mfe'].median():+.1f}")
        print(f"  mean MAE={sub['mae'].mean():+.1f}  median MAE={sub['mae'].median():+.1f}")
        print(f"  MFE/MAE ratio (mean/mean): {mfe_mae_ratio:.3f}")
        print(f"  max single-trade MAE: {sub['mae'].max():+.1f}")
        # win rate where MFE reached at least the actual gain (sanity: MFE>=max(0,outcome) should always hold for a
        # winning trade that wasn't stopped -- D2N has no stop, so MFE >= outcome whenever outcome > 0 is a required identity)
        winners = sub[sub["gross_pts"] > 0]
        if len(winners):
            check = (winners["mfe"] + 1e-6 >= winners["gross_pts"]).mean()
            print(f"  sanity: MFE >= actual gain on {100*check:.0f}% of winning trades (should be ~100%, D2N has no stop)")

    print("\nDone. Full per-trade table saved to reports/_mbo_cache/d2n_mae_mfe.csv")


if __name__ == "__main__":
    main()
