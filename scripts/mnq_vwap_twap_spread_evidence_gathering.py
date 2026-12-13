"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.283+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh OHLC+volume construction: the spread between the
session's own cumulative VWAP (volume-weighted average price) and its
own cumulative TWAP (a plain, UNWEIGHTED average of the same per-bar
typical prices). This spread reveals WHERE within the session's own
early price range volume has concentrated -- VWAP > TWAP means more
volume transacted at the HIGHER prices reached so far; VWAP < TWAP means
more volume transacted at the LOWER prices. Genuinely distinct from the
A/D line (v22.29, NULL for discrimination -- a per-bar CLOSE-LOCATION-
weighted running sum, not a comparison against an unweighted benchmark
of the same underlying prices) and from volume-weighted body location
(v22.4, NULL -- a per-bar measure, not a cumulative session-level one).

Mechanism, named loser (Part II Sec II.6): CONTINUATION account -- heavy
volume concentrating at the higher prices already reached (VWAP > TWAP)
reflects genuine, committed buying pressure willing to pay up, which
should persist; the symmetric account holds for VWAP < TWAP and further
downside. EXHAUSTION/REVERSAL account -- a large positive spread instead
reflects a buying CLIMAX (participants chasing an already-elevated
price), which should mean-revert once that late-stage buying pressure is
exhausted; symmetric for the downside case. Both tested with equal
seriousness.

Construction: RTH-only, OHLC+volume. Typical price = (high+low+close)/3
per bar. Cumulative TWAP = running mean of typical price (unweighted);
cumulative VWAP = running volume-weighted mean of typical price; both
reset each trading day. Spread measured at the 60-minute mark (10:30 ET)
predicts the REMAINDER of the session's own return (10:30 to RTH close),
signed onto the spread's own sign at that measurement point.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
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
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

MEASURE_TIME = "10:30"  # 60 minutes into RTH
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    typical = (rth["high"] + rth["low"] + rth["close"]) / 3.0

    grp = rth.groupby("trade_date")
    cum_count = grp.cumcount() + 1
    twap = typical.groupby(rth["trade_date"]).cumsum() / cum_count
    vwap_num = (typical * rth["volume"]).groupby(rth["trade_date"]).cumsum()
    vwap_den = rth["volume"].groupby(rth["trade_date"]).cumsum().replace(0, np.nan)
    vwap = vwap_num / vwap_den

    rth["spread"] = vwap - twap

    records = []
    for d, day_grp in rth.groupby("trade_date"):
        target = pd.Timestamp.combine(d, pd.Timestamp(MEASURE_TIME).time()).tz_localize(day_grp.index.tz)
        measure = day_grp[day_grp.index <= target]
        remainder = day_grp[day_grp.index > target]
        if measure.empty or remainder.empty:
            continue
        spread_at_measure = measure["spread"].iloc[-1]
        anchor_close = measure["close"].iloc[-1]
        session_close = remainder["close"].iloc[-1]
        remainder_ret = np.log(session_close) - np.log(anchor_close)
        records.append({"trade_date": d, "spread": spread_at_measure, "remainder_ret": remainder_ret})
    return pd.DataFrame.from_records(records).set_index("trade_date")


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(pd.to_datetime(panel.index) >= pd.Timestamp(start)) & (pd.to_datetime(panel.index) <= pd.Timestamp(end))]
    block = block[block["spread"] != 0]
    direction = np.sign(block["spread"])
    signed = block["remainder_ret"] * direction
    print(f"  n days: {len(block):,}")
    res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/EXHAUSTION"
    print(f"    mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    panel = build_panel(rth)
    print(f"Total qualifying days: {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether the session VWAP-TWAP spread at 10:30 predicts the remaining session's own return.")


if __name__ == "__main__":
    main()
