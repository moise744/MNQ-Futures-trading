"""FX Macro Nowcasting Program -- Session 7 direct follow-up: does the
already-owned weekly ICSA (initial jobless claims) series, aggregated
WITHIN a given reference month, predict that same month's own eventual
NFP payroll-change figure (PAYEMS month-over-month change)?

This is a Part I Sec 1 Question B check -- "do early observations tell us
where the official statistic is heading" -- NOT a Question D ("is it
already priced") check and NOT a test against any FX pair. No currency,
no price data, no variant budget. Genuinely new: the prior research cycle
tested ICSA directly against forward index/FX returns (closed, archived);
this tests ICSA against a DIFFERENT, SLOWER, more comprehensive official
statistic it should structurally lead, exactly the nowcasting-chain
relationship this program's own Discovery phase exists to find.

Predicted sign: NEGATIVE (higher initial claims within a month -> weaker
payroll growth that same month).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

ICSA_CSV = "data/external_macro/fred_icsa.csv"
PAYEMS_CSV = "data/external_macro/fred_payems.csv"


def main():
    icsa = pd.read_csv(ICSA_CSV, parse_dates=["observation_date"])
    icsa = icsa.rename(columns={"observation_date": "date", "ICSA": "value"})
    icsa["month"] = icsa["date"].dt.to_period("M")

    payems = pd.read_csv(PAYEMS_CSV, parse_dates=["observation_date"])
    payems = payems.rename(columns={"observation_date": "date", "PAYEMS": "level"})
    payems["month"] = payems["date"].dt.to_period("M")
    payems = payems.sort_values("month").reset_index(drop=True)
    payems["nfp_change"] = payems["level"].diff()

    # Aggregate ICSA's own weekly readings WITHIN each reference month.
    icsa_monthly = icsa.groupby("month").agg(
        icsa_mean=("value", "mean"),
        icsa_n_weeks=("value", "size"),
    ).reset_index()
    # Trend within the month: last reading minus first reading that same month
    # (captures whether claims were rising or falling as the month progressed).
    icsa_trend = icsa.groupby("month")["value"].agg(lambda s: s.iloc[-1] - s.iloc[0]).reset_index()
    icsa_trend.columns = ["month", "icsa_intramonth_trend"]
    icsa_monthly = icsa_monthly.merge(icsa_trend, on="month")

    # Month-over-month change in ICSA's own mean level (a smoother, cross-month signal).
    icsa_monthly = icsa_monthly.sort_values("month").reset_index(drop=True)
    icsa_monthly["icsa_mean_mom_change"] = icsa_monthly["icsa_mean"].diff()

    merged = icsa_monthly.merge(payems[["month", "nfp_change"]], on="month", how="inner")
    merged = merged.dropna(subset=["nfp_change", "icsa_mean_mom_change"])
    # Restrict to months with a genuine full within-month sample (>=4 weekly readings)
    # to avoid partial-month edge effects at the very start/end of the ICSA series.
    merged = merged[merged["icsa_n_weeks"] >= 4].reset_index(drop=True)

    print(f"Matched months: {len(merged)} ({merged['month'].min()} .. {merged['month'].max()})")

    for predictor, label in [
        ("icsa_mean_mom_change", "ICSA mean level, month-over-month change"),
        ("icsa_intramonth_trend", "ICSA intra-month trend (last week - first week)"),
    ]:
        r, p = stats.pearsonr(merged[predictor], merged["nfp_change"])
        print(f"\n--- {label} vs. same-month NFP change ---")
        print(f"  n={len(merged)}, r={r:+.4f}, p={p:.4f} (predicted sign: negative)")

    print("\n" + "=" * 78)
    print("Full-history result reported above (Discovery-phase, no dev/validation split yet --")
    print("this is a Question-B chain-existence check, not a formal pre-registered hypothesis).")
    print("If this shows a genuine, non-trivial relationship, next steps: (1) restrict to a proper")
    print("dev-only sub-period before any further construction, (2) check whether ANY of this")
    print("information is genuinely NEW relative to what the market already prices in via other")
    print("higher-frequency channels (Question D), before considering a formal FX hypothesis.")


if __name__ == "__main__":
    main()
