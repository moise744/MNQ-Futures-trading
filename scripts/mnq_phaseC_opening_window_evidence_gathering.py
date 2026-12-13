"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase C, first
screen: opening-window range and its own directional implication. The
program's first Phase C (time) candidate, following Phase A's five-screen
round and Phase B's three-screen round on the swing-point family (all
closed; see the MNQ_OHLC_PHASEA_*/PHASEB_*_EVIDENCE_GATHERING.md reports).

Genuinely distinct from every prior screen: conditions on TIME OF DAY
specifically (the first 15 minutes of the RTH session, 09:30-09:45 ET),
not a rolling statistic or a swing-point structure. Tests the well-known
"opening range breakout" idea in its own right: does the direction of the
first break out of the opening 15-minute range predict the rest of the
session's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start. Per this session's own
relearned lesson, a year-by-year replication check will be run before any
promising dev/validation-passing result here is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: for each RTH day, compute the opening range as the high/low
of the first 15 minutes (09:30-09:44 inclusive, 15 one-minute bars). The
first bar AFTER the opening window (i.e. from 09:45 onward) whose close
breaks above the opening-range high (up-break) or below the opening-range
low (down-break) defines the event; only the first break per day per
direction counts, and the opening range itself is fully known (no
lookahead) once the window closes. Forward 5/10/15/30-minute return from
the break bar, signed onto the break's own direction.

Mechanism, named loser (Part II Sec II.6): the opening 15 minutes reflects
the market's own initial price discovery after the overnight session; a
break of that range is a classic, well-known signal that many
participants explicitly trade on. STALENESS RISK (Part II Sec II.7):
"opening range breakout" is a famous, easily-interpreted public pattern,
so any positive result here is treated with the extra suspicion the
staleness gate requires -- if it is priced away by widespread use, no
edge should remain, or continuation exists only briefly before the crowd
absorbs it. BREAKOUT-CONTINUATION vs. BREAKOUT-FAILURE/FADE, both tested,
neither assumed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
OPENING_WINDOW_END = "09:44"  # first 15 one-minute bars, 09:30 through 09:44 inclusive
FORWARD_HORIZONS = [5, 10, 15, 30]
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
    df["trade_date"] = df.index.date
    df["time_of_day"] = df.index.time

    opening_mask = df["time_of_day"] <= pd.Timestamp(OPENING_WINDOW_END).time()
    opening = df.loc[opening_mask].groupby("trade_date").agg(open_high=("high", "max"), open_low=("low", "min"))
    df = df.join(opening[["open_high", "open_low"]], on="trade_date")

    post_opening = ~opening_mask
    up_break_bar = post_opening & (df["close"] > df["open_high"])
    down_break_bar = post_opening & (df["close"] < df["open_low"])

    first_up = up_break_bar & ~up_break_bar.groupby(df["trade_date"]).cumsum().shift(1).fillna(0).astype(bool)
    first_down = down_break_bar & ~down_break_bar.groupby(df["trade_date"]).cumsum().shift(1).fillna(0).astype(bool)

    df["break_dir"] = 0
    df.loc[first_up & df["open_high"].notna(), "break_dir"] = 1
    df.loc[first_down & df["open_low"].notna(), "break_dir"] = -1

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["break_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    break_bars = df[df["break_dir"] != 0]
    print(f"\n  --- opening-range breaks (up+down pooled, n={len(break_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = break_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS break (continuation)" if res.point_estimate > 0 else "CONTRADICTS break (fade)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    n_up = (sig["break_dir"] == 1).sum()
    n_down = (sig["break_dir"] == -1).sum()
    print(f"Opening-range up-breaks: {n_up:,}  down-breaks: {n_down:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance at the same horizon --")
    print("and, per this session's own relearned lesson, checked year-by-year before being trusted.")
    print("Staleness gate (Part II Sec II.7): opening-range breakout is a famous public pattern -- any")
    print("positive result is treated with extra suspicion until it survives that check.")


if __name__ == "__main__":
    main()
