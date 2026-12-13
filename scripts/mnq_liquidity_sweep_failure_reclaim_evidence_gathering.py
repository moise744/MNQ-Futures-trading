"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.2+) --
the first ACTIVE-list mechanism-inventory candidate under the v21.0
reframing (Part I Sec 25): **liquidity sweep -> failure -> reclaim**, the
owner's own chosen "best option" after MBO data was deprioritized
(v21.2). Fully OHLC-native, full 2020-2025 coverage, genuine two-gate
dev/validation test -- the exact opposite of the MBO screens' own
severe coverage limitation.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP ->
SCALP -> EXIT (RESEARCH_RULES.md Sec 16), applied concretely: MARKET STATE = an
objectively defined level exists (prior RTH day's own high/low -- the
same convention already used and verified in the earlier prior-day-level
breakout screen, Phase A screen 5, NULL at a much cruder/lower-power
construction). EVENT = price SWEEPS beyond the level intrabar (a wick
penetration, using the bar's own high/low, not merely its close).
MICROSTRUCTURE REACTION = does the sweep FAIL -- price closes back on
the origin side of the level within a short window (a "reclaim") -- or
does it hold/extend (a successful breakout, a structurally different,
already-separately-tested phenomenon, Phase A screen 5 and Phase B screen
1)? ENTRY = at the reclaim confirmation bar's own close, betting on
CONTINUED reversal back into the prior range (the classic "stop-hunt
fade" / "turtle soup" / "swing failure pattern" story). STOP = beyond the
sweep's own extreme (a natural, structurally-derived level, RESEARCH_RULES.md
Sec 16). SCALP = measured via real point-value MAE/MFE, built in from
the start per Sec 15's own new standard, not added only if a correlation
result looks interesting.

Mechanism, named loser (Part II Sec II.6): a liquidity sweep beyond a
well-known level (a prior day's own high/low, watched by many market
participants and a plausible location for resting stop orders) plausibly
triggers a cluster of stop-loss and breakout-chasing orders that provide
the very liquidity for a reversal once the initial aggressive push
exhausts -- breakout-chasers entering AT or just after the sweep are the
structurally forced/wrong-footed counterparty once price reclaims the
level and continues the other way.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
0/60 used). Split-sample discipline (Part I Sec 10) applied from this
first screen: dev 2020-2022, validation 2023-2025. Data scope: pure OHLC,
RTH session only (Part I Sec 3).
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
RECLAIM_WINDOW_MIN = 15  # how long a sweep has to fail before it's no longer counted as a reclaim
FORWARD_HORIZONS_MIN = [5, 10, 15]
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


