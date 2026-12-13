"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.2+) --
the second ACTIVE-list mechanism-inventory candidate under the v21.0
reframing (Part I Sec 25): **breakout -> absorption -> failure**, using
a volume-based absorption proxy (genuine, exchange-reported MNQ volume,
Part I Sec 3 -- "MNQ volume... may be used freely") rather than order
flow, since MBO data is deprioritized (Sec 3, v21.2).

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP ->
SCALP -> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = a recent N-bar (20)
trading range exists. EVENT = price breaks out of that range (close
beyond the 20-bar high/low). MICROSTRUCTURE REACTION = ABSORPTION --
the breakout occurs on unusually HIGH volume (top tercile of a causal
volume ratio) yet price fails to make further progress beyond the
breakout's own initial extreme over the next few bars -- heavy volume
consumed without continued range expansion, the OHLC-volume analogue of
an order-flow absorption signature. ENTRY = fade the breakout once
absorption is confirmed. STOP = beyond the breakout's own extreme (a
natural, structurally-derived level). SCALP = real point-value MAE/MFE,
built in from the start per Sec 15's own new standard.

Mechanism, named loser (Part II Sec II.6): a breakout accompanied by
genuinely heavy volume that nonetheless fails to extend plausibly
reflects a large passive counterparty absorbing the breakout's own
aggressive flow (a resting institutional order, or profit-taking against
a crowded breakout trade) -- breakout-chasers who entered expecting
continuation are the structurally forced/wrong-footed counterparty once
the absorption becomes evident and price reverts.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
0/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Data scope: OHLC+volume (Part I Sec 3 labeling
discipline -- MNQ volume, exchange-reported, used freely but explicitly
labeled, never silently merged with a pure-OHLC finding), RTH only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
RANGE_WINDOW_BARS = 20
VOLUME_AVG_WINDOW_MIN = 20 * 390  # ~20 trading days of RTH minutes, causal
FOLLOWTHROUGH_BARS = 3  # how soon absorption is judged: does price extend within this many bars?
MAE_MFE_HORIZON_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])

    roll_high = df["high"].rolling(RANGE_WINDOW_BARS).max()
    roll_low = df["low"].rolling(RANGE_WINDOW_BARS).min()

    # Causal volume-ratio normalizer, shifted so the current bar never contributes to its own baseline.
    df["vol_avg"] = df["volume"].rolling(VOLUME_AVG_WINDOW_MIN, min_periods=390).mean().shift(1)
    df["vol_ratio"] = df["volume"] / df["vol_avg"]

    close = df["close"]
    up_break = (close > roll_high.shift(1))
    down_break = (close < roll_low.shift(1))
    # First breakout per "cycle": re-arm once the rolling range itself changes materially -- simplest
    # robust proxy: only count a breakout if the PRIOR bar was not already beyond the same level
    # (avoids counting the same sustained move as a new breakout every single bar).
    up_break_first = up_break & ~(close.shift(1) > roll_high.shift(2))
    down_break_first = down_break & ~(close.shift(1) < roll_low.shift(2))

    df["break_dir"] = 0
    df.loc[up_break_first, "break_dir"] = 1
    df.loc[down_break_first, "break_dir"] = -1

    # Follow-through: net progress over the next FOLLOWTHROUGH_BARS bars beyond the breakout bar's
    # own close, signed onto break direction. Measured only at actual breakout bars.
    fwd_ft = df["log_close"].shift(-FOLLOWTHROUGH_BARS) - df["log_close"]
    df["followthrough_signed"] = fwd_ft * df["break_dir"]

    return df


def compute_mae_mfe(rth: pd.DataFrame, events: pd.DataFrame, entry_offset: int) -> pd.DataFrame:
    """entry_offset: bars after the breakout bar at which the fade entry actually occurs (the
    confirmation bar, FOLLOWTHROUGH_BARS after breakout)."""
    highs, lows, closes = rth["high"], rth["low"], rth["close"]
    idx = rth.index
    n = len(idx)
    idx_pos = {ts: i for i, ts in enumerate(idx)}

    mfe_list, mae_list = [], []
    for ts, row in events.iterrows():
        base_pos = idx_pos.get(ts)
        if base_pos is None:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        entry_pos = base_pos + entry_offset
        if entry_pos >= n:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        entry_price = closes.iloc[entry_pos]
        end_pos = min(entry_pos + MAE_MFE_HORIZON_MIN, n - 1)
        window_high = highs.iloc[entry_pos + 1:end_pos + 1]
        window_low = lows.iloc[entry_pos + 1:end_pos + 1]
        if len(window_high) == 0:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        fade_dir = -row["break_dir"]  # entering AGAINST the breakout
        if fade_dir == 1:
            mfe = window_high.max() - entry_price
            mae = entry_price - window_low.min()
        else:
            mfe = entry_price - window_low.min()
            mae = window_high.max() - entry_price
        mfe_list.append(mfe); mae_list.append(mae)
    events = events.copy()
    events["mfe_points"] = mfe_list
    events["mae_points"] = mae_list
    return events


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    breaks = df[df["break_dir"] != 0].dropna(subset=["vol_ratio", "followthrough_signed"])
    print(f"  n breakouts total: {len(breaks):,}")

    vol_thresh = breaks["vol_ratio"].quantile(2 / 3)
    high_vol = breaks[breaks["vol_ratio"] >= vol_thresh]
    absorption = high_vol[high_vol["followthrough_signed"] <= 0]
    print(f"  high-volume breakouts (top tercile): {len(high_vol):,}")
    print(f"  absorption events (high volume + no follow-through within {FOLLOWTHROUGH_BARS} bars): {len(absorption):,}")

    if len(absorption) < 30:
        print("  too few events, skipping")
        return

    log_close = df["log_close"]
    for h in [5, 10, 15]:
        fwd = log_close.shift(-(h + FOLLOWTHROUGH_BARS)) - log_close.shift(-FOLLOWTHROUGH_BARS)
        sub_fwd = fwd.reindex(absorption.index).dropna()
        e = absorption.loc[sub_fwd.index]
        signed = sub_fwd * (-e["break_dir"])  # fade
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m (from confirmation bar): n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}]")

    events_mae_mfe = compute_mae_mfe(df, absorption, FOLLOWTHROUGH_BARS).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min horizon from confirmation, n={len(events_mae_mfe):,}):")
    print(f"    MFE: mean={mfe_mean:.3f} median={events_mae_mfe['mfe_points'].median():.3f}")
    print(f"    MAE: mean={mae_mean:.3f} median={events_mae_mfe['mae_points'].median():.3f}")
    print(f"    MFE/MAE ratio (mean/mean): {ratio:.3f}")
    favorable = ((events_mae_mfe["mfe_points"] >= 2.0) & (events_mae_mfe["mae_points"] < 1.0)).mean()
    print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%} of trades")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+volume screen (Part I Sec 3 labeling discipline). Second ACTIVE-list mechanism under v21.2")
    print("(breakout -> absorption -> failure). Split-sample discipline (Part I Sec 10) applies.")


if __name__ == "__main__":
    main()
