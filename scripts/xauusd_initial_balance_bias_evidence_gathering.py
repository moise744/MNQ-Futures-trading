"""XAU/USD track (RESEARCH_RULES.md v22.78+) -- a fresh test of the Auction
Market Theory "Initial Balance" (IB) concept, already tested on MNQ
(v22.52, NULL) but never tested on XAU/USD. Built and parameterized
entirely fresh for this instrument, per Part I Sec 2/22's own cross-
asset-independence requirement -- no assumption the MNQ null transfers.

Mechanism, named loser (Part II Sec II.6): a CONTINUATION account (the
classic Market Profile "trend day" reading -- the IB reveals a genuine
early imbalance that persists through the rest of the session) vs. a
REVERSAL account (the IB forms during a comparatively thin opening
window and overreacts, correcting as later, higher-volume flow
reasserts fair value). Both tested with equal seriousness.

Construction: NY-session-only (matching this track's own established
convention for return-based intraday constructions). IB = first 60
minutes of the NY session's own high/low; bias = +1/-1 by which side of
the IB midpoint price sits on at minute 60; forward return = remainder
of the NY session, signed onto bias.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

IB_MINUTES = 60
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_events(ny: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for day, g in ny.groupby("trade_date"):
        g = g.sort_index()
        if len(g) < IB_MINUTES + 30:
            continue
        ib = g.iloc[:IB_MINUTES]
        ib_mid = (ib["high"].max() + ib["low"].min()) / 2.0
        price_at_ib_end = ib["close"].iloc[-1]
        bias = 1 if price_at_ib_end > ib_mid else -1
        rest = g.iloc[IB_MINUTES:]
        if len(rest) < 10:
            continue
        rest_ret = np.log(rest["close"].iloc[-1]) - np.log(rest["close"].iloc[0])
        rows.append({"trade_date": day, "bias": bias, "rest_ret": rest_ret})
    df = pd.DataFrame(rows)
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    return df.set_index("trade_date").sort_index()


def run_block(events: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events.index >= pd.Timestamp(start)) & (events.index <= pd.Timestamp(end))]
    signed = (block["rest_ret"] * block["bias"]).tolist()
    print(f"  n days: {len(signed):,}")
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (trend day)" if res.point_estimate > 0 else "REVERSAL"
    print(f"  Rest-of-session return signed onto IB bias: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    events = build_daily_events(ny)

    run_block(events, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Fresh Initial-Balance-bias test on XAU/USD (already NULL on MNQ, v22.52) -- built and")
    print("parameterized independently, no assumption of transfer.")


if __name__ == "__main__":
    main()
