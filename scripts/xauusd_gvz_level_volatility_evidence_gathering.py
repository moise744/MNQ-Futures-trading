"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.248+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): a fresh MAGNITUDE-only (Question A,
RESEARCH_RULES.md Sec 6) follow-up to the just-closed GVZ direction screen
(v22.248, NULL) -- does GVZ's own LEVEL (not day-over-day change)
predict FORWARD REALIZED VOLATILITY on XAU/USD? A natural, almost
-tautological finance-theory relationship (implied vol should relate to
subsequent realized vol) worth confirming empirically on this specific
dataset before treating it as established here -- distinct from the
direction question (already NULL) and from every other magnitude
classifier already validated on XAU/USD (range-persistence, spread
-level->volatility, activity-clustering).

Construction: reuses the already-verified pre-NY-range/NY-realized-vol
daily-panel infrastructure (v22.186) verbatim for the realized-vol
target; GVZCLS's own level (not change), 1-business-day-lagged, terciled
within each block.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline applied from the first run:
dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range

GVZ_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_gvzcls.csv"
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_gvz_level() -> pd.Series:
    df = pd.read_csv(GVZ_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["GVZCLS"].dropna().sort_index()
    return df.shift(1)  # 1-business-day lag, avoiding same-day lookahead


def build_daily_panel(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date

    ny = full[full["session"] == "new_york"].copy()
    ny["log_ret"] = np.log(ny["close"]).diff()
    ny_rv = ny.groupby("utc_date")["log_ret"].std()

    panel = pd.DataFrame({"ny_rv": ny_rv})
    panel.index = pd.to_datetime(panel.index)
    return panel.sort_index()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))].dropna()
    threshold_lo = block["gvz_level"].quantile(1 / 3)
    threshold_hi = block["gvz_level"].quantile(2 / 3)
    low = block[block["gvz_level"] <= threshold_lo]
    high = block[block["gvz_level"] >= threshold_hi]
    print(f"  n days: {len(block):,}, low-tercile n={len(low):,}, high-tercile n={len(high):,}")
    print(f"  low-tercile mean NY realized vol: {low['ny_rv'].mean():.6f}")
    print(f"  high-tercile mean NY realized vol: {high['ny_rv'].mean():.6f}")

    diff = block_bootstrap_difference(high["ny_rv"].tolist(), low["ny_rv"].tolist(),
                                       block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
    lean = "HIGH GVZ -> LARGER realized vol" if diff.point_estimate > 0 else "HIGH GVZ -> SMALLER realized vol"
    print(f"  diff (high - low): {diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus and GVZ series...")
    full = load_range("2020-01-01", "2025-12-31")
    panel = build_daily_panel(full)
    gvz_level = load_gvz_level()
    panel = panel.join(gvz_level.rename("gvz_level"), how="inner")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether GVZ's own LEVEL predicts forward NY-session realized volatility on XAU/USD.")


if __name__ == "__main__":
    main()
