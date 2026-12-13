"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
an OHLC+options screen testing SqueezeMetrics' own DIX (Dark Index) as a
PRIMARY directional predictor of MNQ's own forward return -- genuinely
distinct in mechanism and construction from the GEX-regime screen
(mnq_gex_regime_intraday_momentum_evidence_gathering.py, RESEARCH_RULES.md v20.3,
NULL): GEX measures dealer gamma exposure (a volatility/hedging-flow
mechanism), while DIX measures the fraction of consolidated-tape volume
executed in dark pools that SqueezeMetrics classifies as buyer-initiated --
a buying-PRESSURE mechanism, not a hedging mechanism. SqueezeMetrics'
own published claim is that elevated DIX reflects "smart money"
accumulation off-exchange and has historically preceded broad-market
strength -- a specific, publicly stated directional claim, tested here
fresh on MNQ's own price action per Part II Sec II.11 (never assumed to
transfer from SPX, which is what the DIX series itself is computed on).

Mechanism, named loser (Part II Sec II.6): if DIX genuinely captures
informed institutional buying pressure executed away from the visible
order book (to avoid signaling/price impact), then elevated DIX should
predict subsequent upward drift as that buying pressure eventually shows
up in (or continues to support) the visible market -- with participants
selling into dark-pool-informed accumulation the structurally losing side.
Tested for both continuation of that claimed relationship and its
opposite (contrarian/reversal), neither assumed in advance.

Disclosed limitation: DIX is computed on S&P 500 (SPX) dark-pool volume,
not Nasdaq-100/MNQ-specific volume -- used here as a broad-market,
cross-asset proxy for institutional buying pressure (S&P 500 and
Nasdaq-100 are highly correlated, overlapping large-cap universes), not
as a literal MNQ-specific measure. Explicitly labeled OHLC+options
(Part I Sec 3).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start: dev 2020-2022,
validation 2023-2025 (DIX data covers 2011-2026, no coverage limitation).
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

DIX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "squeezemetrics_dix_gex.csv"
RTH_START, RTH_END = "09:30", "16:00"
ROLL_WINDOW_DAYS = 60
FORWARD_HORIZONS_DAYS = [1, 3, 5]  # trading days: next day, next ~week-minus-2, next week
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def load_dix() -> pd.Series:
    dix = pd.read_csv(DIX_PATH)
    dix["date"] = pd.to_datetime(dix["date"])
    dix = dix.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return dix.set_index("date")["dix"]


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = daily.dropna(subset=["dix_z"])
    print(f"  n days with valid DIX z-score: {len(sub):,}")
    for h in FORWARD_HORIZONS_DAYS:
        col = f"fwd_ret_{h}d"
        s = sub.dropna(subset=[col])
        if len(s) < 30:
            print(f"    horizon={h}d: too few obs (n={len(s)}), skipping")
            continue
        res = block_bootstrap_correlation(s["dix_z"].tolist(), s[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "BULLISH (matches SqueezeMetrics' own claim)" if res.point_estimate > 0 else "BEARISH/CONTRARIAN"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}d: n={len(s):,}, r={res.point_estimate:+.4f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = rth.groupby(rth.index.date)["close"].last()
    daily_close.index = pd.to_datetime(daily_close.index)
    daily_close = daily_close.sort_index()
    print(f"  {len(daily_close):,} daily closes, {daily_close.index.min()} .. {daily_close.index.max()}")

    print("Loading DIX (SqueezeMetrics, SPX dark-pool buying-pressure ratio)...")
    dix = load_dix()

    daily = pd.DataFrame(index=daily_close.index)
    daily["close"] = daily_close
    daily["dix_prior"] = prior_value(dix, daily.index)  # strictly-before value, causal
    daily["dix_z"] = (daily["dix_prior"] - daily["dix_prior"].rolling(ROLL_WINDOW_DAYS).mean()) / daily["dix_prior"].rolling(ROLL_WINDOW_DAYS).std()

    log_close = np.log(daily["close"])
    for h in FORWARD_HORIZONS_DAYS:
        daily[f"fwd_ret_{h}d"] = log_close.shift(-h) - log_close

    dev = daily[(daily.index.date >= pd.Timestamp(DEV_START).date()) & (daily.index.date <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index.date >= pd.Timestamp(VAL_START).date()) & (daily.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+options screen (Part I Sec 3, v20.0). DIX is SPX-computed, used as a broad-market proxy")
    print("for MNQ, disclosed explicitly. Split-sample discipline (Part I Sec 10): only described as")
    print("encouraging if BOTH blocks independently show the SAME sign and clear significance.")


if __name__ == "__main__":
    main()
