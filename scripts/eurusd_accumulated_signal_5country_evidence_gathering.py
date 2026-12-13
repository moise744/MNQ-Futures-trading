"""FX Macro Nowcasting Program -- the five-country extension of the
accumulation pilot (`eurusd_accumulated_signal_evidence_gathering.py`,
`eurusd_accumulated_signal_3country_evidence_gathering.py`, `reports/
FXGOLD_MACRO_NOWCASTING_ACCUMULATED_SIGNAL_PILOT_GERMANY_FRANCE.md`),
extending from Germany+France(+Italy) to all five EUR-area countries named
in Part I Sec 3 as illustrative starting points: Germany, France, Italy,
Spain, Netherlands.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed.

DATA SOURCE, standardized this pass: Germany keeps its own unique
real-time vintage matrix (ifo, point-in-time-correct, Session 6) -- the
one genuinely irreplaceable advantage among these five. The other FOUR
countries (France, Italy, Spain, Netherlands) now all use the SAME
harmonized Eurostat "Industry confidence indicator" series
(`ei_bsin_m_r2`), confirmed via direct query to be current through 2026-08
for all four -- a cleaner, more apples-to-apples construction than mixing
France's own DBnomics/INSEE composite (a different indicator TYPE) with
Italy's own OECD/Eurostat data, as the earlier 3-country pilot did.
France's own INSEE series is NOT abandoned -- it remains a valid, verified,
independently-confirmed source (Session 9) -- this is a methodological
standardization for THIS specific 5-country combination, not a
retraction of the earlier France-specific finding.

Combination method: UNCHANGED in kind from every earlier pass -- a
simple, unweighted mean of all five countries' own lookahead-safe
expanding-z-scored monthly changes. Extending from 2 to 3 to 5 countries,
using the identical frozen rule each time, is not a search over
weightings; adding a newly-verified input is the only change made.
"""
from __future__ import annotations

import numpy as np
import openpyxl
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "eurusd"
IFO_XLSX = "data/eur_germany_ifo/germany_ifo_vintage.xlsx"
COUNTRY_CSVS = {
    "france": ("data/eur_france_insee/eurostat_france_industry_confidence.csv", "france_industry_confidence"),
    "italy": ("data/eur_italy_istat/eurostat_italy_industry_confidence.csv", "italy_industry_confidence"),
    "spain": ("data/eur_spain_ine/eurostat_spain_industry_confidence.csv", "spain_industry_confidence"),
    "netherlands": ("data/eur_netherlands_cbs/eurostat_netherlands_industry_confidence.csv",
                     "netherlands_industry_confidence"),
}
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
        records.append({"month": ref_month, "germany": float(first_val)})
    df = pd.DataFrame(records).sort_values("month").reset_index(drop=True)
    df["germany_change"] = df["germany"].diff()
    return df[["month", "germany_change"]]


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
    merged = load_ifo_diagonal()
    country_cols = ["germany"]
    for name, (path, value_col) in COUNTRY_CSVS.items():
        df = load_eurostat_csv(path, value_col, name)
        merged = merged.merge(df, on="month", how="inner")
        country_cols.append(name)

    change_cols = [f"{c}_change" for c in country_cols]
    merged = merged.dropna(subset=change_cols).sort_values("month").reset_index(drop=True)

    z_cols = []
    for c in country_cols:
        z_col = f"{c}_z"
        merged[z_col] = expanding_zscore(merged[f"{c}_change"], MIN_HISTORY)
        z_cols.append(z_col)

    # FROZEN combination method, extended to 5 inputs: simple unweighted mean.
    merged["accumulated_signal"] = merged[z_cols].mean(axis=1)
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
    print(f"5-country (Germany+France+Italy+Spain+Netherlands) accumulated signal: {len(sig)} monthly obs, "
          f"{sig['month'].min().date()} .. {sig['month'].max().date()}")
    print("Germany: ifo vintage-matrix diagonal (point-in-time-correct). France/Italy/Spain/Netherlands: ")
    print("Eurostat's own harmonized 'Industry confidence indicator' (ei_bsin_m_r2), all confirmed current")
    print("through 2026-08 -- a standardized single source for these four, cleaner than mixing indicator types.")
    print("Combination method: simple unweighted mean of all 5 z-scores, the same frozen rule extended again.")

    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2019-06-30")
    val_daily = build_daily(VAL_START, "2026-08-31")

    run_block(dev, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_monthly={len(dev)}")
    run_block(val, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_monthly={len(val)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE. Tests whether extending from 2-3 to all 5 originally-named EUR-area")
    print("countries changes the sign-consistency / statistical-strength picture found in the smaller versions.")


if __name__ == "__main__":
    main()
