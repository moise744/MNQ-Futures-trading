"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.162+) --
continuing the fourth-independent-edge search with a genuinely fresh,
never-tested data source: US Treasury note AUCTION RESULTS (already
owned, `data/treasury_auctions/notes_raw.json`, 2019-06 through 2024-12,
462 auctions across 11 tenors). A well-documented bond-market-stress
mechanism, never used in this program: a WEAK auction (low bid-to-cover
ratio relative to that same tenor's own recent history) signals soft
primary-dealer/investor demand for government debt, which macro
commentary widely links to rising rate/inflation-concern spillover into
high-duration growth equities (Nasdaq-100 constituents are structurally
long-duration, rate-sensitive cash-flow streams) -- a genuine, named
transmission channel distinct from every other data source already
tested (options/volatility-surface, COT positioning, cross-index
relative strength, real yields' own level/change).

Mechanism, named loser (Part II Sec II.6): a weak auction forces primary
dealers to absorb more supply than expected at a higher yield, an
immediate, real balance-sheet cost that plausibly precedes broader
rate-driven de-risking (predicting MNQ WEAKNESS); a CONTRARIAN/already-
priced-in account (auction results are a single day's own idiosyncratic
demand noise, well telegraphed via pre-auction "when-issued" trading, and
carry no incremental information by the time of settlement) is tested
with equal seriousness.

Construction: bid-to-cover ratio, causally z-scored WITHIN each
security tenor's own auction history (so a 2-year auction is compared
only to prior 2-year auctions, never mixed with structurally different
10-year levels); bottom-decile (pooled across tenors by date) defines a
"weak auction" event; forward MNQ return from the auction day's own RTH
close (auction results are announced ~1pm ET, well before the close, so
using the same day's own close as the base is genuinely causal) at 1/3/5
trading days.

Disclosed coverage limitation: auction data ends 2024-12-26 -- narrower
validation window (2023-01-01 to 2024-12-26) than this program's own
usual 2023-2025 convention, following the precedent already set for
other coverage-limited sources (VIX9D, SMH).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2024(partial).
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

AUCTION_PATH = Path(__file__).resolve().parent.parent / "data" / "treasury_auctions" / "notes_raw.json"
FULL_START, FULL_END = date(2020, 1, 1), date(2024, 12, 31)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2024-12-26"
EXTREME_DECILE = 0.10  # bottom decile of bid-to-cover z-score = weak auction
FORWARD_HORIZONS_DAYS = [1, 3, 5]
MIN_TENOR_HISTORY = 8


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    daily = rth.groupby("trading_date")["close"].last().sort_index()
    return daily


def build_auction_events() -> pd.Series:
    with open(AUCTION_PATH) as f:
        raw = json.load(f)
    df = pd.DataFrame(raw["data"])
    df["auction_date"] = pd.to_datetime(df["auction_date"])
    df["bid_to_cover_ratio"] = df["bid_to_cover_ratio"].astype(float)
    df = df.sort_values("auction_date")

    z_scores = []
    for term, grp in df.groupby("security_term"):
        grp = grp.sort_values("auction_date")
        trailing_mean = grp["bid_to_cover_ratio"].rolling(MIN_TENOR_HISTORY, min_periods=MIN_TENOR_HISTORY).mean().shift(1)
        trailing_std = grp["bid_to_cover_ratio"].rolling(MIN_TENOR_HISTORY, min_periods=MIN_TENOR_HISTORY).std().shift(1)
        z = (grp["bid_to_cover_ratio"] - trailing_mean) / trailing_std
        z_scores.append(pd.Series(z.values, index=grp["auction_date"]))
    all_z = pd.concat(z_scores)

    # Multiple tenors can auction the same day -- take the mean z-score per date (a day with
    # several weak auctions at once is a stronger, not diluted, signal of broad weak demand).
    return all_z.groupby(level=0).mean().dropna()


def run_block(mnq_log: pd.Series, event_dates: pd.DatetimeIndex, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    dates_in_block = event_dates[(event_dates >= pd.Timestamp(start)) & (event_dates <= pd.Timestamp(end))]
    dates_in_block = dates_in_block[dates_in_block.isin(mnq_log.index)]
    print(f"  n weak-auction event days: {len(dates_in_block):,}")
    if len(dates_in_block) < 15:
        print("  too few events, skipping")
        return

    idx_pos = {d: i for i, d in enumerate(mnq_log.index)}
    for h in FORWARD_HORIZONS_DAYS:
        rets = []
        for d in dates_in_block:
            pos = idx_pos.get(d)
            if pos is None or pos + h >= len(mnq_log):
                continue
            rets.append(mnq_log.iloc[pos + h] - mnq_log.iloc[pos])
        if len(rets) < 15:
            print(f"    horizon={h}d: too few obs, skipping")
            continue
        arr = np.array(rets)
        t_stat, p = stats.ttest_1samp(arr, 0)
        sig = "SIGNIFICANT" if p < 0.05 else "not significant"
        lean = "WEAKNESS (confirms mechanism)" if arr.mean() < 0 else "STRENGTH (contradicts mechanism)"
        print(f"    horizon={h}d: n={len(arr):,}, mean={arr.mean():+.6f}, p={p:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ RTH bars 2020-2024...")
    rth = build_rth_bars(FULL_START, FULL_END)
    mnq_daily = build_daily_closes(rth)
    mnq_log = np.log(mnq_daily)

    print("Loading Treasury note auction results...")
    auction_z = build_auction_events()
    threshold = auction_z.quantile(EXTREME_DECILE)
    weak_dates = auction_z[auction_z <= threshold].index
    print(f"Total weak-auction event dates (pooled across tenors, 2020-2024): {len(weak_dates):,}")

    run_block(mnq_log, weak_dates, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(mnq_log, weak_dates, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests weak Treasury-auction demand (low bid-to-cover, causally z-scored within tenor) as an")
    print("MNQ weakness predictor -- a genuinely fresh bond-market-stress transmission mechanism.")


if __name__ == "__main__":
    main()
