"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.331+)
-- Track B, continuing fresh mechanism-inventory hunting after the
reference-level activity-regime filter recipe was found exhausted (0/4,
v22.327-330) and a first Roll-spread conditioning attempt (daily
resolution, on the multi-day-extreme intraday candidate) also came back
NULL (v22.331, ordering flip).

Applies the intraday, bar-resolution Roll (1984) implied illiquidity
estimator (already validated as a magnitude classifier, v22.290-291) as a
conditioning variable on the swing-structure-break candidate (Phase B
screen 1, v19.6/19.7/19.8 -- MARGINAL after its own year-by-year
downgrade; a real reclaim/fade effect concentrated substantially in 2020,
with a 6/6-year sign-consistency check significant at 10m). Genuinely
distinct from every conditioning variable already tried on this exact
candidate: level AGE (v22.74, NULL, ordering-flip), realized-VOLATILITY
regime (v19.15, MARGINAL, dev-only concentration, no validation pass).
Roll-implied illiquidity has never been tried on it.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-illiquidity account -- a swing-structure break occurring
while the effective bid-ask spread is genuinely wide (thin two-sided
liquidity, mechanical bid-ask bouncing) is more likely a stop-hunt/
liquidity-grab that reverts once real liquidity returns, favoring a
STRONGER reclaim/fade. LOW-illiquidity account -- a break occurring in a
genuinely liquid, efficient environment more likely reflects a real
shift in local structure, favoring continuation (or at least a WEAKER
reclaim/fade).

Construction: reuses the frozen swing-structure-break event population
verbatim (K=3 fractal, confirmation-lagged, re-arming); reuses the
already-validated intraday Roll-spread bar-level construction verbatim
(20-bar trailing rolling covariance of consecutive close-to-close price
changes, per-day, shifted by one bar -- no lookahead), terciled within
each block.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth, build_signal, SWING_K

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
ROLL_WINDOW = 20
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_roll_spread(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dP = rth["close"].diff()
    dP_prior = dP.shift(1)

    def roll_cov(g: pd.DataFrame) -> pd.Series:
        a = g["dP"]
        b = g["dP_prior"]
        cov = a.rolling(ROLL_WINDOW, min_periods=ROLL_WINDOW).cov(b)
        return cov.shift(1)  # strictly-prior-bars-only, no lookahead

    tmp = pd.DataFrame({"dP": dP, "dP_prior": dP_prior, "trade_date": rth["trade_date"]})
    cov_by_day = tmp.groupby("trade_date", group_keys=False).apply(roll_cov)
    rth["roll_spread"] = 2 * np.sqrt(np.clip(-cov_by_day, 0, None))
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[(df["break_dir"] != 0) & df["roll_spread"].notna()].copy()
    print(f"  n swing-structure-break events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    lo = events["roll_spread"].quantile(1 / 3)
    hi = events["roll_spread"].quantile(2 / 3)

    for name, mask in [("LOW illiquidity (efficient)", events["roll_spread"] <= lo),
                        ("MID illiquidity", (events["roll_spread"] > lo) & (events["roll_spread"] < hi)),
                        ("HIGH illiquidity (dislocation)", events["roll_spread"] >= hi)]:
        sub = events.loc[mask]
        print(f"  -- {name} (n={len(sub):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_signed_{h}m"
            sub_h = sub.dropna(subset=[col])
            if len(sub_h) < 15:
                print(f"    horizon={h}m: too few obs (n={len(sub_h)}), skipping")
                continue
            ys = sub_h[col].to_numpy()
            res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "CONFIRMS (continuation)" if res.point_estimate > 0 else "CONTRADICTS (reclaim/fade)"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(sub_h):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print(f"Building swing-structure-break signal (K={SWING_K}) and intraday Roll-spread series...")
    sig = build_signal(rth)
    sig = add_roll_spread(sig)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Intraday Roll-implied illiquidity, applied for the first time as a conditioning variable")
    print("on the swing-structure-break candidate.")


if __name__ == "__main__":
    main()
