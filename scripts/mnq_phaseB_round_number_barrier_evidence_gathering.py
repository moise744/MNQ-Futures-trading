"""OHLC-Based Technical Edge Discovery Program -- literature-grounded
screen: round-number psychological price barriers, following the
well-established academic literature on round-number effects in
financial markets (e.g. Donaldson & Kim 1993, "Price Barriers in the
Dow Jones Industrial Average," Journal of Financial and Quantitative
Analysis, documenting multiples of 100/1000 as temporary support/
resistance on the DJIA; a broader literature on round-number order
clustering and psychological barriers across equity indices, FX, and
commodities).

Per the owner's own explicit direction this session ("read academic
papers... deep research... never give up"), grounded in established
literature (Part II Sec II.11's own source hierarchy).

Genuinely distinct from every prior screen in this session: uses FIXED,
STATIC round-number price levels (multiples of 100 index points), not a
dynamically-computed level (a confirmed swing point, a prior-day high/
low, an opening range, or a rolling statistic) -- every earlier
level-based screen this session used a level that moves with the
market's own recent price action; this one uses levels fixed in advance
by the number system itself, independent of any price history.

Mechanism, named loser (Part II Sec II.6): round numbers act as cognitive
shortcuts/reference points for a meaningful fraction of market
participants (a documented finding, not assumed) -- limit orders
disproportionately cluster at round levels. BARRIER/REJECTION: a
round-number level attracts resting orders on both sides, causing price
to reject it (fail to cross) more often than a comparably-sized non-round
level would; late participants who bought/sold anticipating a clean break
are the losing counterparty when it fails. BARRIER-BREAK-ACCELERATION: if
a round level is eventually broken, the very fact that it required
absorbing a disproportionate concentration of resting orders may signal
genuine conviction, and the break accelerates. Both tested, neither
assumed.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start; a year-by-year
replication check will be run before any promising dev/validation-
passing result is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: round levels = multiples of ROUND_INCREMENT (100 points,
matching the Donaldson & Kim convention for a similarly-scaled index
instrument). The first RTH bar whose close crosses a round level (from
below to above, or above to below) relative to the immediately preceding
bar's own close defines the event -- no lookahead, since this only
compares two adjacent, already-closed bars. Forward 5/10/15-minute
return signed onto the crossing's own direction.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
ROUND_INCREMENT = 100.0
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

    prev_close = df["close"].shift(1)
    cur_level = np.floor(df["close"] / ROUND_INCREMENT)
    prev_level = np.floor(prev_close / ROUND_INCREMENT)

    cross_up = cur_level > prev_level
    cross_down = cur_level < prev_level

    df["cross_dir"] = 0
    df.loc[cross_up, "cross_dir"] = 1
    df.loc[cross_down, "cross_dir"] = -1

    for h in FORWARD_HORIZONS:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["cross_dir"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    cross_bars = df[df["cross_dir"] != 0]
    print(f"\n  --- round-100 level crossings (up+down pooled, n={len(cross_bars):,}) ---")
    for h in FORWARD_HORIZONS:
        sub = cross_bars.dropna(subset=[f"fwd_ret_signed_{h}m"])
        ys = sub[f"fwd_ret_signed_{h}m"].to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "ACCELERATION (continuation)" if res.point_estimate > 0 else "REJECTION (fade back through level)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")
    print(f"Price range in sample: {rth['close'].min():.1f} .. {rth['close'].max():.1f}")

    sig = build_signal(rth)
    n_up = (sig["cross_dir"] == 1).sum()
    n_down = (sig["cross_dir"] == -1).sum()
    print(f"Round-{ROUND_INCREMENT:.0f} up-crossings: {n_up:,}  down-crossings: {n_down:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Literature-grounded (Donaldson & Kim 1993-style round-number barriers). Split-sample")
    print("discipline (Part I Sec 10): only encouraging if BOTH blocks agree in sign and significance --")
    print("checked year-by-year before being trusted, per this session's own relearned lesson.")


if __name__ == "__main__":
    main()
