"""XAU/USD track (RESEARCH_RULES.md v22.218+) -- continuing the fourth
-independent-directional-edge search: a fresh cross-session application
of the "late extreme" idea just tested on MNQ (overnight-to-RTH version,
v22.218, NULL) -- within the Asian/Tokyo session, did the session's own
high or its own low occur LATER (closer to the London open)? Genuinely
distinct from the already-validated Asian-range/London-breakout fade
(v22.67-69, `XAUUSD_ARLB1`), which uses the Asian range's own LEVEL as a
reference for a subsequent breakout; this screen never checks whether
London actually breaks the range at all -- only whether the ORDER in
which the Asian extremes formed carries information about the
following London session's own direction.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- a late-forming Asian extreme
(set close to the London open) reflects genuine, still-building
directional pressure carrying into London. EXHAUSTION account -- a
late-forming extreme in the thinner Asian session reflects an
unsustainable, illiquidity-driven push that reverses once London's own
deeper liquidity resumes price discovery (the same "Judas swing"-style
logic already validated for the RANGE-based version, applied here to
the ORDER-based version instead).

Construction: reuses `build_labeled` from the already-validated
Asian-range/London-breakout screen verbatim (session labeling, no
lookahead). direction = +1 if the Tokyo session's own high occurred
later than its own low, -1 otherwise; forward target = the SAME UTC
date's own full London-session return (close vs. open), signed onto
that direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(full_labeled: pd.DataFrame) -> pd.DataFrame:
    tokyo = full_labeled[full_labeled["session"] == "tokyo"]
    rows = []
    for d, day_df in tokyo.groupby("utc_date"):
        if len(day_df) < 10:
            continue
        day_df = day_df.sort_index()
        high_time = day_df["high"].idxmax()
        low_time = day_df["low"].idxmin()
        if high_time == low_time:
            continue
        direction = 1.0 if high_time > low_time else -1.0
        rows.append({"utc_date": d, "late_extreme_dir": direction})
    tokyo_panel = pd.DataFrame(rows).set_index("utc_date")

    london = full_labeled[full_labeled["session"] == "london"]
    daily_london = london.groupby("utc_date").agg(london_open=("open", "first"), london_close=("close", "last"))

    panel = tokyo_panel.join(daily_london, how="inner")
    panel["london_ret"] = np.log(panel["london_close"] / panel["london_open"])
    panel.index = pd.to_datetime(panel.index)
    return panel.sort_index().dropna(subset=["late_extreme_dir", "london_ret"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    print(f"  n days: {len(block):,}")
    signed = (block["london_ret"] * block["late_extreme_dir"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (London extends the late-extreme direction)" if res.point_estimate > 0 else "EXHAUSTION (London reverses)"
    print(f"  London return signed onto late-Asian-extreme direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    print("Building Asian-late-extreme / London-direction panel...")
    panel = build_daily_panel(labeled)
    print(f"Total usable days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Order-based (which extreme came later) version of the Asian-session idea, genuinely")
    print("distinct from the already-validated range-BASED Judas-swing fade (XAUUSD_ARLB1).")


if __name__ == "__main__":
    main()
