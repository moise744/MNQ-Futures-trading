"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.64+) --
a genuinely fresh, more SPECIFIC day-of-week candidate than the already-
tested day-of-week screen (v19.12, MARGINAL for Monday, later traced
substantially to a single unusual year): "Turnaround Tuesday," a popular
discretionary-trading belief that Monday's own directional move tends to
reverse on Tuesday. This is a CONDITIONAL, cross-day interaction (does
Monday's own return predict Tuesday's own return), genuinely distinct
from v19.12's own construction (each weekday's own UNCONDITIONAL average
return, tested independently, with no cross-day interaction at all).

Mechanism, named loser (Part II Sec II.6): a REVERSAL account -- Monday's
own move (often driven by weekend news digestion and thinner, gap-prone
trading) may overextend, with Tuesday's own more considered, higher-
participation session correcting the excess, structurally wrong-footing
Monday's own late trend-followers. A CONTINUATION account -- Monday's own
move instead reflects a genuine, still-unfolding shift that Tuesday's
own session continues to price in, wrong-footing Monday's own
counter-trend traders instead. Both tested with equal seriousness.

Construction: RTH-only, pure OHLC. Monday's own full-session (open-to-
close) return, signed; Tuesday's own full-session return (the
IMMEDIATELY FOLLOWING Tuesday, skipping any week with a Monday holiday
so the pairing is genuine), signed onto Monday's own direction. A
positive result = failed reversal/continuation; a negative result =
Turnaround Tuesday confirmed.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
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

BLOCK_SIZE = 5  # daily-level series
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(open=("open", "first"), close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily["full_day_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    daily["dow"] = daily.index.dayofweek  # Monday=0, Tuesday=1
    return daily.sort_index()


def build_monday_tuesday_pairs(daily: pd.DataFrame) -> pd.DataFrame:
    dates = daily.index.tolist()
    date_pos = {d: i for i, d in enumerate(dates)}
    rows = []
    for d, row in daily.iterrows():
        if row["dow"] != 0:
            continue
        pos = date_pos[d]
        if pos + 1 >= len(dates):
            continue
        next_d = dates[pos + 1]
        if daily.loc[next_d, "dow"] != 1:
            continue  # the immediately following trading day isn't a genuine Tuesday (holiday-shifted week)
        rows.append({"monday_date": d, "monday_ret": row["full_day_ret"], "tuesday_ret": daily.loc[next_d, "full_day_ret"]})
    return pd.DataFrame(rows).set_index("monday_date")


def run_block(pairs: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = pairs[(pairs.index >= pd.Timestamp(start)) & (pairs.index <= pd.Timestamp(end))].dropna()
    monday_dir = np.sign(block["monday_ret"])
    events = block[monday_dir != 0]
    signed = (events["tuesday_ret"] * np.sign(events["monday_ret"])).tolist()
    print(f"  n Monday->Tuesday pairs: {len(signed):,}")
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "TURNAROUND (reversal)"
    print(f"  Tuesday return signed onto Monday's own direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)
    pairs = build_monday_tuesday_pairs(daily)

    run_block(pairs, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(pairs, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the popular 'Turnaround Tuesday' belief -- a CONDITIONAL, cross-day interaction, genuinely")
    print("distinct from the already-tested unconditional day-of-week screen (v19.12). Continuation and")
    print("turnaround pre-registered as equally plausible, informative outcomes.")


if __name__ == "__main__":
    main()
