"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.2+) --
the third ACTIVE-list mechanism-inventory candidate under the v21.0
reframing (Part I Sec 25): **exhaustion after an extreme move**, using a
genuine volume-exhaustion confirmation signature (OHLC+volume, since MBO
is deprioritized, Sec 3) -- deliberately NOT a re-test of the original
Phase A screen 1 (extreme-move z-score reversal, RESEARCH_RULES.md v19.1,
MARGINAL: dev decisively significant, validation fades), which tested
magnitude alone with no MICROSTRUCTURE REACTION confirmation step at all.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP ->
SCALP -> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = normal trading (no
special regime pre-condition). EVENT = an extreme 5-minute move (same
z-score construction as Phase A screen 1, reused verbatim per Part II
Sec II.8). MICROSTRUCTURE REACTION = EXHAUSTION, genuinely distinct from
the original screen's own magnitude-only framing -- does the move's own
supporting volume fall off AND does price fail to extend further over
the next 2 bars? Both conditions together are the OHLC-volume analogue
of "the move ran out of participation," not merely "the move was big."
ENTRY = fade once exhaustion is confirmed. STOP = beyond the extreme
move's own high/low. SCALP = real point-value MAE/MFE, built in from the
start per Sec 15.

Mechanism, named loser (Part II Sec II.6): an extreme move whose own
supporting volume fades quickly, without further price progress,
plausibly reflects a short-lived burst of aggressive/forced participation
(e.g. stop-loss cascades, momentum-chasing) that has already exhausted
itself -- late entrants who joined near the extreme, expecting
continuation, are the structurally forced counterparty once the move
fails to sustain and reverts.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
0/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Data scope: OHLC+volume (Part I Sec 3 labeling
discipline), RTH only.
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
ZSCORE_WINDOW_MINUTES = 20 * 390
EXTREME_PERCENTILE = 0.90
RETURN_WINDOW = 5
VOLUME_AVG_WINDOW_MIN = 20 * 390
CONFIRM_BARS = 2  # bars after the extreme move over which exhaustion is judged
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
    df["ret_5m"] = df["log_close"].diff(RETURN_WINDOW)
    df["ret_5m_vol"] = df["ret_5m"].rolling(ZSCORE_WINDOW_MINUTES, min_periods=390).std().shift(1)
    df["ret_5m_z"] = df["ret_5m"] / df["ret_5m_vol"]

    # The move's own supporting volume: sum of volume over the 5-minute window that produced the move.
    df["move_volume"] = df["volume"].rolling(RETURN_WINDOW).sum()
    df["vol_avg"] = df["volume"].rolling(VOLUME_AVG_WINDOW_MIN, min_periods=390).mean().shift(1)

    # Exhaustion confirmation, measured CONFIRM_BARS after the extreme-move bar: (a) volume over the
    # confirm window falls well below the move's own supporting volume (per-bar-normalized), and
    # (b) price fails to extend further in the move's own direction.
    confirm_volume = df["volume"].rolling(CONFIRM_BARS).sum().shift(-CONFIRM_BARS)
    move_dir = np.sign(df["ret_5m"])
    confirm_progress = (df["log_close"].shift(-CONFIRM_BARS) - df["log_close"]) * move_dir

    df["confirm_volume_ratio"] = (confirm_volume / CONFIRM_BARS) / (df["move_volume"] / RETURN_WINDOW)
    df["confirm_progress"] = confirm_progress
    df["move_dir"] = move_dir

    for h in [5, 10, 15]:
        fwd = df["log_close"].shift(-(h + CONFIRM_BARS)) - df["log_close"].shift(-CONFIRM_BARS)
        df[f"fwd_ret_signed_{h}m"] = fwd * move_dir
    return df


def compute_mae_mfe(rth: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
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
        entry_pos = base_pos + CONFIRM_BARS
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
        fade_dir = -row["move_dir"]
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
    valid = df.dropna(subset=["ret_5m_z", "confirm_volume_ratio", "confirm_progress"])
    hi = valid["ret_5m_z"].quantile(EXTREME_PERCENTILE)
    lo = valid["ret_5m_z"].quantile(1 - EXTREME_PERCENTILE)
    extreme = valid[(valid["ret_5m_z"] >= hi) | (valid["ret_5m_z"] <= lo)]
    print(f"  n extreme-move bars: {len(extreme):,}")

    vol_drop_thresh = extreme["confirm_volume_ratio"].quantile(1 / 3)  # bottom tercile = biggest volume drop-off
    exhaustion = extreme[(extreme["confirm_volume_ratio"] <= vol_drop_thresh) & (extreme["confirm_progress"] <= 0)]
    print(f"  exhaustion events (volume drop-off + no further progress within {CONFIRM_BARS} bars): {len(exhaustion):,}")

    if len(exhaustion) < 30:
        print("  too few events, skipping")
        return

    for h in [5, 10, 15]:
        col = f"fwd_ret_signed_{h}m"
        sub = exhaustion.dropna(subset=[col])
        signed = sub[col] * -1  # fade the original move's own direction
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m (from confirmation): n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}]")

    events_mae_mfe = compute_mae_mfe(df, exhaustion).dropna(subset=["mfe_points", "mae_points"])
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
    print("OHLC+volume screen (Part I Sec 3). Third ACTIVE-list mechanism under v21.2 (exhaustion after an")
    print("extreme move, volume-confirmed). Genuinely distinct from Phase A screen 1's own magnitude-only")
    print("test (v19.1, MARGINAL) via the volume-exhaustion confirmation step. Split-sample discipline applies.")


if __name__ == "__main__":
    main()
