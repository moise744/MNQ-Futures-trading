"""XAU/USD track (RESEARCH_RULES.md v22.169+) -- gold futures Commercial
(Producer/Merchant/Processor/User) COT positioning as an XAU/USD
predictor -- the classic "smart money" hedger indicator, genuinely
distinct in mechanism from the just-tested Managed Money screen (v22.169,
NULL), even though it is drawn from the same weekly report.

Context (Part VI: reasonable hypothesis / prior context, NOT evidence):
the archived pre-v18 program never separately tested the Commercial
category on gold (its own H26/H34 work used Managed Money only) -- this
is genuinely new ground, not merely a new-methodology retest of an old
result, tested under the current program's own two-gate standard.

Mechanism, named loser (Part II Sec II.6), both tested, neither assumed:
INFORMED-HEDGER account -- Commercials (miners, refiners, bullion banks
hedging physical exposure) are widely regarded as the most fundamentally
-informed participants in a commodity market, with intimate knowledge of
physical supply/demand; extreme commercial positioning (particularly
extreme SHORT commercial positioning, historically the classic "hedgers
are selling into strength" contrarian-bearish signal in COT lore) could
predict a genuine reversal, with the momentum-chasing Managed Money crowd
on the other side of that trade the structurally losing counterparty.
MECHANICAL-MIRROR account -- since Commercial and Managed Money net
positions are, by open-interest arithmetic, substantially mirror images
of each other, this test could simply restate the already-NULL Managed
Money result under a relabeled sign; both accounts disclosed up front,
neither assumed, and the correlation between the two z-scores is reported
explicitly to make this mirror relationship transparent rather than
silently assumed.

Reuses the exact publish-lag/panel-construction pattern from v22.169
verbatim (`next_monday_strictly_after`, rolling-52-week z-score, XAU/USD
NY-session daily close) -- only the COT data source (Commercial, not
Managed Money) differs.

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
from scipy import stats

from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_gold_managed_money_cot_evidence_gathering import (
    build_daily_closes,
    next_monday_strictly_after,
)

COT_DIR = Path(__file__).resolve().parent.parent / "data" / "cot_gold"
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
ROLL_WINDOW = 52


def load_gold_commercial_cot() -> pd.DataFrame:
    old = pd.read_csv(COT_DIR / "gold_cot_commercial_2010_2018.csv", parse_dates=["report_date"])
    new = pd.read_csv(COT_DIR / "gold_cot_commercial_2019_2025.csv", parse_dates=["report_date"])
    assert list(old.columns) == list(new.columns), "schema mismatch"
    combined = pd.concat([old, new], ignore_index=True).sort_values("report_date").reset_index(drop=True)
    dup = combined["report_date"].duplicated().sum()
    assert dup == 0, f"unexpected {dup} duplicate report_date rows after concatenation"
    return combined


def build_panel(cot: pd.DataFrame, daily_close: pd.Series) -> pd.DataFrame:
    cot = cot.sort_values("report_date").reset_index(drop=True)
    cot["net_pct_oi"] = cot["net_commercial"] / cot["Open_Interest_All"]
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
    interp = "CONTINUATION (contradicts informed-hedger account)" if r > 0 else "INFORMED-HEDGER (extreme commercial short -> weakness)"
    sig = "SIGNIFICANT" if p < 0.05 else "not significant"
    print(f"    r={r:+.4f} [{interp}]  p={p:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily_close = build_daily_closes(ny)

    print("Loading gold (COMEX, Disaggregated COT) Commercial net positioning, 2010-2025...")
    cot = load_gold_commercial_cot()
    print(f"  Total weekly gold Commercial COT observations 2010-2025: {len(cot)}")

    panel = build_panel(cot, daily_close)
    print(f"  Total usable weekly observations after panel construction (2020-2025): {len(panel)}")

    print(f"\n{'=' * 90}\nGold Commercial (Producer/Merchant) net positioning z-score -> forward week XAU/USD return\n{'=' * 90}")
    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION ({VAL_START}..{VAL_END})")

    # Disclosure: report the mirror-relationship correlation between Commercial and Managed
    # Money z-scores over the same period, so a symmetric/opposite result isn't silently assumed.
    from xauusd_gold_managed_money_cot_evidence_gathering import load_gold_cot

    cot_z = cot.sort_values("report_date").reset_index(drop=True).copy()
    cot_z["net_pct_oi"] = cot_z["net_commercial"] / cot_z["Open_Interest_All"]
    cot_z["z"] = (
        cot_z["net_pct_oi"] - cot_z["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).mean()
    ) / cot_z["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).std()

    mm_cot = load_gold_cot().sort_values("report_date").reset_index(drop=True)
    mm_cot["net_pct_oi"] = mm_cot["net_managed_money"] / mm_cot["Open_Interest_All"]
    mm_cot["z_mm"] = (
        mm_cot["net_pct_oi"] - mm_cot["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).mean()
    ) / mm_cot["net_pct_oi"].rolling(ROLL_WINDOW, min_periods=26).std()
    merged = cot_z.merge(mm_cot[["report_date", "z_mm"]], on="report_date", how="inner").dropna(subset=["z", "z_mm"])
    mirror_r, _ = stats.pearsonr(merged["z"], merged["z_mm"])
    print(f"\n  Disclosure: Commercial z vs. Managed Money z correlation (2010-2025, full history): r={mirror_r:+.4f}")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Split-sample discipline (Part I Sec 10): only described as encouraging if BOTH blocks")
    print("independently show the SAME sign and clear significance.")


if __name__ == "__main__":
    main()
