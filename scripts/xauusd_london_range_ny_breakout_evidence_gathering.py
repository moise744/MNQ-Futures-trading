"""XAU/USD track (RESEARCH_RULES.md v22.69+) -- a natural GENERALIZATION test of
the program's own strongest recent finding (the Asian-range/London-open
breakout fade, v22.67-69, "Judas swing"): does the SAME session-
transition-fade mechanism generalize to a DIFFERENT session pair --
the London session's own range broken at the New York open?

This is not a rescue or a re-run of the same idea -- it is a genuinely
distinct, structurally analogous construction (a different session
pair, a different pair of participant bases) that asks an important
scoping question: is "fade the next session's own initial break of the
prior session's own range" a general session-transition phenomenon on
gold, or specific to the Asian-to-London handoff (where the liquidity
and participation gap between sessions is the largest of any pair)?
Both outcomes are genuinely informative -- a generalizing result would
strengthen the case for a general mechanism; a non-generalizing result
would sharpen (not weaken) the original finding's own specificity,
exactly as the overnight-level/round-number replication tests did for
MNQ_CAA1 (v22.23-24).

Mechanism, named loser (Part II Sec II.6): the London session, while
higher-participation than Tokyo, is itself thinner than the New York
session specifically in gold (COMEX/NY is the natural home market for
USD-denominated gold pricing) -- NY's own larger participants may use
the initial break of London's own range to sweep resting stops before
reversing, the same account already confirmed for the Asian/London
pair, applied one session later.

Construction: identical to the parent screen's own frozen logic, with
the reference range and breakout session swapped (London day's own
high/low -> NY session's own first close beyond it). Reuses the parent
script's own `build_labeled` verbatim; the breakout-detection loop is
adapted (not reused as a black box) since the session-column values
differ.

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
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

FORWARD_HORIZONS_MIN = [15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_breakouts(full: pd.DataFrame) -> pd.DataFrame:
    london = full[full["session"] == "london"]
    london_hi = london.groupby("utc_date")["high"].max()
    london_lo = london.groupby("utc_date")["low"].min()

    ny = full[full["session"] == "new_york"].copy()
    ny["london_hi"] = ny["utc_date"].map(london_hi)
    ny["london_lo"] = ny["utc_date"].map(london_lo)

    closes = ny["close"].to_numpy()
    lhi, llo = ny["london_hi"].to_numpy(), ny["london_lo"].to_numpy()
    dates = ny["utc_date"].to_numpy()

    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(ny), dtype=int)
    for i in range(len(ny)):
        if np.isnan(lhi[i]):
            continue
        d = dates[i]
        if closes[i] > lhi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        if closes[i] < llo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    ny["break_dir"] = direction
    return ny


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    ny_marked = find_breakouts(block)
    events = ny_marked[ny_marked["break_dir"] != 0].copy()
    print(f"  n breakout events: {len(events):,} ({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    run_block(labeled, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(labeled, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Generalization test of the Asian-range/London-breakout fade (v22.67-69) to a different session")
    print("pair (London range / NY-open breakout). Either outcome is informative about scope.")


if __name__ == "__main__":
    main()
