"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.41+) --
a genuinely fresh CFTC Commitment-of-Traders category never tested in this
program: DEALER/INTERMEDIARY net positioning in the full-size E-mini
Nasdaq-100 futures contract (CFTC code 209742). Distinct from the
already-tested Asset Manager and Leveraged Fund categories (v20.4, both
NULL) -- Dealers/Intermediaries (banks, broker-dealers) are a structurally
different participant type: predominantly market-makers and options-book
hedgers facilitating client flow, rather than directional, conviction-
driven position-takers.

Mechanism, named loser (Part II Sec II.6), both tested, neither assumed:
a MIRRORING account -- since dealers largely take the other side of
client flow (option hedging, market-making), their own net position is
substantially a MECHANICAL REFLECTION of client demand, meaning extreme
dealer positioning could itself proxy for extreme, potentially crowded,
CLIENT positioning in the opposite direction -- a genuinely different
causal story from Asset Manager/Leveraged Fund positioning (which is
itself the client-side conviction position). An informed-flow account is
also tested, symmetric to the AM/LF screen's own framing: if dealer
positioning shifts reflect dealers' own informed adjustment to changing
market conditions (not pure mechanical hedging), a rising net-long could
instead predict continued strength. Both directions tested with equal
seriousness.

NQ (full-size E-mini) used as a disclosed proxy for MNQ's own
institutional positioning (identical underlying index, different
multiplier only), consistent with the already-established convention
(v20.4). Data: `data/cftc_cot/nq_eminis_dealer_weekly.csv` (Dealer
long/short, weekly since 2010) -- already owned, no new download.

Reuses the exact publish-lag/panel-construction infrastructure from the
already-tested v20.4 COT screen verbatim (`next_monday_strictly_after`,
`build_daily_closes`, `build_panel`, `run_block`) per Part II Sec II.8's
reuse discipline -- only the data source (dealer, not TFF) and its own
column names differ.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Standard dev
2020-2022/validation 2023-2025 two-gate split computed openly from the
start (Part I Sec 10).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from mnq_cot_nq_eminis_positioning_direction_evidence_gathering import (
    build_daily_closes,
    build_panel,
    run_block,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

COT_PATH = Path(__file__).resolve().parent.parent / "data" / "cftc_cot" / "nq_eminis_dealer_weekly.csv"
FULL_START, FULL_END = date(2020, 1, 1), date(2025, 12, 31)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    print("Loading MNQ RTH bars 2020-2025 (full range for this session's own standard two-gate split)...")
    rth = build_rth_bars(FULL_START, FULL_END)
    daily = build_daily_closes(rth)

    print("Loading NQ (E-mini Nasdaq-100, CFTC code 209742) DEALER COT data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["report_date"])

    print(f"\n{'=' * 90}\nDealer/Intermediary net positioning z-score -> forward week MNQ return\n{'=' * 90}")
    panel = build_panel(cot, daily, "d_long", "d_short")
    print(f"  Total weekly observations (2020-2025): {len(panel)}")
    print(f"\n  DEVELOPMENT ({DEV_START}..{DEV_END}):")
    run_block(panel, (DEV_START, DEV_END), "Dealer")
    print(f"\n  VALIDATION ({VAL_START}..{VAL_END}):")
    run_block(panel, (VAL_START, VAL_END), "Dealer")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A genuinely fresh COT category (Dealer/Intermediary), never tested in this program. Split-sample")
    print("discipline (Part I Sec 10): only described as encouraging if BOTH blocks independently show the")
    print("SAME sign and clear significance.")


if __name__ == "__main__":
    main()
