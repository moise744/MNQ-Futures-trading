"""FX Macro Nowcasting Program -- the three-country extension of the
Germany+France accumulation pilot (`eurusd_accumulated_signal_evidence_
gathering.py`, `reports/FXGOLD_MACRO_NOWCASTING_ACCUMULATED_SIGNAL_PILOT_
GERMANY_FRANCE.md`), adding Italy.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed.

DATA SOURCE, UPGRADED same session: Italy was first added via OECD's own
DBnomics-mirrored composite (`OECD/MEI/ITA.BSCICP03.IXNSA.M`), which
carried the identical staleness problem already found in the Japan OECD
mirror (cut off 2023-12) -- that first pass is preserved in the pilot
report's own addendum as a genuine, disclosed data point, not deleted.
**A better, genuinely CURRENT source was then found and substituted**:
Eurostat's own "Industry confidence indicator and survey results" API
(`ei_bsin_m_r2`, `geo=IT`), confirmed via direct query to be current
through 2026-08 (559 monthly observations since 1980-01, "updated"
timestamp 2026-08-28) -- resolving the staleness problem entirely and
restoring the full 2019-2026 validation window the two-country pilot
itself used. Cached at `data/eur_italy_istat/
eurostat_italy_industry_confidence.csv`.

Combination method: UNCHANGED from the 2-country pilot -- a simple,
unweighted mean of all THREE countries' own lookahead-safe expanding-
z-scored monthly changes. Switching Italy's own data SOURCE (stale OECD
mirror -> current Eurostat series) is a data-quality upgrade, not a
change to the frozen combination rule or a search for a better result --
disclosed explicitly as such.
"""
from __future__ import annotations

import json

import numpy as np
import openpyxl
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "eurusd"
IFO_XLSX = "data/eur_germany_ifo/germany_ifo_vintage.xlsx"
INSEE_JSON = "data/eur_france_insee/insee_business_climate_dbnomics.json"
ISTAT_CSV = "data/eur_italy_istat/eurostat_italy_industry_confidence.csv"
BLOCK_SIZE = 4
MIN_HISTORY = 24

DEV_START, DEV_END = "2008-01-01", "2018-12-31"
VAL_START, VAL_END = "2019-01-01", "2026-06-30"  # restored: Eurostat's own Italy series is current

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


def load_dbnomics_series(path: str, colname: str) -> pd.DataFrame:
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    doc = d["series"]["docs"][0]
    df = pd.DataFrame({
        "month": pd.to_datetime(doc["period"]).to_period("M").to_timestamp(),
        colname: doc["value"],
    }).sort_values("month").reset_index(drop=True)
    df[f"{colname}_change"] = df[colname].diff()
    return df[["month", f"{colname}_change"]]


def load_eurostat_csv(path: str, value_col: str, colname: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["month"] = pd.to_datetime(df["month"], format="%Y-%m").dt.to_period("M").dt.to_timestamp()
    df = df.sort_values("month").reset_index(drop=True)
    df[colname] = df[value_col]
    df[f"{colname}_change"] = df[colname].diff()
    return df[["month", f"{colname}_change"]]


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
    insee = load_dbnomics_series(INSEE_JSON, "insee")
    istat = load_eurostat_csv(ISTAT_CSV, "italy_industry_confidence", "istat")

    merged = ifo.merge(insee, on="month", how="inner").merge(istat, on="month", how="inner")
    merged = merged.dropna(subset=["ifo_change", "insee_change", "istat_change"])
    merged = merged.sort_values("month").reset_index(drop=True)

    merged["ifo_z"] = expanding_zscore(merged["ifo_change"], MIN_HISTORY)
    merged["insee_z"] = expanding_zscore(merged["insee_change"], MIN_HISTORY)
    merged["istat_z"] = expanding_zscore(merged["istat_change"], MIN_HISTORY)
    # FROZEN combination method, extended: simple unweighted mean of all three z-scores.
    merged["accumulated_signal"] = (merged["ifo_z"] + merged["insee_z"] + merged["istat_z"]) / 3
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
    print(f"Germany+France+Italy accumulated signal: {len(sig)} monthly obs, "
          f"{sig['month'].min().date()} .. {sig['month'].max().date()}")
    print("Italy source: Eurostat's own 'Industry confidence indicator' (ei_bsin_m_r2), confirmed current")
    print("through 2026-08 -- replaces the earlier OECD-MEI mirror (which was stale, cut off 2023-12; see the")
    print("pilot report's own addendum for that first, disclosed pass). Full 2019-2026 validation restored.")
    print("Combination method: simple unweighted mean, the same frozen rule extended to a third input.")

    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2019-06-30")
    val_daily = build_daily(VAL_START, "2026-08-31")

    run_block(dev, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_monthly={len(dev)}")
    run_block(val, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_monthly={len(val)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE. Tests whether adding Italy strengthens, weakens, or leaves unchanged the")
    print("Germany+France pilot's own genuinely consistent (8/8 correctly-signed, none individually")
    print("significant) shape.")


if __name__ == "__main__":
    main()
