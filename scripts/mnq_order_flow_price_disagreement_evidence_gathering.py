"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.0+) --
the first mechanism-inventory candidate built directly from the v21.0
economic-materiality reframing's own priority list (RESEARCH_RULES.md Sec 25):
**order-flow/price disagreement** -- "aggressive buying/selling that
fails to move price."

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP ->
SCALP -> EXIT (RESEARCH_RULES.md Sec 16), applied concretely: MARKET STATE = no
special regime required (tested unconditionally first, per Part II
Sec II.2's own raw-edge-before-conditioning discipline). EVENT = a
5-minute window of strongly one-sided aggressor order flow (top/bottom
decile of |OFI|). MICROSTRUCTURE REACTION = does price actually confirm
that flow, or "disagree" with it (fail to move, or move the wrong way)?
ENTRY = tested in BOTH directions, neither assumed: (a) WITH the
aggressive flow's own implied direction (a "delayed continuation" story --
the flow is genuinely informed but temporarily absorbed by a deep book;
once absorption exhausts, price catches up), and (b) WITH the actual
price direction / AGAINST the flow (an "absorption fade" story -- the
aggressive flow is uninformed/forced and is being genuinely absorbed by a
larger, better-informed passive counterparty; once the aggressor gives
up, the absorber's own pressure dominates).

Named loser, both directions (RESEARCH_RULES.md Sec 13/Part II Sec II.6):
(a) continuation -- the passive absorbing side is slow/unaware and is
run over once the aggressor's flow finally breaks through; (b) fade --
the aggressive flow itself is the structurally forced/uninformed side
(stop-hunt, retail momentum chase) and is the losing side once it gives
up against genuine passive resistance.

Per RESEARCH_RULES.md v21.0's own Sec 15: MAE/MFE trade-level analysis (real
MNQ point values, 1-minute bars) is built in from the START, not added
only after a correlation-style result looks interesting -- consistent
with the new standard's own instruction not to judge a candidate's
economic materiality from an unconditional average return alone.

