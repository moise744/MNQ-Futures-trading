"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.368+)
-- Track B, an order-flow-proxy sequence construction: a BVC (Bulk
Volume Classification) FLOW-PRICE DISAGREEMENT event -- a 5-minute
window whose own NET PRICE change disagrees in sign with its own
NET ESTIMATED SIGNED VOLUME (aggressor buy-minus-sell volume, via the
already-validated BVC methodology, v22.160/224) -- genuinely distinct
from every prior BVC/VPIN construction (VPIN toxicity level, v22.160,
a MAGNITUDE classifier; signed-imbalance DIRECTION, v22.160/224, tests
the imbalance's own sign predicting forward return, never whether the
imbalance's own sign DISAGREES with the concurrent PRICE change) and
from the already-parked real-MBO order-flow/price-disagreement lead
(v21.2, PARKED, required actual MBO data) -- this uses the OHLC+volume
BVC proxy instead, making the same underlying question testable without
reopening MBO.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: PRICE-WINS account -- the printed price change is the
"real" signal despite an estimated flow disagreement (the BVC proxy is
noisy/imperfect), so forward return should continue the window's own
PRICE direction. FLOW-WINS account -- a window where price rose (fell)
on estimated net-SELLING (net-BUYING) volume is a genuine "weak
rally"/"weak decline" signature (Wyckoff-adjacent): the printed price
change was misleading, and the underlying flow's own direction is the
more informative signal, so forward return should continue the FLOW's
own direction (i.e., reverse the printed price change).

Construction: RTH-only, OHLC+volume. Per-bar BVC buy fraction =
Phi(dP / sigma), sigma = a causal trailing-50-bar rolling std of 1-min
close-to-close changes (identical convention to v22.160/224), shifted
so no lookahead. Non-overlapping 5-minute windows; window_price_ret =
log(close_end) - log(open_start); window_signed_vol = sum over the
window's own bars of (2*buy_frac - 1) * volume. Disagreement event =
sign(window_price_ret) != sign(window_signed_vol), both nonzero. Forward
return measured from the window's own END, over the NEXT 5/10/15
minutes, signed onto PRICE's own direction (PRICE-WINS test) and the
FLOW's own direction (FLOW-WINS test).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy.stats import norm

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

WINDOW_MIN = 5
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_windows(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dP = rth["close"].diff()
    sigma = dP.rolling(50, min_periods=50).std().shift(1)
    z = dP / sigma
    buy_frac = norm.cdf(z.fillna(0))
    rth["signed_vol"] = (2 * buy_frac - 1) * rth["volume"]

    # non-overlapping 5-minute windows within each RTH day, re-starting at each day's own open
    rth["min_in_day"] = rth.groupby("trade_date").cumcount()
    rth["window_id"] = rth["trade_date"].astype(str) + "_" + (rth["min_in_day"] // WINDOW_MIN).astype(str)

    grp = rth.groupby("window_id", sort=False)
    win = grp.agg(
        open=("open", "first"),
        close=("close", "last"),
        signed_vol_sum=("signed_vol", "sum"),
        trade_date=("trade_date", "first"),
    )
    win.index = grp.apply(lambda g: g.index[-1])  # timestamp of the window's own final (last-observed) bar
    win["price_ret"] = np.log(win["close"]) - np.log(win["open"])
    win = win.sort_index()

    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        win[f"fwd_ret_{h}m"] = win.index.map(fwd)
    return win


def run_block(win: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    price_dir = np.sign(win["price_ret"])
    flow_dir = np.sign(win["signed_vol_sum"])
    disagree = (price_dir != flow_dir) & (price_dir != 0) & (flow_dir != 0)
    events = win[disagree].copy()
    events["price_dir"] = price_dir[disagree]
    events["flow_dir"] = flow_dir[disagree]
    print(f"  n flow-price disagreement events: {len(events):,}  (of {len(win):,} windows)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, dir_col in [("PRICE-WINS (continues the window's own printed direction)", "price_dir"),
                          ("FLOW-WINS (continues the estimated signed-volume direction)", "flow_dir")]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub[dir_col]).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building 5-minute BVC flow-price disagreement windows...")
    win = build_windows(rth)
    print(f"Total windows: {len(win):,}")

    dev = win[(win.index.date >= pd.Timestamp(DEV_START).date()) & (win.index.date <= pd.Timestamp(DEV_END).date())]
    val = win[(win.index.date >= pd.Timestamp(VAL_START).date()) & (win.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A BVC-proxy flow-price disagreement (5-min window price direction vs. estimated signed")
    print("volume direction) -- never before tested in this program, a proxy for a parked MBO lead.")


if __name__ == "__main__":
    main()
