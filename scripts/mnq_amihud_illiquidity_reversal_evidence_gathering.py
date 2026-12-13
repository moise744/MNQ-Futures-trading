"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.160+) --
continuing the fourth-independent-edge search with strong economic
motivation: the Amihud (2002) illiquidity ratio, ILLIQ = |return| /
dollar volume, one of the most widely-cited liquidity measures in
empirical asset pricing (Amihud, "Illiquidity and stock returns:
cross-section and time-series effects," Journal of Financial Markets).
Never tested in this program -- methodologically distinct from every
prior "extreme move" screen (v19.1's own z-scored return, the multi-day
extreme-move family, etc.), all of which measure magnitude relative to
TRAILING VOLATILITY. Amihud instead measures a price move relative to
the VOLUME/PARTICIPATION that produced it -- decoupling "how big was the
move" from "how much genuine two-sided trading backed it," a genuinely
different dimension.

Mechanism, named loser (Part II Sec II.6): a bar with a large price move
on THIN volume (high Amihud ratio) reflects price pressure from a small
number of aggressive, liquidity-demanding trades rather than broad
two-sided participation -- a classic temporary-price-impact signature.
Liquidity providers who let the price run too far without proportional
volume behind it are the named losing side once normal two-sided
liquidity reasserts and the price partially reverts (REVERSAL account).
A CONTINUATION account (thin-volume moves reflect a genuine, still-
unfolding informational surprise nobody has had time to trade against
yet) is tested with equal seriousness.

Construction: RTH-only, OHLC+volume. 5-minute bars (resampled from
1-minute); ILLIQ = |log return| / dollar volume (volume x close, in
index-point-dollar terms), causally z-scored against a trailing 20-day
rolling distribution of the same 5-minute ILLIQ series (shifted, no
lookahead); top-decile ILLIQ_z defines an event; direction = sign of
that bar's own return; forward 5/10/15-minute return signed onto that
direction (positive = continuation, negative = reversal).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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

BAR_MINUTES = 5
ZSCORE_TRAILING_DAYS = 20
EXTREME_DECILE = 0.90
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    bars = rth.resample(f"{BAR_MINUTES}min", label="right", closed="left").agg(
        open=("open", "first"), high=("high", "max"), low=("low", "min"),
        close=("close", "last"), volume=("volume", "sum"),
    ).dropna(subset=["open"])

    bars["ret"] = np.log(bars["close"]) - np.log(bars["open"])
    dollar_vol = bars["volume"] * bars["close"]
    bars["illiq"] = bars["ret"].abs() / dollar_vol.replace(0, np.nan)

    # Causal z-score: trailing ~20-trading-day window of 5-min bars, shifted so today's own
    # still-forming distribution never normalizes its own bars.
    n_bars_per_day = int(390 / BAR_MINUTES)  # RTH is ~390 minutes
    window = ZSCORE_TRAILING_DAYS * n_bars_per_day
    trailing_mean = bars["illiq"].rolling(window, min_periods=window).mean().shift(1)
    trailing_std = bars["illiq"].rolling(window, min_periods=window).std().shift(1)
    bars["illiq_z"] = (bars["illiq"] - trailing_mean) / trailing_std
    bars["direction"] = np.sign(bars["ret"])
    return bars


def run_block(bars: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = bars[(bars.index >= pd.Timestamp(start, tz="America/New_York")) &
                 (bars.index <= pd.Timestamp(end, tz="America/New_York"))]
    valid = block.dropna(subset=["illiq_z"])
    threshold = valid["illiq_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["illiq_z"] >= threshold) & (valid["direction"] != 0)]
    print(f"  n extreme-illiquidity events: {len(events):,}")

    log_close = np.log(block["close"])
    for h_min in FORWARD_HORIZONS_MIN:
        h_bars = max(1, h_min // BAR_MINUTES)
        fwd = log_close.shift(-h_bars) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h_min}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    bars = build_signal(rth)

    run_block(bars, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(bars, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the Amihud (2002) illiquidity ratio -- a price move normalized by the volume behind")
    print("it, distinct from every prior magnitude-only-by-volatility 'extreme move' construction.")


if __name__ == "__main__":
    main()
