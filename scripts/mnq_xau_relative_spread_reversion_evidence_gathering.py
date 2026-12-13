"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.219+)
-- continuing the fourth-independent-directional-edge search: a fresh
CROSS-INSTRUMENT PAIRS/SPREAD-reversion test between MNQ and XAU/USD,
genuinely distinct from the already-tested "risk-off contagion" screen
(v22.140, NULL, which tested whether an extreme move in ONE instrument
predicts the OTHER's own forward return). This screen instead asks
whether an extreme DIVERGENCE between the two instruments' own SAME-DAY
returns (a relative-performance "spread") tends to re-narrow over the
following days -- a classical pairs-trading/relative-value mean
-reversion question, never asked on this pairing before.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: REVERSION account -- MNQ and XAU/USD, while not tightly
co-integrated, share a common macro-risk-sentiment component; a
same-day divergence extreme enough to be unusual relative to their own
recent joint history plausibly reflects a temporary, idiosyncratic
imbalance (thin liquidity in one leg, a instrument-specific news item)
that relative-value/basket flows correct once broader participation
returns, narrowing the spread. CONTINUATION account -- an extreme
divergence reflects a genuine regime shift in the relationship between
the two instruments (e.g. a real growth-vs-safe-haven rotation), which
should persist rather than reverse.

Construction: daily. MNQ full-RTH-session return and XAU/USD full-NY
-session return, aligned on the same UTC calendar date. spread =
MNQ_ret - XAU_ret, causally z-scored against a trailing 60-day rolling
distribution (to control for MNQ's and XAU's own very different typical
volatility scales, avoiding a naive raw-return comparison). Extreme
-decile spread day defines the event; forward target = the RAW LEVEL of
the FOLLOWING day's own spread (not a difference against today's own
already-extreme value -- see Sec 4 below), signed onto the NEGATIVE of
today's own spread sign (i.e. does the spread reversion account's own
predicted re-narrowing show up in tomorrow's own spread level).

IMPORTANT CONSTRUCTION NOTE (caught before trusting any result): an
earlier draft of this screen used `next_spread - spread` (the CHANGE in
the spread) as the forward target. Conditioning that quantity on an
already-selected EXTREME value of `spread` is a textbook
regression-to-the-mean artifact -- subtracting an extreme baseline from
a roughly-independent next value manufactures an apparent "reversion"
signal purely mechanically (E[next_spread - spread | spread=c] =
E[next_spread] - c approx -c whenever next_spread is close to
independent of today's own value, regardless of whether next_spread
itself is genuinely predictable at all). Fixed by testing the RAW LEVEL
of next_spread directly, matching the construction convention used by
every other "extreme X predicts forward Y" screen in this program.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Cross-asset
independence (Part I Sec 22) -- this treats the PAIR as its own object
of study, not pooling either instrument's own data to inflate either
one's own sample; a positive result here would need its own dedicated
future work before being converted into a strategy on either
instrument. Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range as load_xauusd_range
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

ZSCORE_WINDOW = 60
DECILE = 0.10
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel() -> pd.DataFrame:
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    mnq_full = load_continuous_front_month(roll_adjust=True)
    mnq_rth = to_rth(mnq_full)
    mnq_rth = mnq_rth.copy()
    mnq_rth["utc_date"] = mnq_rth.index.tz_convert("UTC").date
    mnq_daily = mnq_rth.groupby("utc_date").agg(mnq_open=("open", "first"), mnq_close=("close", "last"))
    mnq_daily["mnq_ret"] = np.log(mnq_daily["mnq_close"] / mnq_daily["mnq_open"])

    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    xau_full = load_xauusd_range("2020-01-01", "2025-12-31")
    xau_ny = build_ny_session(xau_full)
    xau_daily = xau_ny.groupby("trade_date").agg(xau_open=("open", "first"), xau_close=("close", "last"))
    xau_daily["xau_ret"] = np.log(xau_daily["xau_close"] / xau_daily["xau_open"])
    xau_daily.index = pd.to_datetime(xau_daily.index).date

    panel = mnq_daily[["mnq_ret"]].join(xau_daily[["xau_ret"]], how="inner")
    panel.index = pd.to_datetime(panel.index)
    panel = panel.sort_index()
    panel["spread"] = panel["mnq_ret"] - panel["xau_ret"]

    trailing_std = panel["spread"].shift(1).rolling(ZSCORE_WINDOW).std()
    trailing_mean = panel["spread"].shift(1).rolling(ZSCORE_WINDOW).mean()
    panel["spread_z"] = (panel["spread"] - trailing_mean) / trailing_std

    panel["next_spread"] = panel["spread"].shift(-1)
    panel["spread_change"] = panel["next_spread"] - panel["spread"]
    return panel.dropna(subset=["spread_z", "spread_change"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    lo_thresh = block["spread_z"].quantile(DECILE)
    hi_thresh = block["spread_z"].quantile(1 - DECILE)
    extreme = block[(block["spread_z"] <= lo_thresh) | (block["spread_z"] >= hi_thresh)].copy()
    print(f"  n extreme-spread days: {len(extreme):,} (of {len(block):,} total)")

    signed = (extreme["next_spread"] * -np.sign(extreme["spread_z"])).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "REVERSION (tomorrow's spread sits closer to/past zero)" if res.point_estimate > 0 else "CONTINUATION (tomorrow's spread extends the same way)"
    print(f"  raw next-day spread level signed onto reversion direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    panel = build_panel()
    print(f"\nTotal usable trading days with both instruments (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("MNQ/XAU-USD relative-performance spread reversion -- a genuinely new pairs-trading-style")
    print("question, distinct from the already-tested one-instrument-predicts-the-other screen (v22.140).")


if __name__ == "__main__":
    main()
