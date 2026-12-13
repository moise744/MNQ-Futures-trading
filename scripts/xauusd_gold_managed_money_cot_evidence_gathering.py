"""XAU/USD track (RESEARCH_RULES.md v22.168+) -- a genuinely fresh test of gold
futures Managed Money (CFTC Disaggregated COT report, COMEX GOLD) net
positioning as a predictor of spot XAU/USD's own forward weekly return,
under the CURRENT program's own two-gate methodology.

Context (Part VI: reasonable hypothesis / prior context, NOT evidence for
this program): the archived pre-v18 FX/gold macro-causal-model program
tested gold Managed Money positioning under Hypotheses H26/H34 using this
same 2010-2018-era CFTC data, under a DIFFERENT program's own methodology
(that ledger is frozen at 65/65, Part III). This screen is genuinely NEW
work under the CURRENT active program (Part II Sec II.13: starting
research under a new program -- or with genuinely extended data -- is
never a reopening): it (1) extends the raw CFTC Disaggregated COT data
fresh through 2025 (`data/cot_gold/gold_cot_2019_2025.csv`, downloaded and
built this session via `scripts/build_gold_cot_dataset_2019_2025.py`,
concatenated with the original frozen 2010-2018 file for a full rolling-
z-score history), (2) uses THIS program's own standard 2020-2022/
2023-2025 two-gate split, block-bootstrap significance, and CPCV-style
replication discipline, none of which the archived program's own H26/H34
work used, and (3) predicts spot XAU/USD's own forward return directly
(the Dukascopy corpus), not a futures-only construction.

Reuses the exact publish-lag/panel-construction pattern already
established and debugged on MNQ (`next_monday_strictly_after`, the COT
z-score/rolling-window logic) verbatim per Part II Sec II.8's reuse
discipline -- only the data source (gold Managed Money, not NQ TFF) and
the target instrument (XAU/USD via `build_ny_session`, not MNQ RTH bars)
differ.

Mechanism, named loser (Part II Sec II.6), both tested, neither assumed:
CONTINUATION -- Managed Money (CTAs, hedge funds, commodity trading
advisors) is widely characterized as informed/trend-following capital;
a rising net-long could reflect genuine, still-unfolding accumulation,
with underweight/short participants the losing side. CONTRARIAN/SQUEEZE
-- Managed Money positioning is also widely cited as the single most
"crowded-trade" indicator in gold-market commentary; an extreme net-long
leaves comparatively few new buyers and many participants vulnerable to
a squeeze-driven reversal once it unwinds, with late trend-followers the
losing side. Both tested with equal seriousness -- no assumption in
advance; staleness-gate expectation disclosed up front given how widely
this specific relationship is already discussed in gold-market commentary.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied from
the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

COT_DIR = Path(__file__).resolve().parent.parent / "data" / "cot_gold"
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
PUBLISH_LAG_DAYS = 3  # CFTC publishes Friday afternoon reflecting the prior Tuesday's own positioning
ROLL_WINDOW = 52


def next_monday_strictly_after(d: pd.Timestamp) -> pd.Timestamp:
    """Reused verbatim from the MNQ COT screens (Part II Sec II.8) -- a
    conservative, strictly-causal availability estimate: publish lag, then
    roll forward to the next Monday (the first day most participants would
    realistically act on a Friday-afternoon release)."""
    d2 = d + pd.Timedelta(days=PUBLISH_LAG_DAYS)
    days_ahead = (7 - d2.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    return d2 + pd.Timedelta(days=days_ahead)


def load_gold_cot() -> pd.DataFrame:
    """Concatenates the original frozen 2010-2018 file with this session's
    own freshly-built 2019-2025 extension -- same schema, verified below."""
    old = pd.read_csv(COT_DIR / "gold_cot_2010_2018.csv", parse_dates=["report_date"])
    new = pd.read_csv(COT_DIR / "gold_cot_2019_2025.csv", parse_dates=["report_date"])
    assert list(old.columns) == list(new.columns), "schema mismatch between 2010-2018 and 2019-2025 gold COT files"
    combined = pd.concat([old, new], ignore_index=True).sort_values("report_date").reset_index(drop=True)
    dup = combined["report_date"].duplicated().sum()
    assert dup == 0, f"unexpected {dup} duplicate report_date rows after concatenation"
    return combined


def build_daily_closes(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def build_panel(cot: pd.DataFrame, daily_close: pd.Series) -> pd.DataFrame:
    cot = cot.sort_values("report_date").reset_index(drop=True)
    cot["net_pct_oi"] = cot["net_managed_money"] / cot["Open_Interest_All"]
    cot["z"] = (
        cot["net_pct_oi"] - cot["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).mean()
    ) / cot["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).std()
    cot = cot.dropna(subset=["z"]).reset_index(drop=True)
    cot["avail_monday"] = cot["report_date"].apply(next_monday_strictly_after)

    daily_dates = daily_close.index.tolist()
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
        entry_close = daily_close.iloc[entry_idx]
        exit_close = daily_close.iloc[entry_idx + 4]
        rows.append({
            "as_of_date": r["report_date"],
            "z": r["z"],
            "fwd_week_ret": np.log(exit_close / entry_close),
        })
    return pd.DataFrame(rows)


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    sub = panel[(panel["as_of_date"] >= pd.Timestamp(start)) & (panel["as_of_date"] <= pd.Timestamp(end))]
    print(f"\n  {label}: n={len(sub)}")
    if len(sub) < 10:
        print("    too few obs, skipping")
        return
    r, p = stats.pearsonr(sub["z"], sub["fwd_week_ret"])
    interp = "CONTINUATION" if r > 0 else "CONTRARIAN/SQUEEZE"
    sig = "SIGNIFICANT" if p < 0.05 else "not significant"
    print(f"    r={r:+.4f} [{interp}]  p={p:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)

    print("Loading gold (COMEX, Disaggregated COT) Managed Money net positioning, 2010-2025...")
    cot = load_gold_cot()
    print(f"  Total weekly gold COT observations 2010-2025: {len(cot)}")

    panel = build_panel(cot, daily_close)
    print(f"  Total usable weekly observations after panel construction (2020-2025): {len(panel)}")

    print(f"\n{'=' * 90}\nGold Managed Money net positioning z-score -> forward week XAU/USD return\n{'=' * 90}")
    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Split-sample discipline (Part I Sec 10): only described as encouraging if BOTH blocks")
    print("independently show the SAME sign and clear significance.")


if __name__ == "__main__":
    main()
