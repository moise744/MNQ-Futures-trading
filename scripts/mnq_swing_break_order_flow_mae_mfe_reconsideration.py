"""Technical & Microstructure Edge Discovery Program -- an owner-directed
MAE/MFE trade-level RECONSIDERATION of an already-reported candidate
(`MNQ_OHLC_MBO_SWING_BREAK_ORDER_FLOW_EVIDENCE_GATHERING.md`, RESEARCH_RULES.md
v20.2, MARGINAL), per the v21.0 economic-materiality reframing (RESEARCH_RULES.md
Sec 6/Sec 15): "a candidate is never dismissed as economically immaterial
on raw unconditional magnitude alone... compute its own trade-level MAE/
MFE distribution at the setup's own CONDITIONAL occurrences."

**This is explicitly NOT a re-test of the original directional finding.**
v20.2's own result, classification (MARGINAL), and 2026-replication
failure are UNCHANGED and not reopened here -- this script asks a
genuinely distinct question the original screen never asked: at the
2020 swing-structure-break events already studied, what does the actual
TRADE-LEVEL shape (real MNQ point-value MAE and MFE, on 1-minute bars,
not the 5/10/15-minute log-return ENDPOINTS the original screen used)
look like when entering in the break's own direction, split by the same
order-flow-agreement tercile the original screen already computed?

Chosen for reconsideration because it is the single most internally-
robust MBO finding this session (0 sign flips across 18 perturbation/
split cells within 2020) and maps naturally onto the v21.0 MARKET STATE
(a confirmed swing point exists) -> EVENT (price breaks it) ->
MICROSTRUCTURE REACTION (order flow either supports or fails to support
the break) -> ENTRY -> STOP -> SCALP -> EXIT conversion shape (RESEARCH_RULES.md
Sec 16).

Method: reuses `build_signal` (swing-break detection) and the order-flow-
agreement construction verbatim from the two existing v20.2 scripts (Part
II Sec II.8). For each 2020 break event, enters a hypothetical position in
the BREAK's OWN DIRECTION at the break bar's own close; tracks REAL POINT
MAE and MFE over the following 15 minutes using genuine 1-minute OHLC bars
(not the 5-min-bar log-return endpoints the original screen measured),
split into terciles of the same order-flow agreement already computed.
Reports MAE/MFE distributions per tercile -- the concrete data a stop/
target methodology would need (RESEARCH_RULES.md Sec 15/17), explicitly not itself
a stop/target recommendation or a new hypothesis test.

Budget-free reconsideration (RESEARCH_RULES.md Part II Sec II.12) -- no variant
budget consumed, no new hypothesis pre-registered.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import build_signal, to_rth
from scripts.mnq_mbo_swing_break_order_flow_evidence_gathering import load_2020_flow

MAE_MFE_HORIZON_MIN = 15
OFI_WINDOW_MIN = 3


def compute_mae_mfe(rth_1min: pd.DataFrame, breaks: pd.DataFrame) -> pd.DataFrame:
    """For each break event, real point-value MAE/MFE over the following
    MAE_MFE_HORIZON_MIN 1-minute bars, in the break's own direction."""
    highs = rth_1min["high"]
    lows = rth_1min["low"]
    idx = rth_1min.index
    n = len(idx)
    idx_pos = {ts: i for i, ts in enumerate(idx)}

    mfe_list, mae_list, n_bars_list = [], [], []
    for ts, row in breaks.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + 1 >= n:
            mfe_list.append(np.nan); mae_list.append(np.nan); n_bars_list.append(0)
            continue
        entry_price = rth_1min["close"].iloc[pos]
        end_pos = min(pos + MAE_MFE_HORIZON_MIN, n - 1)
        window_high = highs.iloc[pos + 1:end_pos + 1]
        window_low = lows.iloc[pos + 1:end_pos + 1]
        if len(window_high) == 0:
            mfe_list.append(np.nan); mae_list.append(np.nan); n_bars_list.append(0)
            continue
        direction = row["break_dir"]
        if direction == 1:
            mfe = (window_high.max() - entry_price)
            mae = (entry_price - window_low.min())
        else:
            mfe = (entry_price - window_low.min())
            mae = (window_high.max() - entry_price)
        mfe_list.append(mfe); mae_list.append(mae); n_bars_list.append(len(window_high))

    breaks = breaks.copy()
    breaks["mfe_points"] = mfe_list
    breaks["mae_points"] = mae_list
    breaks["window_bars"] = n_bars_list
    return breaks


