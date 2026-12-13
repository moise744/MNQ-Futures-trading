"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
an OHLC+options-adjacent screen (CFTC Commitment of Traders positioning
data, a public options/futures-market-structure data source akin in spirit
to the GEX/DIX data Part I Sec 3 already treats as primary) testing whether
institutional NET POSITIONING in the full-size E-mini Nasdaq-100 futures
contract (CFTC code 209742, "NASDAQ MINI") predicts MNQ's own forward
weekly directional move.

Context (Part VI: reasonable hypothesis / prior context, NOT evidence for
this program): the archived program's own `nq_assetmgr_cot_direction_
evidence_gathering.py` ran a dev-block-only (2020-2023) pass on Asset
Manager net positioning and found a directional lean (predicted sign:
NEGATIVE/contrarian -- elevated AM net-long followed by a BELOW-average
forward move), deliberately holding back 2024+ as an untouched block for a
possible later validation. That candidate was never formally pre-registered
(the archived MNQ ledger shows 195/205 used, 10 remaining, with no COT-
positioning hypothesis among the completed ones) and belongs to the frozen,
archived v1-v17 ledger (Part III) -- not resumed here. This script is a
GENUINELY NEW Discovery-phase screen under the current active program,
reusing only the already-debugged, self-tested publish-lag/panel-
construction utility logic (`next_monday_strictly_after`, `build_panel`)
verbatim per Part II Sec II.8's reuse discipline -- not continuing that
script's own specific "held-back validation block" plan. Both AM and
leveraged-fund positioning are tested here, both directions, using THIS
session's own standard 2020-2022/2023-2025 two-gate split computed openly
from the start (Part I Sec 10), not an artificially withheld block.

Mechanism, named loser (Part II Sec II.6), both tested, neither assumed:
CONTINUATION story -- Asset Managers are considered comparatively
"informed"/fundamentally-driven institutional flow; a rising net-long
position could reflect genuine accumulation ahead of continued strength,
with underweight/short participants the losing side. CONTRARIAN story --
Leveraged Funds (CTAs, macro hedge funds) are frequently characterized in
the positioning literature as trend-following/momentum players whose
CROWDED positioning is itself a contrarian signal (an extreme net-long
leaves few new buyers and many vulnerable to a squeeze-driven reversal),
with late trend-followers the losing side once a crowded position unwinds.

NQ (full-size E-mini) is used as a directly relevant, disclosed proxy for
MNQ's own institutional positioning (both settle to the identical
underlying Nasdaq-100 index; only the contract multiplier differs) -- not
MNQ's own literal COT report, which the CFTC does not break out separately
at sufficient granularity for this analysis. Data: `data/cftc_cot/
nq_eminis_tff_weekly.csv` (Asset Manager + Leveraged Fund long/short,
weekly since 2010) -- already owned, no new download.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

COT_PATH = Path(__file__).resolve().parent.parent / "data" / "cftc_cot" / "nq_eminis_tff_weekly.csv"
FULL_START, FULL_END = date(2020, 1, 1), date(2025, 12, 31)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
PUBLISH_LAG_DAYS = 3
ROLL_WINDOW = 52


def next_monday_strictly_after(d: pd.Timestamp) -> pd.Timestamp:
    """Reused verbatim from the archived program's own nq_assetmgr_cot_direction_evidence_
    gathering.py (Part II Sec II.8) -- CFTC publishes Friday afternoon reflecting the prior
    Tuesday's own positioning; a 3-day lag plus rolling to the next Monday is a conservative,
    strictly-causal availability estimate."""
    d2 = d + pd.Timedelta(days=PUBLISH_LAG_DAYS)
    days_ahead = (7 - d2.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    return d2 + pd.Timedelta(days=days_ahead)


def build_daily_closes(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    daily = rth.groupby("trading_date").agg(open=("open", "first"), close=("close", "last"))
    return daily.sort_index().reset_index()


def build_panel(cot: pd.DataFrame, daily: pd.DataFrame, long_col: str, short_col: str) -> pd.DataFrame:
    cot = cot.sort_values("report_date").reset_index(drop=True)
    cot["net"] = cot[long_col] - cot[short_col]
    cot["net_pct_oi"] = cot["net"] / cot["open_interest"]
    cot["z"] = (
        cot["net_pct_oi"] - cot["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).mean()
    ) / cot["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).std()
    cot = cot.dropna(subset=["z"]).reset_index(drop=True)
    cot["avail_monday"] = cot["report_date"].apply(next_monday_strictly_after)

    daily_dates = daily["trading_date"].tolist()
    rows = []
    for _, r in cot.iterrows():
        fut = [d for d in daily_dates if d >= r["avail_monday"]]
        if len(fut) < 6:
            continue
        if (fut[0] - r["avail_monday"]).days > 10:
            continue
        entry_idx = daily_dates.index(fut[0])
        if entry_idx + 4 >= len(daily_dates):
            continue
        entry_open = daily.iloc[entry_idx]["open"]
        exit_close = daily.iloc[entry_idx + 4]["close"]
        rows.append({
            "as_of_date": r["report_date"],
            "z": r["z"],
            "fwd_week_ret": np.log(exit_close / entry_open),
        })
    return pd.DataFrame(rows)


def run_block(panel: pd.DataFrame, label: str, group_name: str):
    sub = panel[(panel["as_of_date"] >= pd.Timestamp(label[0])) & (panel["as_of_date"] <= pd.Timestamp(label[1]))]
    if len(sub) < 10:
        print(f"  {group_name}: too few obs (n={len(sub)}), skipping")
        return
    r, p = stats.pearsonr(sub["z"], sub["fwd_week_ret"])
    interp = "CONTINUATION" if r > 0 else "CONTRARIAN/REVERSAL"
    sig = "SIGNIFICANT" if p < 0.05 else "not significant"
    print(f"  {group_name}: n={len(sub)}  r={r:+.4f} [{interp}]  p={p:.4f} [{sig}]")


def main():
    print("Loading MNQ RTH bars 2020-2025 (full range for this session's own standard two-gate split)...")
    rth = build_rth_bars(FULL_START, FULL_END)
    daily = build_daily_closes(rth)

    print("Loading NQ (E-mini Nasdaq-100, CFTC code 209742) TFF COT data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["report_date"])

    for group_name, long_col, short_col in [("Asset Manager", "am_long", "am_short"),
                                              ("Leveraged Fund", "lev_long", "lev_short")]:
        print(f"\n{'=' * 90}\n{group_name} net positioning z-score -> forward week MNQ return\n{'=' * 90}")
        panel = build_panel(cot, daily, long_col, short_col)
        print(f"  Total weekly observations (2020-2025): {len(panel)}")
        print(f"\n  DEVELOPMENT ({DEV_START}..{DEV_END}):")
        run_block(panel, (DEV_START, DEV_END), group_name)
        print(f"\n  VALIDATION ({VAL_START}..{VAL_END}):")
        run_block(panel, (VAL_START, VAL_END), group_name)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("OHLC+options-adjacent (COT positioning) screen (Part I Sec 3). Split-sample discipline")
    print("(Part I Sec 10): only described as encouraging if BOTH blocks independently show the SAME")
    print("sign and clear significance.")


if __name__ == "__main__":
    main()
