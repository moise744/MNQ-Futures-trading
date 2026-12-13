"""FX Macro Nowcasting Program -- third relative-strength pilot: Germany's
ifo trend vs. the UK's own Revolut consumer-spending trend, predicting
EUR/GBP. Extends the relative-strength framing
(`eurusd_germany_vs_usa_relative_strength_evidence_gathering.py`,
`usdjpy_japan_vs_usa_relative_strength_evidence_gathering.py`) to a third
pairing, chosen because EUR/GBP is a genuinely fresh instrument on this
track with zero prior variant-budget history (unlike EUR/USD and GBP/USD,
both exhausted 40/40) -- see `reports/FXGOLD_MACRO_NOWCASTING_RELATIVE_
STRENGTH_PILOT_GERMANY_VS_UK.md`.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed.

Germany side: ifo Business Climate Index, vintage-matrix diagonal (each
reference month's own first-published value -- point-in-time-correct,
Session 6).

UK side: ONS "Revolut spending on debit cards," the daily 7-day-rolling-
average Total series (Session 4), aggregated to a MONTHLY mean to match
ifo's own monthly cadence -- a disclosed simplification (discards the
daily series' own finer granularity for this particular cross-country
comparison; a genuinely daily-resolution version of this test is a
distinct, not-yet-tried construction).

Publication-lag / joint-availability model: ifo publishes fast, within
its own reference month; the Revolut series publishes with a ~4-day lag
from its own most recent daily observation (Session 4) -- when
aggregated monthly, approximated here as month-end + 4 days. Since ifo is
available even earlier, the UK side's own (still fast) lag gates the
joint signal.

Mechanism, named loser (Part II Sec II.6): if Germany's own business
climate outperforms the UK's own consumer-spending trend, EUR-denominated
assets should look relatively more attractive against GBP -- market
participants slow to reprice this relative shift are the structurally
slow-to-adjust counterparty. Predicted sign: POSITIVE (Germany's own
trend outperforming the UK's own -> EUR/GBP rises, since EUR/GBP is
quoted GBP-per-EUR).
"""
from __future__ import annotations

import numpy as np
import openpyxl
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "eurgbp"
IFO_XLSX = "data/eur_germany_ifo/germany_ifo_vintage.xlsx"
REVOLUT_XLSX = "data/gbp_consumer_spending/ons_revolut_spending_edition_2026-08-27.xlsx"
REVOLUT_SHEET = "1.Spending by Sector NSA"
BLOCK_SIZE = 4
UK_PUBLICATION_LAG_DAYS = 4
# The UK side (Revolut) only starts Jan 2020 -- a 24-month burn-in (matching
# the Germany-vs-USA/Japan-vs-USA pilots, both with 45+ years of history)
# would consume most of this pilot's own available dev block. Reduced to 12
# months here, a disclosed, design-level fix made BEFORE seeing any n=11
# result carry real signal, not a post-hoc adjustment chasing one.
MIN_HISTORY = 12

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-08-31"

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
    return df


def load_uk_monthly() -> pd.DataFrame:
    wb = openpyxl.load_workbook(REVOLUT_XLSX, data_only=True)
    ws = wb[REVOLUT_SHEET]
    rows = [r for r in ws.iter_rows(min_row=6, values_only=True) if r[0] is not None]
    df = pd.DataFrame(rows, columns=[
        "date_str", "total", "entertainment", "groceries", "health", "restaurants",
        "services", "shopping", "transport", "travel", "utilities",
    ])
    df["date"] = pd.to_datetime(df["date_str"], format="%d %b %Y")
    df["total"] = pd.to_numeric(df["total"], errors="coerce")
    df = df.dropna(subset=["total"]).sort_values("date").reset_index(drop=True)
    monthly = df.set_index("date")["total"].resample("MS").mean().reset_index()
    monthly.columns = ["month", "uk_spend"]
    monthly["uk_change"] = monthly["uk_spend"].diff()
    return monthly


def build_relative_signal() -> pd.DataFrame:
    ifo = load_ifo_diagonal()
    uk = load_uk_monthly()
    merged = pd.merge(ifo, uk, on="month", how="inner").dropna(subset=["ifo_change", "uk_change"])
    merged = merged.sort_values("month").reset_index(drop=True)

    ifo_z, uk_z = [], []
    for i in range(len(merged)):
        if i < MIN_HISTORY:
            ifo_z.append(np.nan)
            uk_z.append(np.nan)
            continue
        past_ifo = merged["ifo_change"].iloc[:i]
        past_uk = merged["uk_change"].iloc[:i]
        ifo_z.append((merged["ifo_change"].iloc[i] - past_ifo.mean()) / past_ifo.std())
        uk_z.append((merged["uk_change"].iloc[i] - past_uk.mean()) / past_uk.std())
    merged["ifo_z"] = ifo_z
    merged["uk_z"] = uk_z
    merged["relative_strength"] = merged["ifo_z"] - merged["uk_z"]
    merged["publish_date"] = merged["month"] + pd.offsets.MonthEnd(1) + pd.Timedelta(days=UK_PUBLICATION_LAG_DAYS)
    return merged.dropna(subset=["relative_strength"]).reset_index(drop=True)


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
    xs = sig_block["relative_strength"].to_numpy()
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, sig_block["publish_date"], h)
        paired = [(x, y) for x, y in zip(xs, fwd) if not np.isnan(y)]
        if len(paired) < 10:
            print(f"  horizon={h}d: too few paired obs (n={len(paired)}), skipping")
            continue
        xp = [p[0] for p in paired]
        yp = [p[1] for p in paired]
        res = block_bootstrap_correlation(xp, yp, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
        sign_note = "correctly-signed(+)" if res.point_estimate > 0 else "WRONG-signed(-)"
        print(f"  horizon={h}d: n={len(paired)}, r={res.point_estimate:+.4f} [{sign_note}], "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    sig = build_relative_signal()
    print(f"Germany-vs-UK relative-strength signal: {len(sig)} monthly obs, "
          f"{sig['month'].min().date()} .. {sig['month'].max().date()}")
    print("ifo side: point-in-time-correct (vintage-matrix diagonal). UK side: Revolut daily series")
    print("aggregated to monthly mean (a disclosed simplification -- discards daily granularity).")

    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2023-03-31")
    val_daily = build_daily(VAL_START, "2025-09-29")

    run_block(dev, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_monthly={len(dev)}")
    run_block(val, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_monthly={len(val)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE (Germany's own trend outperforming the UK's own -> EUR/GBP rises).")
    print("Third relative-strength pairing tested, on a genuinely fresh, budget-unspent instrument.")


if __name__ == "__main__":
    main()
