"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.250+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): a fresh conditioning of the XAU/USD
track's own very first Discovery-phase screen (extreme-move reversal,
v20.8, MARGINAL) using the just-validated GVZ magnitude classifier
(v22.249, PROMISING/EXPLORATORY) -- a genuinely new regime variable
never used as a conditioning dimension on this base candidate before
(distinct from the already-tested session-comparison conditioning,
v20.16, also MARGINAL). Not a rescue of the closed MARGINAL result --
an independently-motivated new question about WHICH regime the effect
concentrates in, pre-registered before results are seen, both regimes
reported regardless of outcome (Part I Sec 12).

Mechanism, named loser (Part II Sec II.6): HIGH-GVZ (elevated gold
-options fear/hedging demand) plausibly reflects a genuinely more
fragile, exhaustion-prone market state where an extreme short-term move
is more likely a blow-off that reverses; LOW-GVZ (calm, complacent
conditions) plausibly reflects a market where an extreme move is more
likely to reflect genuine, still-unfolding information that continues.
Both regimes tested with equal seriousness, no direction assumed for
either.

Construction: reuses the identical frozen `build_ny_5min`/`build_signal`
construction from the parent screen verbatim (v20.8); GVZCLS's own
level, 1-business-day-lagged, terciled within each block; only the
HIGH and LOW terciles (not MID) compared, matching this program's own
established terciled-conditioning convention.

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

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range
from xauusd_phaseA_extreme_move_reversal_evidence_gathering import build_ny_5min, build_signal

GVZ_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_gvzcls.csv"
FORWARD_HORIZONS_BARS = [1, 2, 3]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_gvz_level() -> pd.Series:
    df = pd.read_csv(GVZ_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["GVZCLS"].dropna().sort_index()
    return df.shift(1)


def run_block(ny: pd.DataFrame, gvz_level: pd.Series, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    valid = ny.dropna(subset=["z"]).copy()
    valid["date"] = pd.to_datetime(valid["timestamp"].dt.date)
    gvz_aligned = gvz_level.reindex(valid["date"], method="ffill").to_numpy()
    valid["gvz"] = gvz_aligned

    lo_thresh = valid["z"].quantile(0.10)
    hi_thresh = valid["z"].quantile(0.90)
    extreme = valid[(valid["z"] <= lo_thresh) | (valid["z"] >= hi_thresh)].dropna(subset=["gvz"]).copy()
    extreme["move_dir"] = np.sign(extreme["z"])
    print(f"  n extreme-decile bars with GVZ available: {len(extreme):,}")

    gvz_lo = extreme["gvz"].quantile(1 / 3)
    gvz_hi = extreme["gvz"].quantile(2 / 3)
    low_gvz = extreme[extreme["gvz"] <= gvz_lo]
    high_gvz = extreme[extreme["gvz"] >= gvz_hi]
    print(f"  LOW-GVZ tercile n={len(low_gvz):,}, HIGH-GVZ tercile n={len(high_gvz):,}")

    for name, sub_full in [("LOW-GVZ", low_gvz), ("HIGH-GVZ", high_gvz)]:
        for h in FORWARD_HORIZONS_BARS:
            col = f"fwd_ret_{h}"
            sub = sub_full.dropna(subset=[col])
            if len(sub) < 50:
                print(f"    [{name:>9}] {h*5}m: too few obs (n={len(sub)}), skipping")
                continue
            res = block_bootstrap_correlation(sub["move_dir"].tolist(), sub[col].tolist(),
                                               block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            mean_signed = (sub["move_dir"] * sub[col]).mean()
            interp = "CONTINUATION" if mean_signed > 0 else "REVERSAL"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    [{name:>9}] {h*5}m: n={len(sub):,}, r={res.point_estimate:+.4f}, "
                  f"mean_signed_ret={mean_signed:+.6f} [{interp}], p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus and GVZ series...")
    df = load_range(DEV_START, VAL_END)
    ny = build_ny_5min(df)
    sig_df = build_signal(ny)
    gvz_level = load_gvz_level()

    dev = sig_df[(sig_df["timestamp"] >= pd.Timestamp(DEV_START, tz="UTC")) &
                 (sig_df["timestamp"] <= pd.Timestamp(DEV_END, tz="UTC") + pd.Timedelta(days=1))]
    val = sig_df[(sig_df["timestamp"] >= pd.Timestamp(VAL_START, tz="UTC")) &
                 (sig_df["timestamp"] <= pd.Timestamp(VAL_END, tz="UTC") + pd.Timedelta(days=1))]

    run_block(dev, gvz_level, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, gvz_level, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether GVZ regime (the newly-validated magnitude classifier, v22.249) discriminates")
    print("the XAU/USD track's own first screen's extreme-move-reversal effect (v20.8, MARGINAL).")


if __name__ == "__main__":
    main()
