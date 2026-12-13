"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.371+)
-- Track B, a genuinely fresh BASE mechanism, pivoting away from the
now-closed BVC/VPIN sequence-shape family this segment (v22.369-371, all
NULL) per the segment synthesis's own recommendation to continue
fresh-base-mechanism hunting: the OVERNIGHT SESSION's own SWING-POINT
COUNT (a fractal-complexity / "choppiness" measure, never applied to the
overnight session before) as a predictor of the FOLLOWING RTH day's own
character.

Distinct from every prior overnight-session construction this program
has run: overnight high/low LEVEL (v21.6, MARGINAL, a sweep/reclaim
level test), overnight RANGE magnitude (v22.185, PROMISING/EXPLORATORY,
a single scalar per night), overnight VWAP deviation/position/slope
(v22.49/50, v22.343, v22.338-analogue), overnight VOLUME (v22.102,
PROMISING/EXPLORATORY), overnight ILLIQUIDITY via Roll's estimator
(v22.335, MARGINAL) -- none of these count the number of DISTINCT
directional turning points within the overnight session itself, a
structurally different "how many times did the overnight session change
its own mind" measure, reusing the already-validated K=3 fractal
swing-point detector (Phase B screen 1, v19.6) for the first time on
overnight-session bars specifically.

Two genuinely distinct questions, both tested with equal seriousness,
per Part I Sec 6's own Question A/Question B separation:

QUESTION A (magnitude): does a CHOPPY overnight (many swing points, a
two-sided battle with no resolution) predict a LARGER or SMALLER
forward RTH realized-volatility day than a CLEAN overnight (few swing
points, a single directional move)? Both directions plausible --
CHOPPY-PREDICTS-VOLATILE (unresolved tension carries into RTH, Wyckoff-
adjacent "still building a cause") vs. CHOPPY-PREDICTS-QUIET (the
overnight session already exhausted the available two-sided interest,
leaving less energy for RTH).

QUESTION B (direction): does the overnight session's own swing-point
count discriminate whether RTH continues or reverses the overnight
session's own NET (open-to-close) direction? CLEAN-overnight-continues
(few swings = a genuine, still-unfolding directional move, RTH extends
it) vs. CHOPPY-overnight-reverses (many swings = the overnight move was
never decisive, RTH resolves the ambiguity the other way) -- both
tested equally, terciled by count within each block.

Construction: RTH-only entries/exits (Part I Sec 2's own hard no-
overnight-exposure requirement); the overnight session (prior RTH close
16:00 ET through today's RTH open 09:30 ET) is used only to DEFINE the
signal, per Part I Sec 19's own explicit overnight-as-context allowance.
K=3 fractal swing-point count = the number of confirmed local extrema
(a bar more extreme than the K bars on both sides) within that night's
own overnight bars -- fully knowable at RTH open, no lookahead. Standard
dev 2020-2022/validation 2023-2025 split.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, block_bootstrap_difference

RTH_START, RTH_END = "09:30", "16:00"
K = 3  # fractal swing-point confirmation window (matches Phase B screen 1, v19.6)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def count_swing_points(highs: np.ndarray, lows: np.ndarray) -> int:
    n = len(highs)
    if n < 2 * K + 1:
        return 0
    count = 0
    for i in range(K, n - K):
        window_h = highs[i - K:i + K + 1]
        window_l = lows[i - K:i + K + 1]
        if highs[i] == window_h.max() and highs[i] > window_h[np.arange(len(window_h)) != K].max():
            count += 1
        elif lows[i] == window_l.min() and lows[i] < window_l[np.arange(len(window_l)) != K].min():
            count += 1
    return count


def build_daily(full: pd.DataFrame) -> pd.DataFrame:
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full["date"] = full.index.date
    full["time"] = full.index.time
    full = full.sort_index()

    rth = to_rth(full)
    rth_daily = rth.groupby(rth.index.date).agg(
        rth_open=("open", "first"), rth_close=("close", "last"),
        rth_high=("high", "max"), rth_low=("low", "min"),
    )
    rth_daily["rth_range"] = rth_daily["rth_high"] - rth_daily["rth_low"]
    rth_daily["rth_ret"] = np.log(rth_daily["rth_close"]) - np.log(rth_daily["rth_open"])

    trading_dates = sorted(rth_daily.index)
    rows = []
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        if len(window) < 2 * K + 1:
            continue
        swing_count = count_swing_points(window["high"].to_numpy(), window["low"].to_numpy())
        overnight_open = window["open"].iloc[0]
        overnight_close = window["close"].iloc[-1]
        overnight_ret = np.log(overnight_close) - np.log(overnight_open)
        rows.append({
            "date": today, "swing_count": swing_count, "n_bars": len(window),
            "overnight_ret": overnight_ret,
        })
    on = pd.DataFrame(rows).set_index("date")
    daily = on.join(rth_daily, how="inner")
    daily["swing_density"] = daily["swing_count"] / daily["n_bars"]  # normalizes for overnight-window length variation
    return daily


def run_question_a(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label} -- QUESTION A (magnitude): swing density -> forward RTH range")
    print("=" * 90)
    terciles = daily["swing_density"].quantile([1 / 3, 2 / 3])
    low = daily[daily["swing_density"] <= terciles.iloc[0]]
    high = daily[daily["swing_density"] > terciles.iloc[1]]
    print(f"  n LOW-density (clean overnight): {len(low):,}, n HIGH-density (choppy overnight): {len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return
    res = block_bootstrap_difference(high["rth_range"].tolist(), low["rth_range"].tolist(), block_size_a=5, block_size_b=5, n_bootstrap=3000, seed=0)
    print(f"  mean RTH range: LOW={low['rth_range'].mean():.2f}pt, HIGH={high['rth_range'].mean():.2f}pt, "
          f"diff={res.point_estimate:+.4f}, p={res.p_value:.4f} [{'SIGNIFICANT' if res.p_value < 0.05 else 'not significant'}]")


def run_question_b(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label} -- QUESTION B (direction): swing density -> continuation/reversal of overnight direction")
    print("=" * 90)
    terciles = daily["swing_density"].quantile([1 / 3, 2 / 3])
    low = daily[daily["swing_density"] <= terciles.iloc[0]]
    high = daily[daily["swing_density"] > terciles.iloc[1]]
    for name, sub in [("LOW-density (clean overnight)", low), ("HIGH-density (choppy overnight)", high)]:
        sub = sub[sub["overnight_ret"] != 0]
        if len(sub) < 15:
            print(f"  {name}: too few obs, skipping")
            continue
        signed = (sub["rth_ret"] * np.sign(sub["overnight_ret"])).tolist()
        res = block_bootstrap_mean(signed, block_size=5, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(sub):,}, mean(signed RTH ret onto overnight dir)={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)

    print("Building daily panel with overnight K=3 swing-point counts...")
    daily = build_daily(full)
    print(f"Total usable trading days: {len(daily):,}")

    dev = daily[(daily.index >= pd.Timestamp(DEV_START).date()) & (daily.index <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index >= pd.Timestamp(VAL_START).date()) & (daily.index <= pd.Timestamp(VAL_END).date())]

    run_question_a(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_question_a(val, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_question_b(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_question_b(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Overnight K=3 swing-point density (fractal-complexity/choppiness measure) -> forward RTH")
    print("magnitude (Question A) and direction relative to overnight's own net move (Question B) --")
    print("never before applied to the overnight session in this program.")


if __name__ == "__main__":
    main()
