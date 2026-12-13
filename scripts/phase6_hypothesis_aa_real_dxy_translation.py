"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- Hypothesis AA
edge-to-instrument translation, REAL DXY variant.

Third and most direct edge-to-instrument translation test for Hypothesis
AA (VIX change -> forward broad dollar index return). The first two Stage 2
steps (phase6_hypothesis_aa_synthetic_basket_translation.py,
phase6_hypothesis_aa_dxy_weighted_translation.py) tested whether the
DTWEXBGS-based edge survives translation into SYNTHETIC combinations of
the three owned FX pairs -- both diluted substantially versus the original
DTWEXBGS relationship.

This script instead tests VIX against the REAL, directly TRADABLE ICE US
Dollar Index itself (DXY, Yahoo ticker DX-Y.NYB) -- a genuinely different,
more direct question: does the original mechanism (VIX predicting broad
dollar strength) hold on the actual index a trader could buy futures/CFDs
on, rather than on the Fed's own non-tradable research index (DTWEXBGS) or
a synthetic proxy built after the fact from 3 arbitrary pairs?

Data: data/dxy/dxy_daily_full_history.csv (built this session via
build_dxy_dataset_full_history.py, extending the MNQ track's own
pre-existing, boundary-verified 2020-2023 DXY dataset -- RESEARCH_RULES.md 0.11
data-source reuse, never a reuse of that track's own MNQ-specific
Discovery-phase finding, per 0.12's non-transfer principle). Identical
methodology to the original Hypothesis AA: block_bootstrap_correlation,
daily VIX change vs. forward 1-day log return, the track's own standard
frozen dev (2008-2021) / validation (2022-2024) splits.

Stage 2 engineering on an ALREADY-VALIDATED mechanism (RESEARCH_RULES.md 0.14) --
NOT new Discovery-phase hypothesis hunting, so NOT logged against any
pair's variant budget.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation

VIX_PATH = "data/external_macro/fred_vixcls.csv"
DXY_PATH = "data/dxy/dxy_daily_full_history.csv"
ALPHA = 0.05

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_panel(start: str, end: str) -> pd.DataFrame:
    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["observation_date"]).dt.date
    vix = vix.sort_values("date_only")
    vix["VIXCLS"] = pd.to_numeric(vix["VIXCLS"], errors="coerce")
    vix["vix_change"] = vix["VIXCLS"].diff()

    dxy = pd.read_csv(DXY_PATH, parse_dates=["date"])
    dxy["date"] = pd.to_datetime(dxy["date"], utc=True).dt.tz_localize(None)
    dxy["date_only"] = dxy["date"].dt.date
    dxy = dxy.sort_values("date_only").drop_duplicates(subset=["date_only"], keep="last")
    log_close = np.log(dxy["dxy_close"].to_numpy())
    dxy["dxy_fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]

    panel = vix[["date_only", "vix_change"]].merge(
        dxy[["date_only", "dxy_fwd_ret"]], on="date_only", how="inner"
    )
    panel = panel[(panel["date_only"] >= pd.to_datetime(start).date()) &
                   (panel["date_only"] <= pd.to_datetime(end).date())]
    panel = panel.sort_values("date_only").reset_index(drop=True)
    return panel.dropna(subset=["vix_change", "dxy_fwd_ret"])


def run_gate(panel: pd.DataFrame, label: str):
    res = block_bootstrap_correlation(
        panel["vix_change"].tolist(), panel["dxy_fwd_ret"].tolist(),
        block_size=1, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  n={len(panel)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    return res


def main():
    print("Testing VIX change -> forward 1-day REAL DXY (DX-Y.NYB) return...")
    print("(the track's original Hypothesis AA construction, DTWEXBGS substituted for real, tradable DXY)")

    print("\n" + "=" * 78)
    print("Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(DEV_START, DEV_END)
    dev_res = run_gate(dev_panel, "Development 2008-2021")
    print(f"  Correctly signed (positive)? {dev_res.point_estimate > 0}")
    print(f"  Significant? {dev_res.p_value < ALPHA}")

    print("\n" + "=" * 78)
    print("Validation block (2022-2024)")
    print("=" * 78)
    val_panel = build_panel(VAL_START, VAL_END)
    val_res = run_gate(val_panel, "Validation 2022-2024")
    print(f"  Correctly signed (positive)? {val_res.point_estimate > 0}")
    print(f"  Significant? {val_res.p_value < ALPHA}")

    print("\n" + "=" * 78)
    print("COMPARISON ACROSS ALL FOUR CONSTRUCTIONS")
    print("=" * 78)
    print("Original AA (DTWEXBGS, 26ccy, non-tradable): dev r=+0.1571 p=0.0000  |  val r=+0.1561 p=0.0000")
    print("Equal-weight 3-pair proxy:                   dev r=+0.0380 p=0.1976  |  val r=+0.0608 p=0.0968")
    print("DXY-weighted 3-pair proxy:                   dev r=-0.0038 p=0.8908  |  val r=+0.0565 p=0.0968")
    print(f"REAL DXY (DX-Y.NYB, tradable):                dev r={dev_res.point_estimate:+.4f} "
          f"p={dev_res.p_value:.4f}  |  val r={val_res.point_estimate:+.4f} p={val_res.p_value:.4f}")


if __name__ == "__main__":
    main()
