"""XAU/USD track (RESEARCH_RULES.md v22.54+) -- continuing this track's own
independent research order (Part I Sec 25: "session structure"). Tests
whether the already-tested liquidity-sweep-failure-reclaim mechanism
(v22.53, NULL in the New York session) behaves differently in the
LONDON session specifically -- a genuinely well-motivated session choice
for gold, not an arbitrary re-slice: London (via the London Bullion
Market Association's own historical role as the primary global OTC gold
trading hub) has at least as strong a claim to being gold's own
"primary" session as New York does, unlike MNQ (an instrument whose own
primary listing venue and RTH session are unambiguous). Testing the SAME
mechanism in a session with a genuinely different participant
composition and liquidity profile is a legitimate question, not fishing
across sessions for a better-looking result.

Construction: reuses the exact sweep/reclaim/MAE-MFE logic from v22.53
verbatim (Part II Sec II.8), only the session filter changes -- London
(session_label == "london", Europe/London local time for trade_date
grouping) instead of New York. "Prior day" = the immediately preceding
LONDON-session trading day.

Mechanism, named loser: unchanged from v22.53 -- a liquidity sweep beyond
a widely-watched level (here, the prior LONDON session's own high/low)
plausibly triggers stop-loss/breakout-chasing orders that provide
liquidity for a reversal once the initial push exhausts.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.xauusd_sessions import session_label, to_session_time
from engine.xauusd_corpus import load_range
from xauusd_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    run_block,
)

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_london_session(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["session"] = session_label(df["timestamp"])
    london = df[df["session"] == "london"].copy()
    london_local = to_session_time(london, "Europe/London")
    london["trade_date"] = london_local.dt.date
    london = london.set_index("timestamp")
    return london


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    london = build_london_session(full)
    london = build_prior_day_levels(london)

    run_block(london, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END}) -- LONDON session")
    run_block(london, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END}) -- LONDON session")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Same sweep-failure-reclaim mechanism as v22.53 (NY session, NULL), tested in the LONDON session")
    print("instead -- gold's own historical primary trading hub, a genuinely distinct participant/liquidity")
    print("profile, not an arbitrary re-slice.")


if __name__ == "__main__":
    main()
