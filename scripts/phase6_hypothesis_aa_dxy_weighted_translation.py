"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- Hypothesis AA
edge-to-instrument translation, DXY-weighted variant.

Follow-up to phase6_hypothesis_aa_synthetic_basket_translation.py, which
tested an ad hoc EQUAL-weighted 3-pair proxy and found the VIX->dollar-
strength edge dilutes substantially versus the original DTWEXBGS result
(dev r=+0.038 p=0.198, validation r=+0.061 p=0.097 -- correctly signed but
far weaker and non-significant).

This script does NOT chase that result by tuning weights after seeing it
(RESEARCH_RULES.md 0.7). Instead it substitutes a WEIGHTING SCHEME FIXED INDEPENDENTLY
of anything measured in this project: the real, publicly published ICE US
Dollar Index (DXY) methodology weights, renormalized over only the three
currencies this project actually owns (EUR, JPY, GBP), since DXY itself is
a REAL, LIQUID, TRADABLE futures/CFD instrument (unlike DTWEXBGS, a Fed
research index with no tradable form) -- making it a materially better
Stage 3 deployment-vehicle candidate if the edge survives this construction.

Official ICE DXY weights (unchanged since the index's 1973 base, published
methodology, not derived from any data in this project):
    EUR 57.6%, JPY 13.6%, GBP 11.9%, CAD 9.1%, SEK 4.2%, CHF 3.6%
Renormalized over EUR+JPY+GBP only (83.1% of the full basket):
    EUR 57.6/83.1 = 0.6931, JPY 13.6/83.1 = 0.1637, GBP 11.9/83.1 = 0.1432

DXY's own formula is a geometric basket where the dollar strengthens when
EUR/USD and GBP/USD fall and USD/JPY rises (opposite sign conventions) --
approximated in log-return space as:
    proxy_ret = -0.6931 * eurusd_ret + 0.1637 * usdjpy_ret - 0.1432 * gbpusd_ret

Stage 2 engineering on an ALREADY-VALIDATED mechanism (RESEARCH_RULES.md 0.14) --
NOT new Discovery-phase hypothesis hunting, so NOT logged against any
pair's variant budget.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

VIX_PATH = "data/external_macro/fred_vixcls.csv"
ALPHA = 0.05

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"

# ICE DXY official weights, renormalized over EUR/JPY/GBP only
W_EUR = 57.6 / 83.1
W_JPY = 13.6 / 83.1
W_GBP = 11.9 / 83.1


def load_pair_daily(symbol: str, start: str, end: str) -> pd.DataFrame:
    minute = load_range(symbol, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.date
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"])
    log_close = np.log(daily["close"].to_numpy())
    daily["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    return daily[["date_only", "fwd_ret"]].dropna()


def build_panel(start: str, end: str) -> pd.DataFrame:
    usdjpy = load_pair_daily("usdjpy", start, end).rename(columns={"fwd_ret": "usdjpy_ret"})
    eurusd = load_pair_daily("eurusd", start, end).rename(columns={"fwd_ret": "eurusd_ret"})
    gbpusd = load_pair_daily("gbpusd", start, end).rename(columns={"fwd_ret": "gbpusd_ret"})

    merged = usdjpy.merge(eurusd, on="date_only", how="inner").merge(gbpusd, on="date_only", how="inner")
    merged["proxy_fwd_ret"] = (
        -W_EUR * merged["eurusd_ret"] + W_JPY * merged["usdjpy_ret"] - W_GBP * merged["gbpusd_ret"]
    )

    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["observation_date"]).dt.date
    vix = vix.sort_values("date_only")
    vix["VIXCLS"] = pd.to_numeric(vix["VIXCLS"], errors="coerce")
    vix["vix_change"] = vix["VIXCLS"].diff()

    panel = merged.merge(vix[["date_only", "vix_change"]], on="date_only", how="inner")
    panel = panel[(panel["date_only"] >= pd.to_datetime(start).date()) &
                   (panel["date_only"] <= pd.to_datetime(end).date())]
    panel = panel.sort_values("date_only").reset_index(drop=True)
    return panel.dropna(subset=["vix_change", "proxy_fwd_ret"])


def run_gate(panel: pd.DataFrame, label: str):
    res = block_bootstrap_correlation(
        panel["vix_change"].tolist(), panel["proxy_fwd_ret"].tolist(),
        block_size=1, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  n={len(panel)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    return res


def main():
    print("DXY-weighted 3-pair proxy (ICE official weights, renormalized over EUR/JPY/GBP):")
    print(f"  W_EUR={W_EUR:.4f}  W_JPY={W_JPY:.4f}  W_GBP={W_GBP:.4f}")
    print("  proxy_ret = -W_EUR*eurusd_ret + W_JPY*usdjpy_ret - W_GBP*gbpusd_ret")

    print("\n" + "=" * 78)
    print("Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(DEV_START, DEV_END)
    dev_res = run_gate(dev_panel, "Development 2008-2021")

    print("\n" + "=" * 78)
    print("Validation block (2022-2024)")
    print("=" * 78)
    val_panel = build_panel(VAL_START, VAL_END)
    val_res = run_gate(val_panel, "Validation 2022-2024")

    print("\n" + "=" * 78)
    print("COMPARISON ACROSS ALL THREE CONSTRUCTIONS")
    print("=" * 78)
    print("Original AA (DTWEXBGS, 26ccy):    dev r=+0.1571 p=0.0000  |  val r=+0.1561 p=0.0000")
    print("Equal-weight 3-pair proxy:        dev r=+0.0380 p=0.1976  |  val r=+0.0608 p=0.0968")
    print(f"DXY-weighted 3-pair proxy:        dev r={dev_res.point_estimate:+.4f} p={dev_res.p_value:.4f}  |  "
          f"val r={val_res.point_estimate:+.4f} p={val_res.p_value:.4f}")


if __name__ == "__main__":
    main()
