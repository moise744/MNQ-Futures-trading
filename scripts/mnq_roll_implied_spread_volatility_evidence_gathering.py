"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.289+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, academically-grounded, OHLC-ONLY (no volume needed)
microstructure estimator never used anywhere in this program: Roll's
(1984) implied effective bid-ask spread, estimated purely from the
serial covariance of consecutive price changes: spread_hat = 2 *
sqrt(max(0, -Cov(dP_t, dP_{t-1}))). The classical bid-ask-bounce account
gives consecutive price changes a NEGATIVE serial covariance purely from
mechanical bouncing between the bid and ask, with the covariance's own
magnitude directly informative about the effective spread -- a genuinely
different data channel from every volume-based liquidity/toxicity proxy
already used in this program (VPIN, the activity-clustering ratio,
overnight volume) since it requires no volume data at all, making it
directly, cleanly applicable to any OHLC-only instrument.

Mechanism (Question A / magnitude only, RESEARCH_RULES.md Sec 6 -- no directional
claim): an elevated ROLL-IMPLIED spread reflects a genuinely less liquid,
more uncertain trading environment (wider effective transaction costs,
more aggressive price discovery via bid-ask bouncing) -- plausibly a
precursor to, or coincident indicator of, larger subsequent realized
price moves, the same "coiled spring" account already validated via
several independent data channels this program has used (overnight
range/volume, VPIN, activity-clustering ratio).

Construction: RTH-only, pure OHLC (no volume). Trailing 20-bar rolling
covariance of consecutive 1-minute close-to-close price changes,
computed per-day (no cross-day contamination), shifted by one bar so the
current bar's own change never contaminates its own reference window.
Roll spread estimate terciled within each block; target = forward
realized volatility (std of log returns) at 5/10/15-minute horizons.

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
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

ROLL_WINDOW = 20
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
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
    roll_spread = 2 * np.sqrt(np.clip(-cov_by_day, 0, None))

    log_ret = np.log(rth["close"]).diff()
    fwd_vol = {}
    for h in FORWARD_HORIZONS_MIN:
        fwd_vol[h] = log_ret.shift(-h + 1).rolling(h).std().shift(-(h - 1)) if h > 1 else log_ret.shift(-1).abs()

    panel = pd.DataFrame({"roll_spread": roll_spread})
    for h in FORWARD_HORIZONS_MIN:
        panel[f"fwd_vol_{h}"] = fwd_vol[h]
    panel["trade_date"] = rth["trade_date"]
    return panel.dropna()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index.date >= pd.Timestamp(start).date()) & (panel.index.date <= pd.Timestamp(end).date())]
    lo = block["roll_spread"].quantile(1 / 3)
    hi = block["roll_spread"].quantile(2 / 3)
    low_g = block[block["roll_spread"] <= lo]
    high_g = block[block["roll_spread"] >= hi]
    print(f"  n bars: {len(block):,}, low-tercile n={len(low_g):,}, high-tercile n={len(high_g):,}")

    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_vol_{h}"
        res = block_bootstrap_difference(high_g[col].dropna().tolist(), low_g[col].dropna().tolist(),
                                          block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: high_mean={high_g[col].mean():.6f}, low_mean={low_g[col].mean():.6f}, "
              f"diff={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    panel = build_panel(rth)
    print(f"Total qualifying bars: {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests Roll's (1984) OHLC-only implied spread estimator as a magnitude classifier --")
    print("Question A only, no directional claim.")


if __name__ == "__main__":
    main()