def main():
    print("Loading 2020 MNQ OHLCV (1-minute, real intrabar high/low)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth_2020 = rth[(rth.index.date >= pd.Timestamp("2020-01-01").date()) & (rth.index.date <= pd.Timestamp("2020-12-31").date())]
    print(f"  {len(rth_2020):,} RTH 1-minute bars")

    sig = build_signal(rth_2020)
    print("Loading cached 2020 MBO order flow...")
    flow = load_2020_flow()
    flow = flow.reindex(sig.index, fill_value=0)
    total = flow["buy_vol"] + flow["sell_vol"]
    signed = flow["buy_vol"] - flow["sell_vol"]
    roll_signed = signed.rolling(OFI_WINDOW_MIN).sum()
    roll_total = total.rolling(OFI_WINDOW_MIN).sum()
    ofi_at_bar = roll_signed / roll_total.replace(0, np.nan)
    sig["ofi_at_bar"] = ofi_at_bar.reindex(sig.index)

    breaks = sig[sig["break_dir"] != 0].copy()
    breaks["agreement"] = breaks["ofi_at_bar"] * breaks["break_dir"]
    breaks = breaks.dropna(subset=["agreement"])
    print(f"  Break bars with valid agreement: {len(breaks):,}")

    print(f"\nComputing real point-value MAE/MFE over {MAE_MFE_HORIZON_MIN} 1-minute bars, entering in the break's own direction...")
    breaks = compute_mae_mfe(rth_2020, breaks)
    breaks = breaks.dropna(subset=["mfe_points", "mae_points"])
    print(f"  {len(breaks):,} breaks with valid MAE/MFE")

    print(f"\n{'=' * 78}\nUNCONDITIONAL (all breaks, entering in the break's own direction)")
    print("=" * 78)
    print(f"  n={len(breaks):,}")
    print(f"  MFE: mean={breaks['mfe_points'].mean():.3f} median={breaks['mfe_points'].median():.3f} "
          f"p75={breaks['mfe_points'].quantile(0.75):.3f} p90={breaks['mfe_points'].quantile(0.90):.3f}")
    print(f"  MAE: mean={breaks['mae_points'].mean():.3f} median={breaks['mae_points'].median():.3f} "
          f"p75={breaks['mae_points'].quantile(0.75):.3f} p90={breaks['mae_points'].quantile(0.90):.3f}")
    print(f"  MFE/MAE ratio (mean/mean): {breaks['mfe_points'].mean() / breaks['mae_points'].mean():.3f}")

    print(f"\n{'=' * 78}\nBY AGREEMENT TERCILE (does order-flow agreement at the break sort into a favorable MFE/MAE subgroup?)")
    print("=" * 78)
    breaks["tercile"] = pd.qcut(breaks["agreement"], 3, labels=["low_agreement", "mid_agreement", "high_agreement"])
    for name, grp in breaks.groupby("tercile", observed=True):
        mfe_mean, mae_mean = grp["mfe_points"].mean(), grp["mae_points"].mean()
        mfe_med, mae_med = grp["mfe_points"].median(), grp["mae_points"].median()
        ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
        print(f"\n  --- {name} (n={len(grp):,}, agreement range [{grp['agreement'].min():+.3f}, {grp['agreement'].max():+.3f}]) ---")
        print(f"    MFE: mean={mfe_mean:.3f} median={mfe_med:.3f} p75={grp['mfe_points'].quantile(0.75):.3f}")
        print(f"    MAE: mean={mae_mean:.3f} median={mae_med:.3f} p75={grp['mae_points'].quantile(0.75):.3f}")
        print(f"    MFE/MAE ratio (mean/mean): {ratio:.3f}")
        # Simple, disclosed "small-stop scalp viability" proxy: fraction of trades where MFE reaches
        # at least 2 points before MAE reaches 1 point (an illustrative, not tuned, threshold pair --
        # not itself a stop/target recommendation, RESEARCH_RULES.md Sec 6's own explicit caution against
        # treating illustrative numbers as targets).
        favorable = ((grp["mfe_points"] >= 2.0) & (grp["mae_points"] < 1.0)).mean()
        print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%} of trades")

    print(f"\n{'=' * 78}\nFOLLOW-UP: FADE trade (enter AGAINST break direction) on the HIGH-agreement tercile only")
    print("=" * 78)
    print("Directly motivated by this same data (high-agreement showed the worst continuation-direction")
    print("MFE/MAE ratio, consistent with v20.2's own reversal-leaning finding) -- computed immediately")
    print("after seeing the continuation-direction result above, disclosed as such, not a frozen a priori")
    print("test (RESEARCH_RULES.md Sec 9/12): a genuinely new angle to note for a FUTURE independently-designed")
    print("test, not itself evidence of anything on its own.")
    high = breaks[breaks["tercile"] == "high_agreement"].copy()
    # Fade = swap MFE/MAE (favorable becomes adverse and vice versa) for a position entered opposite
    # to break_dir, since MAE/MFE were computed relative to break_dir specifically.
    fade_mfe = high["mae_points"]
    fade_mae = high["mfe_points"]
    print(f"  n={len(high):,}")
    print(f"  FADE MFE: mean={fade_mfe.mean():.3f} median={fade_mfe.median():.3f} p75={fade_mfe.quantile(0.75):.3f}")
    print(f"  FADE MAE: mean={fade_mae.mean():.3f} median={fade_mae.median():.3f} p75={fade_mae.quantile(0.75):.3f}")
    print(f"  FADE MFE/MAE ratio (mean/mean): {fade_mfe.mean() / fade_mae.mean():.3f}")
    fav_fade = ((fade_mfe >= 2.0) & (fade_mae < 1.0)).mean()
    print(f"  Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {fav_fade:.1%} of trades")

    print(f"\n{'=' * 78}\nReconsideration conclusion")
    print("=" * 78)
    print("This is trade-level MAE/MFE description of an ALREADY-CLASSIFIED MARGINAL candidate (v20.2),")
    print("not a new hypothesis test or a re-test of the original directional finding, which is unchanged.")
    print("No stop/target recommendation is made here -- this is the descriptive data such a recommendation")
    print("would need (RESEARCH_RULES.md Sec 15/17), reported honestly regardless of how favorable or unfavorable")
    print("it turns out to be.")


if __name__ == "__main__":
    main()
