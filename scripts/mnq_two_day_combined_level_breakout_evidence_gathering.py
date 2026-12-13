"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.354+)
-- Track B, a fifteenth fresh BASE mechanism this segment, and the first
of a "structural/session/level" direction per the v22.354 synthesis's
own recommendation: the prior TWO RTH days' own COMBINED high/low --
a multi-day reference range genuinely distinct from the single prior-day
level (v19.5, NULL), the overnight level (v21.6, MARGINAL), the
fractal swing point (v19.6, MARGINAL), and the prior calendar WEEK's
own high/low (v22.353, NULL, a much longer, 5-day window).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- a range surviving two full trading
days without being broken represents a more thoroughly-tested,
higher-conviction consensus boundary than a single day's own level, so
a break carries more genuine informational weight and is more likely
to continue. REVERSAL account -- exactly because the range has survived
two days, it is a more heavily-watched, more heavily-defended level
(more resting liquidity has had time to accumulate at it), so its
initial break is more likely a stop-run the market fades once triggered
orders are absorbed.

Construction: RTH-only, pure OHLC. Combined level = max(high)/min(low)
across the prior TWO RTH trading days (t-1 and t-2), fully known before
today's own session begins -- no lookahead. Event = the first bar today
whose own close breaks beyond that combined range, first per direction
per day. Forward return signed onto the break's own direction. Standard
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
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(day_high=("high", "max"), day_low=("low", "min"))
    day_list = list(daily.index)
    day_pos = {d: i for i, d in enumerate(day_list)}

    combined_high = {}
    combined_low = {}
    for i in range(2, len(day_list)):
        d = day_list[i]
        prev2 = day_list[i - 2:i]
        combined_high[d] = daily.loc[prev2, "day_high"].max()
        combined_low[d] = daily.loc[prev2, "day_low"].min()

    dates = rth["trade_date"].to_numpy()
    close = rth["close"].to_numpy()
    n = len(rth)

    ch_arr = np.array([combined_high.get(d, np.nan) for d in dates])
    cl_arr = np.array([combined_low.get(d, np.nan) for d in dates])

    fires = np.zeros(n, dtype=bool)
    direction = np.zeros(n, dtype=int)
    seen_up = set()
    seen_down = set()
    for i in range(n):
        if np.isnan(ch_arr[i]) or np.isnan(cl_arr[i]):
            continue
        d = dates[i]
        if close[i] > ch_arr[i] and (d, "up") not in seen_up:
            fires[i] = True
            direction[i] = 1
            seen_up.add((d, "up"))
        elif close[i] < cl_arr[i] and (d, "down") not in seen_down:
            fires[i] = True
            direction[i] = -1
            seen_down.add((d, "down"))

    rth["fire"] = fires
    rth["direction"] = direction
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["fire"] & (df["direction"] != 0)]
    n_up = int((events["direction"] == 1).sum())
    n_down = int((events["direction"] == -1).sum())
    print(f"  n up-breaks: {n_up:,}  n down-breaks: {n_down:,}  total: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with break direction)", 1), ("REVERSAL (against it)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["direction"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building 2-day combined level breakout signal...")
    sig = build_signal(rth)
    n_events = int(sig["fire"].sum())
    print(f"Total 2-day combined level breakout events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The prior TWO RTH days' own combined high/low -- never before tested in this program --")
    print("distinct from the single prior-day, overnight, swing-point, and prior-week level families.")


if __name__ == "__main__":
    main()
