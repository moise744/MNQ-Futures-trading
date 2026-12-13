"""Phase 7 -- transaction-cost-inclusive execution research on Hypothesis S
(already SUPPORTED, `PHASE5_HYPOTHESIS_S_RESULTS.md`), flagged as
outstanding in that report's own §4 ("no transaction-cost modeling yet...
likely immaterial... but unverified").

Reuses this project's own established round-trip cost convention (not a
fresh number), first set in Phase 4's H16 cost-viability work and reused in
H1's post-touch/aggressive-entry analyses: LOW/MEDIUM/HIGH = $1.00/$2.00/
$4.00 round trip (0.5/1.0/2.0 MNQ points, at $2.00/point), spanning what is
plausible for CME micro-futures commission-plus-fee structures per this
project's own broker research (`PHASE11_BROKER_RESEARCH.md`, e.g. AMP
$0.42/side, Optimus $0.25/side, MetroTrade's Ironbeam estimate $0.39/side --
all well under the LOW level's own $0.50/side-equivalent).

Explicit modeling-honesty note (RESEARCH_RULES.md 0.4): H_S's entry/exit fill
assumption (fill at the bar's own close) is itself an approximation --
1-minute OHLCV cannot see intra-bar fill sequence. This script does not
re-litigate that assumption; it answers a narrower, still-useful question:
given that fill assumption, does the already-measured effect survive
realistic round-trip costs layered on top of it.

Diagnostic, not a new pre-registered hypothesis -- H_S's own decision rule
(§5 of its pre-registration) was stated in gross terms, consistent with
every other Phase 5 hypothesis in this project to date; this is a
downstream robustness check, not a new accept/reject trial. Not logged
against the variant budget (already at its declared 45-trial ceiling).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
COST_LEVELS_POINTS = {"LOW ($1.00 RT)": 0.5, "MEDIUM ($2.00 RT)": 1.0, "HIGH ($4.00 RT)": 2.0}


def main():
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1]})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    closes = profile["close"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True).dropna(subset=["fwd_ret_5d"])
    print(f"Effective bets: {len(eff_sample)}\n")

    gross = eff_sample["fwd_ret_5d"].to_numpy()
    res_gross = block_bootstrap_mean(gross.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"GROSS (no costs): mean={res_gross.point_estimate:+.2f} pts, p={res_gross.p_value:.4f}, "
          f"CI=[{res_gross.ci_low:+.2f},{res_gross.ci_high:+.2f}]\n")

    print(f"{'Cost level':<20} {'Net mean':>10} {'p':>8} {'Significant':>12} {'Material':>10} {'Cost as % of gross':>20}")
    for label, cost_pts in COST_LEVELS_POINTS.items():
        net = gross - cost_pts
        res_net = block_bootstrap_mean(net.tolist(), block_size=1, n_bootstrap=5000, seed=0)
        significant = res_net.p_value < ALPHA and res_net.point_estimate > 0
        material = res_net.point_estimate > MATERIALITY_FLOOR
        cost_pct_of_gross = 100 * cost_pts / res_gross.point_estimate
        print(f"{label:<20} {res_net.point_estimate:>+10.2f} {res_net.p_value:>8.4f} {str(significant):>12} "
              f"{str(material):>10} {cost_pct_of_gross:>19.2f}%")

    print("\nDollar terms (MNQ = $2.00/point): gross mean = "
          f"${res_gross.point_estimate * 2:.2f}/contract; HIGH-level round-trip cost = "
          f"${COST_LEVELS_POINTS['HIGH ($4.00 RT)'] * 2:.2f}/contract "
          f"({100 * (COST_LEVELS_POINTS['HIGH ($4.00 RT)'] * 2) / (res_gross.point_estimate * 2):.2f}% of gross mean)")

    print("\nDiagnostic/exploratory (Phase 7 execution research on an already-SUPPORTED hypothesis). "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
