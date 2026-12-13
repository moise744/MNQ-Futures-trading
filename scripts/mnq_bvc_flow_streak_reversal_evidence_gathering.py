"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.369+)
-- Track B, a second genuinely fresh order-flow-proxy sequence construction
this segment: a BVC (Bulk Volume Classification) SIGNED-VOLUME STREAK
REVERSAL -- distinct from every prior BVC/VPIN construction in this
program:
  - VPIN toxicity LEVEL (v22.160/291/294-295), a MAGNITUDE classifier.
  - Signed-imbalance DIRECTION alone (v22.160/224), tests whether the
    imbalance's own current sign predicts forward return -- never
    whether the imbalance's own sign has just REVERSED after a run.
  - BVC flow-price DISAGREEMENT (v22.369, NULL), tests price vs. flow
    disagreement within a single window -- never flow's own internal
    persistence/reversal dynamics across multiple windows.
  - Every price-streak-reversal construction this program has run
    (v19.2 MARGINAL, MNQ_SMBR1 BLOCKED for a confirmed lookahead flaw,
    v22.234 causal-by-design NULL) counts consecutive PRICE direction,
    never FLOW direction.

This screen asks: after N consecutive non-overlapping 5-minute windows
of same-signed BVC-estimated net order flow (a "flow streak"), does the
very next window's own flow sign FLIPPING predict forward price
direction -- and if so, in which direction? Two named-loser accounts,
both tested with equal seriousness:

SHIFT-CONTINUES (order-flow-shift-precedes-price account): a genuine
reversal in the underlying informed order flow, after it has run one
direction long enough to move real size, is itself informative -- price
should subsequently move in the NEW flow's own direction. Named loser:
traders anchored to the old (now-stale) flow-direction narrative, still
positioned with the prior streak.

FLIP-IS-NOISE (false-flip account): a single window's own flow-sign
flip after an established run is more likely measurement noise (a BVC
proxy artifact, or a single large offsetting print) than a genuine
regime change -- price should instead continue the OLD (pre-flip)
streak direction, i.e. the flip window's own flow reading should be
discounted. Named loser: traders who over-react to a single noisy flow
reading and abandon a still-valid directional position.

Construction: RTH-only, OHLC+volume, MNQ continuous front-month
(roll-adjusted). Per-bar BVC buy fraction = Phi(dP/sigma), sigma = a
causal trailing-50-bar rolling std of 1-min close-to-close changes
(identical convention to v22.160/224/369). Non-overlapping 5-minute
windows, re-starting at each RTH day's own open (identical convention
to v22.369). window_signed_vol = sum over the window's own bars of
(2*buy_frac - 1) * volume; window_flow_dir = sign(window_signed_vol).
A flow streak of length >= MIN_STREAK ends when window_flow_dir
changes sign relative to the immediately preceding run of >= MIN_STREAK
same-signed windows. Fires at the FLIPPING window's own end (fully
causal -- the flip window's own signed volume is already completely
known at its own close; no later window is required to confirm it,
learning directly from the MNQ_SMBR1 retrospective-lookahead lesson,
v22.100). Forward return measured from the flip window's own end, over
the next 5/10/15 minutes, signed onto BOTH the NEW flow direction
(SHIFT-CONTINUES test) and the OLD (pre-flip) streak direction
(FLIP-IS-NOISE test).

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
MIN_STREAK = 3  # >= this many same-signed windows immediately before the flip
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

    rth["min_in_day"] = rth.groupby("trade_date").cumcount()
    rth["window_id"] = rth["trade_date"].astype(str) + "_" + (rth["min_in_day"] // WINDOW_MIN).astype(str)

    grp = rth.groupby("window_id", sort=False)
    win = grp.agg(
        open=("open", "first"),
        close=("close", "last"),
        signed_vol_sum=("signed_vol", "sum"),
        trade_date=("trade_date", "first"),
    )
    win.index = grp.apply(lambda g: g.index[-1])
    win = win.sort_index()
    win["flow_dir"] = np.sign(win["signed_vol_sum"])

    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        win[f"fwd_ret_{h}m"] = win.index.map(fwd)
    return win


def find_flow_streak_flips(win: pd.DataFrame) -> pd.DataFrame:
    """Fully causal: a flip is confirmed at the flipping window's own end,
    using only that window and the already-completed preceding run --
    never requiring any later window's own outcome."""
    flips = []
    for _, day_win in win.groupby("trade_date", sort=False):
        dirs = day_win["flow_dir"].to_numpy()
        run_dir = 0
        run_len = 0
        for i in range(len(dirs)):
            d = dirs[i]
            if d == 0:
                run_dir, run_len = 0, 0
                continue
            if d == run_dir:
                run_len += 1
            else:
                if run_dir != 0 and run_len >= MIN_STREAK:
                    flips.append((day_win.index[i], run_dir, d))
                run_dir, run_len = d, 1
    out = pd.DataFrame(flips, columns=["ts", "old_dir", "new_dir"]).set_index("ts")
    out = out.join(win[[f"fwd_ret_{h}m" for h in FORWARD_HORIZONS_MIN]])
    return out


def run_block(flips: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    print(f"  n flow-streak-flip events: {len(flips):,}")
    if len(flips) < 30:
        print("  too few events, skipping")
        return

    for name, dir_col in [("SHIFT-CONTINUES (forward return continues the NEW flow direction)", "new_dir"),
                          ("FLIP-IS-NOISE (forward return continues the OLD pre-flip streak direction)", "old_dir")]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = flips.dropna(subset=[col])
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

    print("Building 5-minute BVC signed-volume windows...")
    win = build_windows(rth)
    print(f"Total windows: {len(win):,}")

    print(f"Detecting flow-streak flips (min streak length = {MIN_STREAK})...")
    flips = find_flow_streak_flips(win)
    print(f"Total flow-streak-flip events: {len(flips):,}")

    dev = flips[(flips.index.date >= pd.Timestamp(DEV_START).date()) & (flips.index.date <= pd.Timestamp(DEV_END).date())]
    val = flips[(flips.index.date >= pd.Timestamp(VAL_START).date()) & (flips.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A BVC-proxy flow-streak-reversal event (a >=3-window same-signed flow run followed by a")
    print("sign flip) -- never before tested in this program, genuinely fresh BVC/VPIN sequence shape.")


if __name__ == "__main__":
    main()
