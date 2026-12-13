"""FX Macro Nowcasting Program -- the first genuine ACCUMULATION test this
program has run, directly addressing the third untested angle named in the
Sessions 1-9 synthesis: Part I Sec 11.1 asks whether several individually-
weak country-level signals, combined, carry more information together than
any single one alone. Every EUR-area country characterized so far
(Germany/ifo, France/INSEE, Italy/ISTAT) shows the SAME earliness property
(published within its own reference month) but NONE showed a standalone
reaction (Germany near-null p=0.144, France a clean null p=0.856). This
tests whether their own COMBINATION does better than either alone.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed.

The combination method is DEFINED HERE, BEFORE this script is ever run,
exactly as Part I Sec 11.1 requires ("any combination or aggregation
method must be defined and frozen before seeing which weighting produces
the best-looking result"): a simple, unweighted mean of each country's own
lookahead-safe expanding-z-scored month-over-month change. No searching
over weights, no dropping whichever country looks weaker after the fact.

DISCLOSED SCOPE LIMITATION: Italy is NOT included. Its own historical
series pull remains blocked by an ongoing FRED outage (confirmed still
down via a fresh connectivity check immediately before this script was
written) -- this is a genuine, disclosed, still-open data gap, not a
choice to exclude a weaker-looking country. This tests a two-country
(Germany + France) accumulation only.

Publish-date gating: both countries are independently verified to publish
within their own reference month (Sessions 6, 9) -- the combined signal is
conservatively gated at that reference month's own calendar end, safely
after both countries' own real release dates without assuming information
earlier than verified.

Mechanism, named loser (Part II Sec II.6): if BOTH of the euro area's two
largest economies show improving business sentiment simultaneously, this
is a more decisive, harder-to-dismiss signal of genuine EUR-area momentum
than either alone -- participants anchored to any single country's own
release are slower to recognize the accumulated, cross-confirmed signal.
Predicted sign: POSITIVE (accumulated signal up -> EUR/USD rises).
"""
from __future__ import annotations

import numpy as np
import openpyxl
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "eurusd"
IFO_XLSX = "data/eur_germany_ifo/germany_ifo_vintage.xlsx"
INSEE_JSON = "data/eur_france_insee/insee_business_climate_dbnomics.json"
BLOCK_SIZE = 4
MIN_HISTORY = 24

DEV_START, DEV_END = "2008-01-01", "2018-12-31"
VAL_START, VAL_END = "2019-01-01", "2026-06-30"

HORIZONS_DAYS = [1, 5, 10, 20]


def load_ifo_diagonal() -> pd.DataFrame:
    wb = openpyxl.load_workbook(IFO_XLSX, data_only=True)
    ws = wb["Climate"]
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    records = []
    for r in rows:
        ref_month_str = r[0]
        if ref_month_str is None:
            continue
        first_val = next((v for v in r[1:] if v is not None), None)
        if first_val is None:
            continue
        ref_month = pd.Timestamp(ref_month_str).to_period("M").to_timestamp()
        records.append({"month": ref_month, "ifo": float(first_val)})
    df = pd.DataFrame(records).sort_values("month").reset_index(drop=True)
    df["ifo_change"] = df["ifo"].diff()
    return df[["month", "ifo_change"]]


def load_insee() -> pd.DataFrame:
    import json
    with open(INSEE_JSON, encoding="utf-8") as f:
        d = json.load(f)
    doc = d["series"]["docs"][0]
    df = pd.DataFrame({
        "month": pd.to_datetime(doc["period"]).to_period("M").to_timestamp(),
        "insee": doc["value"],
    }).sort_values("month").reset_index(drop=True)
    df["insee_change"] = df["insee"].diff()
    return df[["month", "insee_change"]]


def expanding_zscore(series: pd.Series, min_history: int) -> list:
    z = []
    for i in range(len(series)):
        if i < min_history:
            z.append(np.nan)
            continue
        past = series.iloc[:i]
        z.append((series.iloc[i] - past.mean()) / past.std())
    return z


def build_accumulated_signal() -> pd.DataFrame:
    ifo = load_ifo_diagonal()
    insee = load_insee()
    merged = pd.merge(ifo, insee, on="month", how="inner").dropna(subset=["ifo_change", "insee_change"])
    merged = merged.sort_values("month").reset_index(drop=True)

    merged["ifo_z"] = expanding_zscore(merged["ifo_change"], MIN_HISTORY)
    merged["insee_z"] = expanding_zscore(merged["insee_change"], MIN_HISTORY)
    # FROZEN combination method: simple unweighted mean of the two z-scores.
    merged["accumulated_signal"] = (merged["ifo_z"] + merged["insee_z"]) / 2
    merged["publish_date"] = merged["month"] + pd.offsets.MonthEnd(0)
    return merged.dropna(subset=["accumulated_signal"]).reset_index(drop=True)


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def forward_return_after_publish(daily: pd.DataFrame, publish_dates: pd.Series, horizon_days: int) -> list:
    dates = daily["date_only"].tolist()
    closes = daily["close"].to_numpy()
    n = len(daily)
    results = []
    for pdate in publish_dates:
        pts = pd.Timestamp(pdate).normalize()
        idx = None
        for i, d in enumerate(dates):
            if pd.Timestamp(d).normalize() >= pts:
                idx = i
                break
        if idx is None or idx + horizon_days >= n:
            results.append(np.nan)
            continue
        ret = np.log(closes[idx + horizon_days]) - np.log(closes[idx])
        results.append(ret)
    return results


def run_block(sig_block: pd.DataFrame, daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    xs = sig_block["accumulated_signal"].to_numpy()
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, sig_block["publish_date"], h)
        paired = [(x, y) for x, y in zip(xs, fwd) if not np.isnan(y)]
        if len(paired) < 15:
            print(f"  horizon={h}d: too few paired obs (n={len(paired)}), skipping")
            continue
        xp = [p[0] for p in paired]
        yp = [p[1] for p in paired]
        res = block_bootstrap_correlation(xp, yp, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
        sign_note = "correctly-signed(+)" if res.point_estimate > 0 else "WRONG-signed(-)"
        print(f"  horizon={h}d: n={len(paired)}, r={res.point_estimate:+.4f} [{sign_note}], "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    sig = build_accumulated_signal()
    print(f"Germany+France accumulated signal: {len(sig)} monthly obs, "
          f"{sig['month'].min().date()} .. {sig['month'].max().date()}")
    print("DISCLOSED: Italy NOT included (FRED outage still blocking its own historical pull, confirmed just")
    print("before this script ran) -- a two-country (Germany+France) accumulation only.")
    print("Combination method FROZEN before this run: simple unweighted mean of two lookahead-safe z-scores.")

    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2019-06-30")
    val_daily = build_daily(VAL_START, "2026-08-31")

    run_block(dev, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_monthly={len(dev)}")
    run_block(val, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_monthly={len(val)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE. The FIRST accumulation (multi-signal combination) test this program has")
    print("run, testing whether Germany+France's own combined business-confidence trend carries information")
    print("neither country's own standalone signal showed (both were null/near-null alone).")


if __name__ == "__main__":
    main()
