"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
an OHLC+options screen testing the VIX9D/VIX term-structure ratio (near-
term vs. standard-tenor implied volatility) as a primary directional
predictor of MNQ's own forward return -- a genuinely distinct construction
from every other options-based screen this cycle (GEX measures dealer
gamma exposure; DIX measures dark-pool buying pressure; COT/VIX-futures
positioning measure speculative positioning; this measures the SHAPE of
the volatility term structure itself, a classic stress/complacency
signal in options-trading practice: VIX9D > VIX ("term-structure
inversion" or "backwardation") reflects acute near-term uncertainty
exceeding medium-term uncertainty, historically associated with market
stress episodes; VIX9D < VIX ("contango," the normal state) reflects
routine near-term calm relative to the medium term).

Disclosed data-coverage limitation: unlike GEX/DIX/COT (which cover the
full 2020-2025 window), the VIX9D series only covers 2020-01 through
2023-12 (confirmed fresh, matching the VIX 30-day series' own identical
range) -- no 2024-2025 data exists for this specific series. This screen
therefore uses a within-window split (dev 2020-2021, validation 2022-2023)
rather than this program's own usual 2020-2022/2023-2025 convention,
explicitly disclosed as a narrower, lower-power test than the other
options screens this cycle.

Mechanism, named loser (Part II Sec II.6): if term-structure inversion
(VIX9D > VIX) genuinely reflects acute near-term stress, it could predict
CONTINUED downside/elevated volatility over the following days (investors
who dismiss the inversion as noise are the losing side) -- or, per the
volatility risk premium literature, an already-elevated near-term fear
reading could instead predict a near-term REBOUND (fear is often
overpriced at the moment of peak inversion, and inversions historically
resolve quickly) -- with panic-sellers at the point of maximum inversion
the losing side instead. Both tested, neither assumed.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Explicitly labeled
OHLC+options (Part I Sec 3).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import prior_value

VIX9D_PATH = Path(__file__).resolve().parent.parent / "data" / "vix9d" / "vix9d_daily_2020_2023.csv"
VIX_PATH = Path(__file__).resolve().parent.parent / "data" / "vix" / "vix_daily_2020_2023.csv"
RTH_START, RTH_END = "09:30", "16:00"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2023-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def load_series(path: Path, col: str) -> pd.Series:
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.tz_convert("America/New_York").dt.normalize().dt.tz_localize(None)
    df = df.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return df.set_index("date")[col]


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = daily.dropna(subset=["ts_ratio"])
    print(f"  n days with valid term-structure ratio: {len(sub):,}")
    for h in FORWARD_HORIZONS_DAYS:
        col = f"fwd_ret_{h}d"
        s = sub.dropna(subset=[col])
        if len(s) < 30:
            print(f"    horizon={h}d: too few obs (n={len(s)}), skipping")
            continue
        res = block_bootstrap_correlation(s["ts_ratio"].tolist(), s[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "inversion -> CONTINUED weakness" if res.point_estimate < 0 else "inversion -> REBOUND"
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
    print(f"  VIX9D/VIX coverage: {ts_ratio_raw.index.min()} .. {ts_ratio_raw.index.max()}, n={len(ts_ratio_raw)}")

    daily = pd.DataFrame(index=daily_close.index)
    daily["close"] = daily_close
    daily["ts_ratio"] = prior_value(ts_ratio_raw, daily.index)  # strictly-before value, causal

    log_close = np.log(daily["close"])
    for h in FORWARD_HORIZONS_DAYS:
        daily[f"fwd_ret_{h}d"] = log_close.shift(-h) - log_close

    dev = daily[(daily.index.date >= pd.Timestamp(DEV_START).date()) & (daily.index.date <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index.date >= pd.Timestamp(VAL_START).date()) & (daily.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+options screen (Part I Sec 3). VIX9D data covers only 2020-2023 (disclosed limitation) --")
    print("dev/validation split is 2020-2021/2022-2023, narrower and lower-power than this program's own")
    print("usual 2020-2022/2023-2025 convention. Split-sample discipline (Part I Sec 10) still applies.")


if __name__ == "__main__":
    main()
