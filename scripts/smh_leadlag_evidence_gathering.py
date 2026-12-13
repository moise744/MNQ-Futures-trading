"""Discovery-phase evidence-gathering: does semiconductor-sector (SMH)
performance LEAD the broader Nasdaq-100 (MNQ) -- a widely-repeated
practitioner claim ("semis lead the market") with NO academic paper found
grounding it specifically (searched; genuinely absent, unlike every other
candidate this session's research passes surfaced). Tested anyway per
RESEARCH_RULES.md 0.15 (practitioner/technical claims are neither auto-accepted
nor auto-rejected) -- but with an explicitly LOWERED prior stated up front
per 0.7's staleness gate, given the total lack of academic grounding and
the claim's sheer popularity in retail commentary (a red flag in its own
right per the staleness gate's logic: if this were real and this well-known,
it would likely already be arbitraged away).

Mechanism (as usually stated, 0.6): semiconductors are the most cyclical,
highest-beta, most forward-looking Nasdaq-100 subsector (capex/inventory
cycles lead broader tech earnings/sentiment), so sector-specific
information should show up in SMH's price before propagating to the
cap-weighted broad index. Named loser: participants trading the broad
index without pricing in sector-level information already visible in the
faster-moving, more concentrated semiconductor basket.

Distinct from the already-closed breadth/concentration candidate
(cap-weighted MNQ vs. equal-weight QQQE, a WITHIN-universe weighting
comparison) -- this is a between-subsector LEAD-LAG claim (does SMH's own
return predict MNQ's FORWARD return, not just describe today's breadth).

Data: SMH (Yahoo Finance, this session, `build_smh_dataset.py`) + MNQ's
own already-owned OHLCV. Not a pre-registered hypothesis test.
Block-bootstrap significance throughout. No decision rule. Not logged
against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

SMH_PATH = "data/smh/smh_daily_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20}


def main():
    print("Loading SMH and MNQ daily closes...")
    smh = pd.read_csv(SMH_PATH)
    smh["date_only"] = pd.to_datetime(smh["date"], utc=True).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = smh.merge(daily[["date_only", "close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    panel["mnq_ret_pct"] = 100 * panel["close"].pct_change()
    panel["smh_ret_pct"] = 100 * panel["smh_close"].pct_change()

    print("\n=== Data-integrity check (doubles as premise context): same-day SMH vs. MNQ correlation "
          "(expected strongly positive -- both are tech/Nasdaq-adjacent) ===")
    valid_same = panel.dropna(subset=["mnq_ret_pct", "smh_ret_pct"])
    res_same = block_bootstrap_correlation(valid_same["smh_ret_pct"].tolist(), valid_same["mnq_ret_pct"].tolist(),
                                            block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={res_same.n_observations}, r={res_same.point_estimate:+.4f}, p={res_same.p_value:.4f}")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 1: does SMH's PAST return (1d) predict MNQ's FORWARD return (the lead-lag claim)? ===")
    panel["smh_ret_lag1"] = panel["smh_ret_pct"].shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "smh_ret_lag1"])
        res = block_bootstrap_correlation(sub["smh_ret_lag1"].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: trailing 5-day accumulated SMH outperformance vs. MNQ (sustained sector leadership) ===")
    panel["smh_minus_mnq_5d"] = (panel["smh_ret_pct"] - panel["mnq_ret_pct"]).rolling(5).sum().shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "smh_minus_mnq_5d"])
        res = block_bootstrap_correlation(sub["smh_minus_mnq_5d"].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}")

    print("\n=== Check 3: extreme SMH-outperformance days only (top decile of 5d spread), 20d forward -- "
          "should show the clearest lead-lag signal if the mechanism is real ===")
    threshold = panel["smh_minus_mnq_5d"].quantile(0.90)
    extreme = panel[panel["smh_minus_mnq_5d"] >= threshold].dropna(subset=["fwd_ret_20d"])
    res_extreme = block_bootstrap_mean(extreme["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=5000, seed=0)
    baseline = panel.dropna(subset=["fwd_ret_20d"])["fwd_ret_20d"].mean()
    print(f"  n={len(extreme)}, mean 20d fwd ret={res_extreme.point_estimate:+.2f} (baseline={baseline:+.2f}), "
          f"p={res_extreme.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 20d horizon, smh_minus_mnq_5d ===")
    panel2 = panel.dropna(subset=["fwd_ret_20d", "smh_minus_mnq_5d"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["smh_minus_mnq_5d"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\n=== Check 5: Check 3's extreme-subset result needs bet-independence scrutiny -- no single "
          "year in Check 4 is significant even naively, the classic shape of a clustered-episode artifact "
          "(H_R, VIX9D-slope precedent this session). Count distinct contiguous episodes vs. raw n. ===")
    extreme_dates = pd.to_datetime(extreme["date_only"]).sort_values().reset_index(drop=True)
    gaps = extreme_dates.diff().dt.days
    n_episodes = 1 + int((gaps > 5).sum())
    print(f"  Raw n={len(extreme)} 'extreme' days, but only {n_episodes} distinct episodes "
          f"(contiguous runs separated by >5 calendar days)")
    print(f"  Year distribution of extreme days: "
          f"{pd.to_datetime(extreme['date_only']).dt.year.value_counts().sort_index().to_dict()}")

    print("\n=== Check 6: confound control -- is Check 3's extreme-subset result just generic bull-regime/"
          "own-momentum, not SMH-specific leadership? Compare against MNQ's OWN trailing 5d momentum, same "
          "top-decile framing. If comparably strong, the SMH result isn't sector-specific. ===")
    panel["mnq_mom_5d"] = panel["mnq_ret_pct"].rolling(5).sum().shift(1)
    threshold_mom = panel["mnq_mom_5d"].quantile(0.90)
    extreme_mom = panel[panel["mnq_mom_5d"] >= threshold_mom].dropna(subset=["fwd_ret_20d"])
    res_mom = block_bootstrap_mean(extreme_mom["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=5000, seed=0)
    print(f"  MNQ-own-momentum top decile: n={len(extreme_mom)}, mean 20d fwd ret={res_mom.point_estimate:+.2f} "
          f"(baseline={baseline:+.2f}), p={res_mom.p_value:.4f}")
    overlap = set(extreme["date_only"]) & set(extreme_mom["date_only"])
    print(f"  Overlap between SMH-extreme and MNQ-own-momentum-extreme day sets: {len(overlap)}/{len(extreme)} "
          f"({100*len(overlap)/len(extreme):.0f}%) -- high overlap would mean these are largely the same days")

    print("\n=== Check 7: within the extreme SMH-outperformance subset itself, do individual years AGREE "
          "in direction (underpowered-but-real) or DISAGREE (a few outliers driving the pooled mean)? "
          "Mean and median per year, plus a median-based (outlier-robust) pooled check. ===")
    extreme_y = extreme.copy()
    extreme_y["year"] = pd.to_datetime(extreme_y["date_only"]).dt.year
    for yr, sub in extreme_y.groupby("year"):
        print(f"  {yr}: n={len(sub)}, mean={sub['fwd_ret_20d'].mean():+.2f}, "
              f"median={sub['fwd_ret_20d'].median():+.2f}")
    print(f"  Pooled median={extreme['fwd_ret_20d'].median():+.2f} (vs. pooled mean "
          f"{extreme['fwd_ret_20d'].mean():+.2f}, baseline median "
          f"{panel.dropna(subset=['fwd_ret_20d'])['fwd_ret_20d'].median():+.2f})")

    print("\n=== Check 8: decile gradient -- does forward 20d return rise MONOTONICALLY with "
          "smh_minus_mnq_5d decile (consistent with a real, graded mechanism), or spike only in the top "
          "decile (a classic extreme-value cherry-picking artifact)? ===")
    panel3 = panel.dropna(subset=["fwd_ret_20d", "smh_minus_mnq_5d"]).copy()
    panel3["decile"] = pd.qcut(panel3["smh_minus_mnq_5d"], 10, labels=False, duplicates="drop")
    for d in sorted(panel3["decile"].unique()):
        sub = panel3[panel3["decile"] == d]
        print(f"  decile {int(d)}: n={len(sub)}, mean fwd_20d={sub['fwd_ret_20d'].mean():+.2f}, "
              f"median={sub['fwd_ret_20d'].median():+.2f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
