"""OHLC-Based Technical Edge Discovery Program -- literature-motivated
screen: sign-only return autocorrelation by lag (1 through 5 minutes).

Motivated by established market-microstructure theory (bid-ask bounce
and non-synchronous trading, e.g. Roll 1984; Conrad & Kaul 1988 on
decomposing sources of return predictability) -- NOT by the specific,
unverified single-author 2026 preprint encountered during this session's
own literature search (flagged explicitly to the owner as unreliable:
non-peer-reviewed, no listed institution, suspiciously exact topical
match). The GENERAL IDEA -- that lag-1 return autocorrelation is often
contaminated by mechanical bid-ask-bounce effects unrelated to genuine
directional predictability, and that testing SIGN specifically (not
signed magnitude) at several distinct lags can separate a real
directional signal from mechanical noise -- rests on long-established,
credible academic literature, independent of that specific preprint.

Genuinely distinct from every prior screen: tests raw single-bar-to-
single-bar SIGN persistence/reversal at 5 separate short lags (1-5
minutes) directly, using only the DIRECTION of each bar's own return
(not magnitude, not a z-scored threshold, not a streak count) -- Phase A
screen 2 (consecutive-bar streaks) tested multi-bar RUNS of the same
direction, a different construction from single-lag sign
autocorrelation tested independently at each lag.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start; a year-by-year
replication check will be run before any promising dev/validation-
passing result is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: for each lag k in {1,2,3,4,5}, and each RTH bar t, define
sign[t] = sign(close[t]-open[t]) (flat bars excluded). Test whether
sign[t] predicts sign[t+k] via the mean of sign[t]*ret[t+k] (a signed
forward return, positive if lag-k continuation, negative if lag-k
reversal) across the full RTH sample -- this directly isolates the SIGN
channel (does today's own direction predict tomorrow's direction) from
a magnitude-driven artifact, since sign[t] is a pure +-1/-1/0 indicator,
never a continuous magnitude-weighted quantity.

Mechanism, named loser (Part II Sec II.6): at very short lags (1-2
minutes), a genuine bid-ask-bounce/non-synchronous-trading artifact would
show up as NEGATIVE sign autocorrelation with NO real economic content
(no exploitable counterparty, since it reflects quote mechanics, not
mispricing). A genuine directional effect at a slightly longer lag (3-5
minutes) would need a real behavioral story -- momentum-chasers or
slow-to-react participants on the losing side of a real, if short-lived,
informational or order-flow imbalance. Tested at every lag without
assuming which (if any) shows a genuine signal.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
LAGS = [1, 2, 3, 4, 5]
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
    df["bar_sign"] = np.sign(df["close"] - df["open"])  # +1, -1, or 0 (flat)

    for k in LAGS:
        fwd_ret = df["log_close"].shift(-k) - df["log_close"]
        df[f"signed_fwd_ret_lag{k}"] = df["bar_sign"] * fwd_ret
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    nonflat = df[df["bar_sign"] != 0]
    for k in LAGS:
        sub = nonflat.dropna(subset=[f"signed_fwd_ret_lag{k}"])
        ys = sub[f"signed_fwd_ret_lag{k}"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL (sign-based)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  lag={k}min: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.8f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.8f},{res.ci_high:+.8f}]")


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
    print("Motivated by established microstructure theory (bid-ask bounce), not by the unverified")
    print("preprint encountered this session. Split-sample discipline (Part I Sec 10): only encouraging")
    print("if BOTH blocks agree in sign and significance at the SAME lag -- checked year-by-year")
    print("before being trusted, per this session's own relearned lesson.")


if __name__ == "__main__":
    main()
