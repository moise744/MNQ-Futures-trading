"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase E, first
screen: multi-timeframe structure. Genuinely distinct from every prior
screen: uses a HIGHER timeframe (15-minute bars) to establish trend
context, and a LOWER timeframe (1-minute) reversal/pullback signal
within that context as the actual entry -- the multi-timeframe
alignment-vs-disagreement idea named explicitly in Part I Sec 5 and
Sec 25 Phase E.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start, plus this session's
own relearned lesson (year-by-year replication before any promising
dev/validation-passing result is reported as encouraging), plus this
session's own newly-added volatility-regime-conditioning discipline
(Phase D) -- carried forward as a further honesty check if relevant.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: resample RTH 1-minute bars to 15-minute bars (causal,
non-overlapping, aligned to session open). The 15-minute HIGHER-TIMEFRAME
trend context at any given 1-minute bar is defined by the two most
recently CLOSED (not the currently-forming) 15-minute bars: UP context if
the most recently closed 15m bar's own close > the closed 15m bar before
that (a simple 2-bar higher-TF momentum read, using only fully-settled
bars -- never the still-forming current 15m bar); DOWN context is the
mirror image. Within that established context, the LOWER-TIMEFRAME entry signal
is a 1-minute pullback: the first 1-minute bar, after the higher-TF
context has been established, whose own close reverses against the most
recent 1-minute directional move (a naive 1-bar reversal-of-the-immediate
move, used only as a candidate ENTRY TRIGGER within the higher-TF
context, not as a standalone signal). Forward 5/10/15-minute return
signed onto the higher-TF context's own direction (does entering on a
lower-TF pullback, within an established higher-TF trend context,
predict continuation of that higher-TF trend).

Mechanism, named loser (Part II Sec II.6): a higher-timeframe trend
context aligned with a lower-timeframe pullback entry is one of the most
common technical-analysis prescriptions (buy pullbacks in an uptrend,
sell rallies in a downtrend) -- STALENESS RISK (Part II Sec II.7)
applies explicitly, this is a famous, widely-taught pattern. NAMED LOSER:
if real, late trend-followers entering purely on lower-timeframe noise
without the higher-TF context are the structurally uninformed
counterparty being systematically avoided by this alignment. Tested
without assuming it works (a genuinely open, staleness-flagged question).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
HTF_MINUTES = 15
FORWARD_HORIZONS = [5, 10, 15]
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
    df["bar_dir"] = np.sign(df["close"] - df["open"])

    # 15-minute higher-timeframe bars, resampled per trading day so the window always aligns to
    # the session's own 09:30 open (never a bare clock-time resample that could straddle sessions).
    # label="right" is essential here: the default label="left" would tag a bar covering
    # [09:30,09:45) with the timestamp 09:30, making its own close falsely appear "known" as of
    # the bin's own START rather than its end -- a genuine lookahead bug. label="right" tags it
    # 09:45, matching when that information is actually first available.
    htf_closes = []
    for date, day_df in df.groupby("trade_date"):
        day_close = day_df["close"].resample(
            f"{HTF_MINUTES}min", origin=day_df.index[0], label="right", closed="left"
        ).last().dropna()
        htf_closes.append(day_close)
    htf = pd.concat(htf_closes).sort_index()

    # At each 1-minute bar, find the two most recently CLOSED 15-minute bars (strictly before the
    # current 1-minute bar's own timestamp -- no lookahead into a still-forming 15m bar).
    htf_shifted = htf.reindex(df.index, method="ffill")
    # A 15m bar is only "closed" once its own period has fully elapsed; using ffill on the HTF
    # series already only exposes bars whose own timestamp (bar END, since .last() labels by the
    # window's last observed minute) is <= the current 1-minute bar's own timestamp.
    df["htf_close"] = htf_shifted
    df["htf_close_prev"] = df["htf_close"].where(df["htf_close"] != df["htf_close"].shift(1)).ffill()
    # The PREVIOUS distinct HTF close relative to htf_close_prev itself (i.e. the second-most-recent
    # closed 15m bar), found via the same distinct-value tracking one level further back.
    distinct_htf = df["htf_close"].where(df["htf_close"] != df["htf_close"].shift(1))
    distinct_htf_vals = distinct_htf.dropna()
    htf_context = pd.Series(0, index=df.index)
    if len(distinct_htf_vals) > 1:
        prev_htf_val = distinct_htf_vals.shift(1).reindex(df.index, method="ffill")
        cur_htf_val = df["htf_close_prev"]
        htf_context = np.sign(cur_htf_val - prev_htf_val).fillna(0).astype(int)
    df["htf_context"] = htf_context

    # Lower-timeframe pullback entry: the first 1-minute bar whose own bar_dir is OPPOSITE the
    # immediately preceding bar's own bar_dir (a naive single-bar reversal-of-the-immediate-move),
    # used only within an already-established, non-zero higher-TF context.
    pullback = (df["bar_dir"] != 0) & (df["bar_dir"] == -df["bar_dir"].shift(1)) & (df["htf_context"] != 0)
    df["entry_dir"] = 0
    df.loc[pullback, "entry_dir"] = df.loc[pullback, "htf_context"]

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["entry_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    entries = df[df["entry_dir"] != 0]
    print(f"\n  --- multi-timeframe pullback entries (n={len(entries):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = entries.dropna(subset=[f"fwd_ret_signed_{h}m"])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONFIRMS HTF trend" if res.point_estimate > 0 else "CONTRADICTS HTF trend"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    n_up = (sig["entry_dir"] == 1).sum()
    n_down = (sig["entry_dir"] == -1).sum()
    print(f"Uptrend-context pullback entries: {n_up:,}  Downtrend-context pullback entries: {n_down:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance at the same horizon --")
    print("and, per this session's own relearned lesson, checked year-by-year before being trusted.")
    print("Staleness gate (Part II Sec II.7): HTF-trend + LTF-pullback is a famous public prescription.")


if __name__ == "__main__":
    main()
