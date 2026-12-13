"""MNQ -- Phase 10 -- Budget-free diagnostic: Hypothesis OOOOOO year-by-year
breakdown.

Not logged against the variant budget, not a new hypothesis (RESEARCH_RULES.md
0.20). Characterizes Hypothesis OOOOOO's own already-closed SUPPORTED
disposition; does not reopen it (RESEARCH_RULES.md 0.7). Reuses OOOOOO's own
already-built panel and dev-block-frozen z-score means/stds unchanged
(RESEARCH_RULES.md 0.11), refitting the identical joint OLS regression
independently within each calendar year, 2020-2024 -- mirroring the
already-established H_BBBBB year-breakdown diagnostic's own exact method,
for direct comparability between the two joint models.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import statsmodels.api as sm

from scripts.phase5_hypothesis_oooooo_vix_overnight_range_joint_model import (
    RTH_END,
    RTH_START,
    build_overnight_panel,
    build_panel,
)
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore

DEV_END = date(2023, 12, 31)


def main():
    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix = vix[(vix["observation_date"] >= pd.Timestamp(RTH_START)) &
              (vix["observation_date"] <= pd.Timestamp(RTH_END))].reset_index(drop=True)

    print(f"Loading MNQ overnight-range panel {RTH_START} -> {RTH_END}...")
    overnight_panel = build_overnight_panel(RTH_START, RTH_END)

    panel = build_panel(vix, overnight_panel)
    dev_panel = panel[panel["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)

    # Frozen dev-block z-score parameters, exactly as OOOOOO's own main() computed them.
    vix_mean, vix_std = dev_panel["vix_close"].mean(), dev_panel["vix_close"].std()
    on_mean, on_std = dev_panel["overnight_range"].mean(), dev_panel["overnight_range"].std()

    panel["year"] = panel["date"].dt.year
    print(f"\n{'='*90}\nYear-by-year joint regression (dev-frozen z-score parameters applied throughout)\n{'='*90}")
    print(f"{'Year':<6}{'n':<6}{'VIX coef':<12}{'VIX p':<10}{'ON coef':<12}{'ON p':<10}{'R2':<8}")
    rows = []
    for yr, grp in panel.groupby("year"):
        if len(grp) < 30:
            print(f"{yr:<6}n={len(grp)} (too few)")
            continue
        vix_z = zscore(grp["vix_close"], vix_mean, vix_std)
        on_z = zscore(grp["overnight_range"], on_mean, on_std)
        y = grp["rth_range"].to_numpy()
        X = sm.add_constant(pd.DataFrame({"vix_close_z": vix_z, "overnight_range_z": on_z}))
        model = sm.OLS(y, X).fit()
        vix_coef, vix_p = model.params["vix_close_z"], model.pvalues["vix_close_z"]
        on_coef, on_p = model.params["overnight_range_z"], model.pvalues["overnight_range_z"]
        label = "(validation)" if yr > DEV_END.year else ""
        print(f"{yr:<6}{len(grp):<6}{vix_coef:<+12.2f}{vix_p:<10.4f}{on_coef:<+12.2f}{on_p:<10.4f}{model.rsquared:<8.4f}{label}")
        rows.append({"year": yr, "n": len(grp), "vix_coef": vix_coef, "vix_p": vix_p,
                     "on_coef": on_coef, "on_p": on_p, "r2": model.rsquared})

    df = pd.DataFrame(rows)
    print(f"\n{'='*90}\nSummary\n{'='*90}")
    print(f"VIX significant (p<0.05) in {int((df['vix_p'] < 0.05).sum())}/{len(df)} years")
    print(f"Overnight range significant (p<0.05) in {int((df['on_p'] < 0.05).sum())}/{len(df)} years")
    print("VIX coefficient trend:", df["vix_coef"].tolist())
    print("Overnight-range coefficient trend:", df["on_coef"].tolist())


if __name__ == "__main__":
    main()
