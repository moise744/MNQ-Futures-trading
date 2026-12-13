"""Discovery-phase evidence-gathering: Treasury auction settlement funding-
pressure spillover -- `reports/MECHANISM_DISCOVERY_2026-08-07.md`
Candidate 2.

Claim: absorbing large Treasury note/bond auction supply at settlement
temporarily consumes primary-dealer/institutional funding and balance-sheet
capacity (real, credible Treasury-market literature: Dong Lou's "Anticipated
and Repeated Shocks in Liquid Markets"; a NY Fed staff report on intraday
price pressure around Treasury auctions; a 2025 HBS working paper finding
Treasury-market auction price-sensitivity has grown roughly fivefold since
2010 -- the market does NOT fully arbitrage this away even though auction
dates are fully public). Proposed spillover channel: that same funding
constraint affects the same dealers' capacity to provide liquidity/risk
capital elsewhere, including MNQ futures, around settlement -- honestly
disclosed as the candidate's weakest link (direct equity-index spillover is
not established in the cited literature, which focuses on the Treasury
market itself).

Data: U.S. Treasury's own Fiscal Data API (api.fiscaldata.treasury.gov),
free, public, no authentication -- confirmed working directly. Auction
`issue_date` = settlement date (when securities/funds exchange hands),
knowable well in advance (public auction calendar), so no lookahead risk in
using it to define an event window.

Not a pre-registered hypothesis test. Materiality/significance testing
learns directly from the VRP check's own caught mistake this session: block-
bootstrap significance from the start, not naive stats, given daily/weekly
data with any overlap risk. Regime breakdown built in from the start too.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
import requests

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

AUCTIONS_API = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
HORIZONS = {"0d_settlement": 0, "1d_after": 1, "5d_after": 5}


def fetch_auctions() -> pd.DataFrame:
    print("Fetching Treasury Note/Bond auction data from api.fiscaldata.treasury.gov (2020-2023)...")
    all_records = []
    page_num = 1
    while True:
        params = {
            "filter": "issue_date:gte:2020-01-01,issue_date:lte:2023-12-31,security_type:in:(Note,Bond)",
            "fields": "issue_date,security_type,security_term,offering_amt,bid_to_cover_ratio,auction_date",
            "page[number]": page_num,
            "page[size]": 200,
        }
        resp = requests.get(AUCTIONS_API, params=params, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        resp.raise_for_status()
        payload = resp.json()
        records = payload.get("data", [])
        if not records:
            break
        all_records.extend(records)
        total_pages = payload.get("meta", {}).get("total-pages", 1)
        print(f"  page {page_num}/{total_pages}: {len(records)} records")
        if page_num >= total_pages:
            break
        page_num += 1

    df = pd.DataFrame(all_records)
    df["issue_date"] = pd.to_datetime(df["issue_date"])
    df["offering_amt"] = pd.to_numeric(df["offering_amt"], errors="coerce")
    df = df.dropna(subset=["issue_date", "offering_amt"]).drop_duplicates(subset=["issue_date", "security_term"])
    return df


def main():
    auctions = fetch_auctions()
    print(f"\n{len(auctions)} Note/Bond auction settlements, 2020-2023")
    print(f"  Offering amount: mean=${auctions['offering_amt'].mean()/1e9:.1f}B, "
          f"median=${auctions['offering_amt'].median()/1e9:.1f}B, "
          f"range=[${auctions['offering_amt'].min()/1e9:.1f}B, ${auctions['offering_amt'].max()/1e9:.1f}B]")
    print(f"  Security terms present: {sorted(auctions['security_term'].unique())}")

    print("\nLoading MNQ daily closes (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = pd.to_datetime(daily["ts"].dt.date)
    close_series = daily.set_index("date_only")["close"].sort_index()
    print(f"  {len(close_series)} MNQ trading days")

    # Multiple settlements can land on the same calendar date (different tenors auctioned
    # together) -- collapse to distinct settlement dates, since the MNQ-side event is "a
    # settlement day happened," not "how many securities settled that day" (that distinction,
    # if worth testing, would be a separate, later variant, not bundled in here after the fact).
    settlement_dates = sorted(auctions["issue_date"].dt.normalize().unique())
    print(f"  {len(settlement_dates)} distinct settlement dates")

    print(f"\n=== Testing MNQ returns around settlement, horizons: {list(HORIZONS.keys())} ===")
    trading_dates = close_series.index
    results_rows = []
    for label, h in HORIZONS.items():
        pnl = []
        event_dates_used = []
        for settle in settlement_dates:
            eligible = trading_dates[trading_dates >= settle]
            if not len(eligible):
                continue
            base_ts = eligible[0]
            base_pos = trading_dates.get_loc(base_ts)
            target_pos = base_pos + h
            if target_pos >= len(trading_dates):
                continue
            entry_price = close_series.iloc[base_pos]
            exit_price = close_series.iloc[target_pos]
            pnl.append(float(exit_price - entry_price))
            event_dates_used.append(base_ts)
        if len(pnl) < 10:
            print(f"  {label}: too few usable events ({len(pnl)}), skipped")
            continue

        # Baseline: mean h-bar return across the whole series (same convention as every
        # other Phase 5/Discovery check this project runs).
        close_arr = close_series.to_numpy()
        if h > 0:
            baseline = float(np.mean(close_arr[h:] - close_arr[:-h]))
        else:
            baseline = 0.0

        res = block_bootstrap_mean(pnl, block_size=5, n_bootstrap=5000, seed=0, null_value=baseline)
        print(f"  {label}: n={len(pnl)}, mean={res.point_estimate:+.2f}, baseline={baseline:+.2f}, "
              f"excess={res.point_estimate - baseline:+.2f}, p={res.p_value:.4f} "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
        results_rows.append({"horizon": label, "n": len(pnl), "mean": res.point_estimate,
                              "baseline": baseline, "p": res.p_value, "dates": event_dates_used, "pnl": pnl})

    print("\n=== Regime breakdown (by year), 1-day-after horizon ===")
    for row in results_rows:
        if row["horizon"] != "1d_after":
            continue
        df = pd.DataFrame({"date": row["dates"], "pnl": row["pnl"]})
        df["year"] = pd.to_datetime(df["date"]).dt.year
        for yr in sorted(df["year"].unique()):
            sub = df[df["year"] == yr]
            if len(sub) < 8:
                print(f"  {yr}: n={len(sub)}, too few to test")
                continue
            r = block_bootstrap_mean(sub["pnl"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
            print(f"  {yr}: n={len(sub)}, mean={r.point_estimate:+.2f}, p={r.p_value:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
