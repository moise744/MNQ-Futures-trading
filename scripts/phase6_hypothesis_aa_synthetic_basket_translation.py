"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- Hypothesis AA
edge-to-instrument translation.

Hypothesis AA (VIX change -> forward broad dollar index, DTWEXBGS, return)
is this track's strongest, most stable validated finding (r=+0.157 dev,
+0.156 validation, both p=0.0000) -- but DTWEXBGS itself is a Federal
Reserve-published INDEX, not a tradable instrument. Before any stop/entry/
sizing engineering, Stage 2 must first establish whether this edge can
actually be captured using instruments this project owns and can trade:
USD/JPY, EUR/USD, and GBP/USD.

Already known from Discovery (RESEARCH_RULES.md 0.12 non-transfer principle
applies): VIX's own effect does NOT cleanly transfer to any SINGLE pair --
USD/JPY (Hypothesis C) was decisively WRONG-signed; EUR/USD (C) and
GBP/USD (B) were mixed/weak. This script tests whether a simple, disclosed
COMBINATION of the three pairs -- an equal-weighted synthetic "dollar
strength" proxy -- fares any better, since DTWEXBGS's own edge is a
broad-basket phenomenon that no single pair need individually reproduce.

Construction: proxy_return[t] = (1/3) * (ret_usdjpy[t] - ret_eurusd[t] - ret_gbpusd[t])
(USD/JPY rising = dollar strengthening; EUR/USD and GBP/USD rising = dollar
weakening, hence the sign flip on those two legs.) This is an explicitly
disclosed SIMPLIFICATION of DTWEXBGS's own much broader (26-currency,
trade-weighted) basket -- not a claim to replicate it, only a test of
whether the identical VIX-based mechanism shows up in the closest thing
this project can actually construct and trade from its own owned corpus.

Stage 2 engineering on an ALREADY-VALIDATED mechanism (RESEARCH_RULES.md 0.14) --
NOT new Discovery-phase hypothesis hunting, so NOT logged against any
pair's variant budget, matching the MNQ track's own established precedent
for Stage 2 work (e.g. H_S's own execution-layer investigations).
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
    merged["proxy_fwd_ret"] = (merged["usdjpy_ret"] - merged["eurusd_ret"] - merged["gbpusd_ret"]) / 3.0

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
    print("Loading VIX + USD/JPY, EUR/USD, GBP/USD daily returns for a synthetic dollar-strength proxy...")
    print("Construction: proxy = (usdjpy_ret - eurusd_ret - gbpusd_ret) / 3")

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
    print("COMPARISON TO THE ORIGINAL DTWEXBGS-BASED HYPOTHESIS AA")
    print("=" * 78)
    print("Original AA (DTWEXBGS):  dev r=+0.1571 p=0.0000  |  val r=+0.1561 p=0.0000")
    print(f"3-pair synthetic proxy:  dev r={dev_res.point_estimate:+.4f} p={dev_res.p_value:.4f}  |  "
          f"val r={val_res.point_estimate:+.4f} p={val_res.p_value:.4f}")


if __name__ == "__main__":
    main()
