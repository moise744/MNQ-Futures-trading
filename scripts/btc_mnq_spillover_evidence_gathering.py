"""Discovery-phase evidence-gathering: Bitcoin -> MNQ overnight/lead-lag
spillover -- the weakest-evidenced candidate tested this session, disclosed
as such up front (real BTC-Nasdaq co-movement/correlation research exists;
no specific lead-lag predictive paper was found backing this directional
claim, unlike VRP and the Treasury auction candidates).

Mechanism, stated honestly at reduced confidence: MNQ already trades nearly
24 hours a day, so the classic "crypto trades while stocks are closed"
story (valid for individual equities) does not cleanly apply -- MNQ is open
during BTC's active hours too. The narrower, more defensible version tested
here: MNQ's OWN liquidity is measurably thinner outside NY regular hours;
if BTC's continuous, more uniformly-liquid market processes new
information faster than MNQ can during MNQ's own thin-liquidity stretch,
BTC's move might lead MNQ's subsequent, deeper-liquidity regular session.
Named loser: participants trading MNQ during its own thin hours without
reference to a faster-reacting, always-liquid proxy market.

Data: BTC-USD (Yahoo Finance daily, this session, boundary-verified against
the documented ~$69k 2021 ATH) + MNQ's own already-owned 1-minute OHLCV.
Real, disclosed precision loss: Yahoo's free endpoint caps hourly BTC data
at 730 days, unusable for the 2020-2023 window, so this tests a coarser,
DAILY-lag version (does BTC's full calendar-day return predict MNQ's NEXT
trading day return), not the originally-envisioned narrow overnight-hours
version.

Not a pre-registered hypothesis test. Learns directly from this session's
own VRP mistake: block-bootstrap significance from the start. No decision
rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

BTC_PATH = "data/btc_daily_2020_2023.csv"


def main():
    print("Loading BTC-USD daily closes...")
    btc = pd.read_csv(BTC_PATH)
    btc["date_only"] = pd.to_datetime(btc["date"], utc=True).dt.date
    print(f"  {len(btc)} BTC daily observations")

    print("\nLoading MNQ daily closes (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date
    print(f"  {len(daily)} MNQ trading days")

    panel = daily[["date_only", "close"]].merge(btc[["date_only", "btc_close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched calendar days (MNQ trading days that also have a BTC close)")

    panel["btc_log_ret"] = np.r_[np.nan, np.diff(np.log(panel["btc_close"].to_numpy()))]
    panel["mnq_ret"] = np.r_[np.nan, np.diff(panel["close"].to_numpy())]
    panel["mnq_next_day_ret"] = panel["mnq_ret"].shift(-1)

    valid_same = panel.dropna(subset=["btc_log_ret", "mnq_ret"])
    print("\n=== Check 1 (premise): does BTC's SAME-day return correlate with MNQ's SAME-day return? "
          "(expected: yes, per documented co-movement research) ===")
    res_same = block_bootstrap_correlation(valid_same["btc_log_ret"].tolist(), valid_same["mnq_ret"].tolist(),
                                            block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={res_same.n_observations}, r={res_same.point_estimate:+.4f}, p={res_same.p_value:.4f}")

    valid_lag = panel.dropna(subset=["btc_log_ret", "mnq_next_day_ret"])
    print("\n=== Check 2 (the actual claim): does BTC's return on day t predict MNQ's return on "
          "day t+1 (a genuine lead-lag test, not just co-movement)? ===")
    res_lag = block_bootstrap_correlation(valid_lag["btc_log_ret"].tolist(), valid_lag["mnq_next_day_ret"].tolist(),
                                           block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={res_lag.n_observations}, r={res_lag.point_estimate:+.4f}, p={res_lag.p_value:.4f}")

    print("\n=== Check 3: large-move days only (top quartile |BTC return|) -- does the lead-lag "
          "signal strengthen when BTC's move is unusually large? ===")
    threshold = valid_lag["btc_log_ret"].abs().quantile(0.75)
    large = valid_lag[valid_lag["btc_log_ret"].abs() >= threshold]
    same_dir = np.sign(large["mnq_next_day_ret"]) == np.sign(large["btc_log_ret"])
    print(f"  n={len(large)}, same-direction rate={same_dir.mean():.1%} (50%=coin flip)")
    res_large = block_bootstrap_correlation(large["btc_log_ret"].tolist(), large["mnq_next_day_ret"].tolist(),
                                             block_size=5, n_bootstrap=5000, seed=0)
    print(f"  r={res_large.point_estimate:+.4f}, p={res_large.p_value:.4f}")

    print("\n=== Check 4: regime breakdown (by year), lag-1 relationship ===")
    valid_lag2 = valid_lag.copy()
    valid_lag2["year"] = pd.to_datetime(valid_lag2["date_only"]).dt.year
    for yr in sorted(valid_lag2["year"].unique()):
        sub = valid_lag2[valid_lag2["year"] == yr]
        if len(sub) < 30:
            continue
        r, p = stats.pearsonr(sub["btc_log_ret"], sub["mnq_next_day_ret"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, for a quick regime scan only -- "
              "not the primary significance figure)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
