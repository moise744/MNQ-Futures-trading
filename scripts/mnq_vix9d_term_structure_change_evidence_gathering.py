"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.40+) --
a genuinely distinct cut of the VIX9D/VIX term-structure data from the
already-tested LEVEL screen (v20.12, NULL): the day-over-day CHANGE
(velocity) in the term-structure ratio, rather than its level. A rapid
SHIFT toward inversion (near-term implied vol jumping relative to
medium-term) is a qualitatively different signal from simply "the ratio
is currently inverted" -- it specifically captures an acute, fresh
re-pricing of near-term risk, which the level alone conflates with
already-stale, slow-moving inversion episodes.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: a sharp INCREASE in the ratio (near-term fear escalating
faster than medium-term) could predict CONTINUED weakness (a genuine,
still-unfolding risk event that slow-to-react participants underprice)
-- or a near-term REBOUND (an acute fear spike is often an overreaction
that normalizes quickly, the volatility-risk-premium account already
used for the level screen). A sharp DECREASE (near-term fear resolving
faster than medium-term) is the symmetric case.

Disclosed data-coverage limitation (unchanged from v20.12): VIX9D only
covers 2020-01 through 2023-12 -- no 2024-2025 data. Same within-window
split as v20.12: dev 2020-2021, validation 2022-2023, narrower and
lower-power than this program's own usual convention.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Explicitly labeled
OHLC+options (Part I Sec 3). Reuses `load_series`/`prior_value`/`to_rth`
from the already-verified v20.12 infrastructure (Part II Sec II.8).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from mnq_vix9d_term_structure_evidence_gathering import load_series, to_rth
from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import prior_value

VIX9D_PATH = Path(__file__).resolve().parent.parent / "data" / "vix9d" / "vix9d_daily_2020_2023.csv"
VIX_PATH = Path(__file__).resolve().parent.parent / "data" / "vix" / "vix_daily_2020_2023.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2023-12-31"


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = daily.dropna(subset=["ts_ratio_change"])
    print(f"  n days with valid term-structure CHANGE: {len(sub):,}")
    for h in FORWARD_HORIZONS_DAYS:
        col = f"fwd_ret_{h}d"
        s = sub.dropna(subset=[col])
        if len(s) < 30:
            print(f"    horizon={h}d: too few obs (n={len(s)}), skipping")
            continue
        res = block_bootstrap_correlation(s["ts_ratio_change"].tolist(), s[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "rising inversion -> CONTINUED weakness" if res.point_estimate < 0 else "rising inversion -> REBOUND"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}d: n={len(s):,}, r={res.point_estimate:+.4f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(start=pd.Timestamp(DEV_START).date(), end=pd.Timestamp(VAL_END).date(), roll_adjust=True)
    rth = to_rth(full)
    daily_close = rth.groupby(rth.index.date)["close"].last()
    daily_close.index = pd.to_datetime(daily_close.index)
    daily_close = daily_close.sort_index()
    print(f"  {len(daily_close):,} daily closes, {daily_close.index.min()} .. {daily_close.index.max()}")

    print("Loading VIX9D and VIX (30-day)...")
    vix9d = load_series(VIX9D_PATH, "vix9d_close")
    vix = load_series(VIX_PATH, "vix_close")
    ts_ratio_raw = vix9d / vix
    ts_ratio_change_raw = ts_ratio_raw.diff(1)  # day-over-day change in the term-structure ratio
    print(f"  VIX9D/VIX coverage: {ts_ratio_raw.index.min()} .. {ts_ratio_raw.index.max()}, n={len(ts_ratio_raw)}")

    daily = pd.DataFrame(index=daily_close.index)
    daily["close"] = daily_close
    daily["ts_ratio_change"] = prior_value(ts_ratio_change_raw, daily.index)  # strictly-before value, causal

    log_close = np.log(daily["close"])
    for h in FORWARD_HORIZONS_DAYS:
        daily[f"fwd_ret_{h}d"] = log_close.shift(-h) - log_close

    dev = daily[(daily.index.date >= pd.Timestamp(DEV_START).date()) & (daily.index.date <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index.date >= pd.Timestamp(VAL_START).date()) & (daily.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+options screen (Part I Sec 3), a distinct cut (day-over-day CHANGE, not level) of the")
    print("already-tested VIX9D/VIX term-structure ratio (v20.12, NULL for the level). Same disclosed")
    print("2020-2023-only coverage limitation and narrower dev/validation split.")


if __name__ == "__main__":
    main()
