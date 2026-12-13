"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.293+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A second, genuinely fresh, academically-grounded, OHLC-ONLY (no volume
needed) microstructure estimator, distinct from Roll's own implied
spread (v22.290-291, decisively validated): the Corwin & Schultz (2012)
high-low spread estimator, "A Simple Way to Estimate Bid-Ask Spreads
from Daily High and Low Prices" (Journal of Finance). Roll's estimator
uses the SERIAL COVARIANCE of consecutive price CHANGES; Corwin-Schultz
instead uses the RATIO of high-low RANGES over two consecutive periods,
exploiting the fact that a period's own high-low range reflects both
true price variance AND the bid-ask bounce, while variance scales with
the length of the interval but the bounce component does not -- a
genuinely different theoretical mechanism and a different data input
(ranges, not serial covariance of point-to-point changes), even though
both are classical OHLC-only spread estimators.

Mechanism (Question A / magnitude only, RESEARCH_RULES.md Sec 6 -- no directional
claim): identical "coiled spring" account already used for Roll's own
estimator -- an elevated Corwin-Schultz implied spread reflects a
genuinely less liquid, more uncertain environment, plausibly predicting
larger forward realized volatility. A secondary, explicitly disclosed
question: does this estimator add genuinely INCREMENTAL information
beyond Roll's own already-validated one, or is it largely redundant
(the same redundancy-check discipline already applied to VXV/VIX,
range-persistence/clustering-ratio, spread-level/range-persistence)?

Construction: RTH-only, pure OHLC. Standard Corwin-Schultz 2-period
estimator: beta = (ln(H_t/L_t))^2 + (ln(H_{t+1}/L_{t+1}))^2; gamma =
(ln(max(H_t,H_{t+1})/min(L_t,L_{t+1})))^2; k1 = 3 - 2*sqrt(2); alpha =
(sqrt(2*beta) - sqrt(beta))/k1 - sqrt(gamma/k1); spread = 2*(exp(alpha)-1)
/(1+exp(alpha)), clipped at 0. Computed causally (the estimate for the
window ending at bar t+1 is only usable starting at bar t+1's own close,
shifted by 1 for use as of bar t+2). Terciled within each block; target
= forward realized volatility at 5/10/15-minute horizons.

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

K1 = 3 - 2 * np.sqrt(2)
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_cs_spread(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    log_h = np.log(rth["high"])
    log_l = np.log(rth["low"])

    def per_day(g: pd.DataFrame) -> pd.Series:
        h, l = g["log_h"], g["log_l"]
        h_next, l_next = h.shift(-1), l.shift(-1)
        beta = (h - l) ** 2 + (h_next - l_next) ** 2
        hh = pd.concat([h, h_next], axis=1).max(axis=1)
        ll = pd.concat([l, l_next], axis=1).min(axis=1)
        gamma = (hh - ll) ** 2
        alpha = (np.sqrt(2 * beta) - np.sqrt(beta)) / K1 - np.sqrt(gamma / K1)
        spread = 2 * (np.exp(alpha) - 1) / (1 + np.exp(alpha))
        spread = spread.clip(lower=0)
        # the estimate uses bars t and t+1; it is only fully known once bar
        # t+1 has closed, i.e. usable as of bar t+1 itself, then shift(1)
        # more for a strictly-causal reference at bar t+2 (no lookahead)
        return spread.shift(2)

    tmp = pd.DataFrame({"log_h": log_h, "log_l": log_l, "trade_date": rth["trade_date"]})
    cs = tmp.groupby("trade_date", group_keys=False).apply(per_day)
    return cs


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    cs_spread = compute_cs_spread(rth)
    log_ret = np.log(rth["close"]).diff()
    panel = pd.DataFrame({"cs_spread": cs_spread})
    for h in FORWARD_HORIZONS_MIN:
        if h > 1:
            fwd_vol = log_ret.shift(-h + 1).rolling(h).std().shift(-(h - 1))
        else:
            fwd_vol = log_ret.shift(-1).abs()
        panel[f"fwd_vol_{h}"] = fwd_vol
    return panel.dropna()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index.date >= pd.Timestamp(start).date()) & (panel.index.date <= pd.Timestamp(end).date())]
    lo = block["cs_spread"].quantile(1 / 3)
    hi = block["cs_spread"].quantile(2 / 3)
    low_g = block[block["cs_spread"] <= lo]
    high_g = block[block["cs_spread"] >= hi]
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
    print("Tests Corwin & Schultz's (2012) OHLC-only high-low spread estimator -- Question A only.")


if __name__ == "__main__":
    main()