def build_prior_day_levels(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily_hi = rth.groupby("trade_date")["high"].max()
    daily_lo = rth.groupby("trade_date")["low"].min()
    dates_sorted = sorted(daily_hi.index)
    prior_hi = {d: np.nan for d in dates_sorted}
    prior_lo = {d: np.nan for d in dates_sorted}
    for i in range(1, len(dates_sorted)):
        prior_hi[dates_sorted[i]] = daily_hi[dates_sorted[i - 1]]
        prior_lo[dates_sorted[i]] = daily_lo[dates_sorted[i - 1]]
    rth["prior_day_high"] = rth["trade_date"].map(prior_hi)
    rth["prior_day_low"] = rth["trade_date"].map(prior_lo)
    return rth


def find_sweeps(rth: pd.DataFrame) -> pd.DataFrame:
    """A sweep-up event: the first bar each day whose own HIGH exceeds the prior day's own high
    (intrabar penetration, not requiring a close beyond it). Mirror image for sweep-down. Only the
    FIRST sweep per day per direction counts (re-arming would require the level to update, i.e. a
    new day -- there is only one prior-day-high/low per day by construction)."""
    rth = rth.copy()
    swept_up_today = set()
    swept_down_today = set()
    is_sweep_up = np.zeros(len(rth), dtype=bool)
    is_sweep_down = np.zeros(len(rth), dtype=bool)
    dates = rth["trade_date"].to_numpy()
    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    phi = rth["prior_day_high"].to_numpy()
    plo = rth["prior_day_low"].to_numpy()
    for i in range(len(rth)):
        d = dates[i]
        if np.isnan(phi[i]):
            continue
        if highs[i] > phi[i] and d not in swept_up_today:
            is_sweep_up[i] = True
            swept_up_today.add(d)
        if lows[i] < plo[i] and d not in swept_down_today:
            is_sweep_down[i] = True
            swept_down_today.add(d)
    rth["is_sweep_up"] = is_sweep_up
    rth["is_sweep_down"] = is_sweep_down
    return rth


def find_reclaims(rth: pd.DataFrame) -> pd.DataFrame:
    """For each sweep event, does price CLOSE back on the origin side of the level within
    RECLAIM_WINDOW_MIN bars? The reclaim confirmation bar is the first such close. No lookahead:
    only bars strictly after the sweep bar are examined."""
    closes = rth["close"].to_numpy()
    phi = rth["prior_day_high"].to_numpy()
    plo = rth["prior_day_low"].to_numpy()
    n = len(rth)

    reclaim_dir = np.zeros(n, dtype=int)  # +1 = reclaim of an up-sweep (enter SHORT), -1 = reclaim of a down-sweep (enter LONG)
    reclaim_at = np.full(n, -1, dtype=int)  # index of the reclaim confirmation bar

    sweep_up_idx = np.where(rth["is_sweep_up"].to_numpy())[0]
    sweep_down_idx = np.where(rth["is_sweep_down"].to_numpy())[0]

    for i in sweep_up_idx:
        end = min(i + RECLAIM_WINDOW_MIN, n - 1)
        for j in range(i + 1, end + 1):
            if closes[j] < phi[i]:
                reclaim_dir[j] = 1  # reclaim of an up-sweep: price failed to hold above -> short
                reclaim_at[j] = i
                break

    for i in sweep_down_idx:
        end = min(i + RECLAIM_WINDOW_MIN, n - 1)
        for j in range(i + 1, end + 1):
            if closes[j] > plo[i]:
                reclaim_dir[j] = -1  # reclaim of a down-sweep: price failed to hold below -> long
                reclaim_at[j] = i
                break

    rth = rth.copy()
    rth["reclaim_dir"] = reclaim_dir
    rth["sweep_bar_idx"] = reclaim_at
    return rth


def compute_mae_mfe(rth: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
    highs, lows, closes = rth["high"], rth["low"], rth["close"]
    idx = rth.index
    n = len(idx)
    idx_pos = {ts: i for i, ts in enumerate(idx)}

    mfe_list, mae_list = [], []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + 1 >= n:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        entry_price = closes.iloc[pos]
        end_pos = min(pos + MAE_MFE_HORIZON_MIN, n - 1)
        window_high = highs.iloc[pos + 1:end_pos + 1]
        window_low = lows.iloc[pos + 1:end_pos + 1]
        if len(window_high) == 0:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        direction = row["reclaim_dir"]  # +1 = enter SHORT (reclaim of up-sweep), -1 = enter LONG
        if direction == -1:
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


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    events = block[block["reclaim_dir"] != 0].copy()
    print(f"  n reclaim events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * (-e["reclaim_dir"])  # reclaim_dir=+1 (short) means signed profit = -return
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}]")

    events_mae_mfe = compute_mae_mfe(rth_full, events).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min horizon, n={len(events_mae_mfe):,}):")
    print(f"    MFE: mean={mfe_mean:.3f} median={events_mae_mfe['mfe_points'].median():.3f} p75={events_mae_mfe['mfe_points'].quantile(0.75):.3f}")
    print(f"    MAE: mean={mae_mean:.3f} median={events_mae_mfe['mae_points'].median():.3f} p75={events_mae_mfe['mae_points'].quantile(0.75):.3f}")
    print(f"    MFE/MAE ratio (mean/mean): {ratio:.3f}")
    favorable = ((events_mae_mfe["mfe_points"] >= 2.0) & (events_mae_mfe["mae_points"] < 1.0)).mean()
    print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%} of trades")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    rth = build_prior_day_levels(rth)
    rth = find_sweeps(rth)
    n_sweep_up, n_sweep_down = rth["is_sweep_up"].sum(), rth["is_sweep_down"].sum()
    print(f"Sweep-up events: {n_sweep_up:,}  Sweep-down events: {n_sweep_down:,}")

    rth = find_reclaims(rth)
    n_reclaim = (rth["reclaim_dir"] != 0).sum()
    print(f"Reclaim confirmations (sweep failed within {RECLAIM_WINDOW_MIN}min): {n_reclaim:,} "
          f"({n_reclaim / (n_sweep_up + n_sweep_down) * 100:.1f}% of sweeps)")

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("First ACTIVE-list mechanism under v21.2 (liquidity sweep -> failure -> reclaim), fully OHLC-native.")
    print("Split-sample discipline (Part I Sec 10): only described as encouraging if BOTH blocks show the")
    print("same sign and clear significance.")


if __name__ == "__main__":
    main()
