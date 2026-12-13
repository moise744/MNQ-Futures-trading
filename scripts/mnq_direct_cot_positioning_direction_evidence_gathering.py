"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.176+)
-- a genuinely fresh test using MNQ's own DIRECT CFTC COT report (Micro
E-mini Nasdaq-100, CFTC code 209747, first tracked separately by the CFTC
starting 2020-08), instead of the full-size NQ E-mini contract used as a
disclosed PROXY in every prior COT screen this program has run (v20.4
Asset Manager/Leveraged Fund, v22.42 Dealer -- both NULL). This is a
more direct measurement of MNQ's own actual positioning, no longer
requiring the "identical underlying index, different multiplier only"
proxy assumption.

Context (Part VI: reasonable hypothesis / prior context, NOT evidence):
this exact raw data file (`data/cot/mnq_cot_2020_2025.csv`) was already
used extensively under the ARCHIVED pre-v19 program (COT_CONCENTRATION_
EVIDENCE_GATHERING, COT_CONTRARIAN_FLOW, LEVERAGED_FUNDS_MOMENTUM,
Hypotheses VVVV/WWWW, dealer_cot_evidence_gathering -- all part of the
frozen v1-v17 MNQ ledger, 195/205 used) under a DIFFERENT program's own
methodology. This screen is genuinely new work under the CURRENT active
program (Part II Sec II.13): a fresh Asset Manager / Leveraged Fund
net-positioning-direction test using THIS session's own standard two
-gate split and block-bootstrap-free (plain Pearson, matching the
already-established COT-panel convention) significance test, reusing
only the already-debugged publish-lag/panel-construction utility logic
verbatim (Part II Sec II.8) -- not resuming any of the archived program's
own specific hypotheses (concentration ratios, contrarian-flow framing,
etc.), which remain closed under that frozen ledger.

**Disclosed coverage limitation**: the CFTC only began publishing a
separate Micro E-mini Nasdaq-100 report starting 2020-08-04 -- roughly
30 weeks later than this program's own usual 2020-01-01 development
start. The development block here is therefore 2020-08-04 through
2022-12-31 (a narrower window than the usual convention, disclosed
rather than silently forced), validation unchanged at 2023-01-01 through
2025-12-31.

Mechanism, named loser (Part II Sec II.6), identical framing to v20.4's
own NQ-proxy screen, restated for MNQ's own direct data: CONTINUATION
(Asset Managers as informed/fundamentally-driven flow) vs. CONTRARIAN/
SQUEEZE (Leveraged Funds as trend-following/momentum players whose own
crowded positioning is itself a contrarian signal). Both tested with
equal seriousness.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from mnq_cot_nq_eminis_positioning_direction_evidence_gathering import (
    build_daily_closes,
    next_monday_strictly_after,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

COT_PATH = Path(__file__).resolve().parent.parent / "data" / "cot" / "mnq_cot_2020_2025.csv"
FULL_START = "2020-08-01"
FULL_END = "2025-12-31"
DEV_START, DEV_END = "2020-08-04", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
ROLL_WINDOW = 52


def build_panel(cot: pd.DataFrame, daily: pd.DataFrame, long_col: str, short_col: str) -> pd.DataFrame:
    cot = cot.sort_values("report_date").reset_index(drop=True)
    cot["net"] = cot[long_col] - cot[short_col]
    cot["net_pct_oi"] = cot["net"] / cot["Open_Interest_All"]
    cot["z"] = (
        cot["net_pct_oi"] - cot["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=13).mean()
    ) / cot["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=13).std()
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


def run_block(panel: pd.DataFrame, start: str, end: str, group_name: str):
    sub = panel[(panel["as_of_date"] >= pd.Timestamp(start)) & (panel["as_of_date"] <= pd.Timestamp(end))]
    print(f"\n  {group_name} ({start}..{end}): n={len(sub)}")
    if len(sub) < 10:
        print("    too few obs, skipping")
        return
    r, p = stats.pearsonr(sub["z"], sub["fwd_week_ret"])
    interp = "CONTINUATION" if r > 0 else "CONTRARIAN/REVERSAL"
    sig = "SIGNIFICANT" if p < 0.05 else "not significant"
    print(f"    r={r:+.4f} [{interp}]  p={p:.4f} [{sig}]")


def main():
    print("Loading MNQ RTH bars 2020-2025...")
    rth = build_rth_bars(pd.Timestamp(FULL_START).date(), pd.Timestamp(FULL_END).date())
    daily = build_daily_closes(rth)

    print("Loading MNQ's own DIRECT CFTC COT data (Micro E-mini Nasdaq-100, code 209747)...")
    raw = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    raw = raw.rename(columns={"Report_Date_as_YYYY-MM-DD": "report_date"})
    print(f"  Coverage: {raw['report_date'].min().date()} to {raw['report_date'].max().date()} ({len(raw)} weeks)")

    for group_name, long_col, short_col in [("Asset Manager", "Asset_Mgr_Positions_Long_All", "Asset_Mgr_Positions_Short_All"),
                                              ("Leveraged Fund", "Lev_Money_Positions_Long_All", "Lev_Money_Positions_Short_All")]:
        print(f"\n{'=' * 90}\n{group_name} net positioning z-score -> forward week MNQ return (DIRECT MNQ COT data)\n{'=' * 90}")
        panel = build_panel(raw, daily, long_col, short_col)
        print(f"  Total usable weekly observations: {len(panel)}")
        run_block(panel, DEV_START, DEV_END, group_name + " DEVELOPMENT")
        run_block(panel, VAL_START, VAL_END, group_name + " VALIDATION")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Uses MNQ's own direct COT report -- no NQ full-size proxy assumption needed. Split-sample")
    print("discipline (Part I Sec 10): only described as encouraging if BOTH blocks independently show")
    print("the SAME sign and clear significance.")


if __name__ == "__main__":
    main()