Data-coverage disclosure (as in every MBO screen this cycle): the MBO
corpus covers only 2020 (full year, real OHLCV) and Jan-May 2026
(reconstructed prices unless noted) -- both blocks reported independently,
NOT a matched two-gate dev/validation split. This screen uses ONLY the
2020 block (real intrabar OHLC, matching the reconsideration script's own
convention) for its own first pass, given the primary goal here is
establishing the raw edge and its own trade-level shape, not yet a
cross-period replication claim.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Explicitly labeled
OHLC+MBO per Part I Sec 3.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"
RTH_START, RTH_END = "09:30", "16:00"
FLOW_WINDOW_MIN = 5
EXTREME_DECILE = 0.10
FORWARD_HORIZON_MIN = 15
MAE_MFE_HORIZON_MIN = 15
BLOCK_SIZE = 30


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def load_2020_flow() -> pd.DataFrame:
    df = pd.read_parquet(CACHE_DIR / "flow_2020.parquet")
    df = df.groupby("minute", as_index=False).agg(buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"))
    df["minute"] = pd.to_datetime(df["minute"], utc=True).dt.tz_convert("America/New_York")
    return df.set_index("minute").sort_index()


def compute_mae_mfe(rth_1min: pd.DataFrame, events: pd.DataFrame, direction_col: str) -> pd.DataFrame:
    highs, lows = rth_1min["high"], rth_1min["low"]
    idx = rth_1min.index
    n = len(idx)
    idx_pos = {ts: i for i, ts in enumerate(idx)}

    mfe_list, mae_list = [], []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + 1 >= n:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        entry_price = rth_1min["close"].iloc[pos]
        end_pos = min(pos + MAE_MFE_HORIZON_MIN, n - 1)
        window_high = highs.iloc[pos + 1:end_pos + 1]
        window_low = lows.iloc[pos + 1:end_pos + 1]
        if len(window_high) == 0:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        direction = row[direction_col]
        if direction == 1:
            mfe = window_high.max() - entry_price
            mae = entry_price - window_low.min()
        else:
            mfe = entry_price - window_low.min()
            mae = window_high.max() - entry_price
        mfe_list.append(mfe); mae_list.append(mae)
    events = events.copy()
    events[f"mfe_{direction_col}"] = mfe_list
    events[f"mae_{direction_col}"] = mae_list
    return events


def main():
    print("Loading 2020 MNQ OHLCV (1-minute, real intrabar high/low)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth_2020 = rth[(rth.index.date >= pd.Timestamp("2020-01-01").date()) & (rth.index.date <= pd.Timestamp("2020-12-31").date())].copy()
    print(f"  {len(rth_2020):,} RTH 1-minute bars")

    print("Loading cached 2020 MBO order flow...")
    flow = load_2020_flow()
    flow = flow.reindex(rth_2020.index, fill_value=0)
    total = flow["buy_vol"] + flow["sell_vol"]
    signed = flow["buy_vol"] - flow["sell_vol"]

    rth_2020["ofi"] = (signed.rolling(FLOW_WINDOW_MIN).sum() / total.rolling(FLOW_WINDOW_MIN).sum().replace(0, np.nan))
    rth_2020["log_close"] = np.log(rth_2020["close"])
    rth_2020["price_ret_window"] = rth_2020["log_close"] - rth_2020["log_close"].shift(FLOW_WINDOW_MIN)

    valid = rth_2020.dropna(subset=["ofi", "price_ret_window"])
    hi_thresh = valid["ofi"].abs().quantile(1 - EXTREME_DECILE)
    extreme_flow = valid[valid["ofi"].abs() >= hi_thresh].copy()
    print(f"\n  n valid bars: {len(valid):,}; extreme-flow bars (top {EXTREME_DECILE:.0%} |OFI|): {len(extreme_flow):,}")

    extreme_flow["ofi_dir"] = np.sign(extreme_flow["ofi"])
    # Disagreement, precisely: "aggressive flow that FAILS TO MOVE PRICE" (Part I Sec 25's own exact
    # phrase) -- extreme |OFI| combined with a SMALL |price_ret_window|, not merely the "wrong sign"
    # (a first attempt using sign alone was checked before trusting it and found near-degenerate:
    # 98.7% of extreme-flow bars had a same-window price move of the "wrong" sign or exactly zero,
    # simply because 5-minute OFI and 5-minute price change are weakly coupled in general on this
    # instrument (consistent with the raw-OFI screen's own unconditional NULL, v20.1) -- not because
    # of any distinctive absorption event. Requiring the price-move side to be small in MAGNITUDE
    # (bottom tercile of |price_ret_window| among the extreme-flow population), not merely wrong-
    # signed, is the more literal, more selective operationalization of "failed to move price.")
    small_move_thresh = extreme_flow["price_ret_window"].abs().quantile(1 / 3)
    disagreement = extreme_flow[extreme_flow["price_ret_window"].abs() <= small_move_thresh].copy()
    strong_move_thresh = extreme_flow["price_ret_window"].abs().quantile(2 / 3)
    agreement_conf = extreme_flow[extreme_flow["price_ret_window"].abs() >= strong_move_thresh].copy()
    print(f"  Disagreement events (extreme flow, bottom-tercile |price move| = 'failed to move price'): {len(disagreement):,}")
    print(f"  Comparison group (extreme flow, top-tercile |price move| = flow WAS reflected in price): {len(agreement_conf):,}")

    for h in [5, 10, FORWARD_HORIZON_MIN]:
        disagreement[f"fwd_{h}"] = rth_2020["log_close"].reindex(disagreement.index).to_numpy()
    fwd_log_close = rth_2020["log_close"]

    print(f"\n{'=' * 78}\nDISAGREEMENT EVENTS -- forward return, both candidate directions")
    print("=" * 78)
    for h in [5, 10, FORWARD_HORIZON_MIN]:
        fwd = fwd_log_close.shift(-h) - fwd_log_close
        sub = fwd.reindex(disagreement.index).dropna()
        d = disagreement.loc[sub.index]
        signed_with_ofi = sub * d["ofi_dir"]
        signed_with_price = sub * (-d["ofi_dir"])  # fade OFI = align with the actual (weaker) price move
        res_ofi = block_bootstrap_mean(signed_with_ofi.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        res_fade = block_bootstrap_mean(signed_with_price.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        print(f"\n  horizon={h}m (n={len(sub):,}):")
        print(f"    WITH-flow (continuation): mean_signed_ret={res_ofi.point_estimate:+.6f}, p={res_ofi.p_value:.4f} "
              f"[{'SIGNIFICANT' if res_ofi.p_value < 0.05 else 'not significant'}]")
        print(f"    FADE-flow (absorption):   mean_signed_ret={res_fade.point_estimate:+.6f}, p={res_fade.p_value:.4f} "
              f"[{'SIGNIFICANT' if res_fade.p_value < 0.05 else 'not significant'}]")

    print(f"\n{'=' * 78}\nMAE/MFE (real point values, {MAE_MFE_HORIZON_MIN}min horizon) -- both candidate directions")
    print("=" * 78)
    disagreement["continuation_dir"] = disagreement["ofi_dir"]
    disagreement["fade_dir"] = -disagreement["ofi_dir"]
    disagreement = compute_mae_mfe(rth_2020, disagreement, "continuation_dir")
    disagreement = compute_mae_mfe(rth_2020, disagreement, "fade_dir")

    for label, mfe_col, mae_col in [("WITH-flow (continuation)", "mfe_continuation_dir", "mae_continuation_dir"),
                                      ("FADE-flow (absorption)", "mfe_fade_dir", "mae_fade_dir")]:
        sub = disagreement.dropna(subset=[mfe_col, mae_col])
        mfe_mean, mae_mean = sub[mfe_col].mean(), sub[mae_col].mean()
        ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
        print(f"\n  {label} (n={len(sub):,}):")
        print(f"    MFE: mean={mfe_mean:.3f} median={sub[mfe_col].median():.3f} p75={sub[mfe_col].quantile(0.75):.3f}")
        print(f"    MAE: mean={mae_mean:.3f} median={sub[mae_col].median():.3f} p75={sub[mae_col].quantile(0.75):.3f}")
        print(f"    MFE/MAE ratio (mean/mean): {ratio:.3f}")
        favorable = ((sub[mfe_col] >= 2.0) & (sub[mae_col] < 1.0)).mean()
        print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%} of trades")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+MBO screen (Part I Sec 3, v20.0+), first mechanism-inventory candidate under the v21.0")
    print("reframing (Part I Sec 25). 2020 only (disclosed limitation, real intrabar OHLC). Both directional")
    print("stories (continuation, fade) tested without assuming either, per Part I Sec 13.")


if __name__ == "__main__":
    main()
