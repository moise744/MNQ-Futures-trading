"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.142+) --
a genuinely fresh, independently-motivated construction never tested in
this program: does an individual mega-cap constituent's own earnings-
reaction return (AAPL, AMZN, GOOGL, META, MSFT -- all heavily-weighted
Nasdaq-100 members, already-owned data `data/megacap_earnings/`, full
2020-2023 coverage) predict MNQ's own forward return in the following
days -- an index-level "earnings-reaction spillover/read-through"
effect, genuinely distinct from every prior calendar-event screen
(FOMC, CPI, NFP, OPEX -- none of which used individual-constituent
earnings reactions).

This candidate is being tested on its OWN independent merit ONLY, per
the owner's own standing instruction (2026-09-06) against portfolio-
level overfitting -- chosen for being a genuinely fresh, well-owned data
source never yet tried, not because of any existing candidate's own
monthly P&L.

Disclosed coverage limitation: all five stocks' own daily price/earnings
-date files cover 2020-2023 only -- a narrower within-window split is
used (dev 2020-2021, validation 2022-2023), matching the established
VIX9D/SMH precedent.

Mechanism, named loser (Part II Sec II.6): a single mega-cap's own
earnings reaction (a large beat or miss, reflected in its own reaction-
day return) plausibly carries genuine, still-unfolding information about
sector-wide demand/margin conditions (cloud spend, ad demand, consumer
strength, AI capex) that other index constituents and the broader
Nasdaq-100 have not yet fully digested -- a SPILLOVER/READ-THROUGH
account favoring continuation in the reaction's own direction. A NO-
RELATIONSHIP account (idiosyncratic, company-specific news with no
genuine index-level information content) is tested with equal
seriousness.

Construction: for each of the 5 stocks' own ~16-17 earnings dates,
identify the correct REACTION day (the earnings date itself if
"BMO"/before-market-open, the NEXT trading day if "AMC"/after-market-
close) and compute that stock's own reaction-day return (close vs.
prior close); MNQ's own forward 1/3/5-trading-day return FROM the
reaction day, signed onto the stock's own reaction sign. All 5 stocks'
own events pooled (a single individual-constituent-event population,
not aggregated by calendar date).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run.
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

MEGACAP_DIR = Path(__file__).resolve().parent.parent / "data" / "megacap_earnings"
TICKERS = ["aapl", "amzn", "googl", "meta", "msft"]
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2023-12-31"


def build_reaction_events(ticker: str) -> pd.DataFrame:
    prices = pd.read_csv(MEGACAP_DIR / f"{ticker}_daily_2020_2023.csv", parse_dates=["date"])
    prices = prices.set_index("date")["close"].sort_index()
    earn = pd.read_csv(MEGACAP_DIR / f"{ticker}_earnings_dates.csv", parse_dates=["date"])

    trading_days = prices.index
    rows = []
    for _, row in earn.iterrows():
        edate = row["date"]
        timing = row["timing"]
        # locate the reaction day: same day if BMO, next trading day if AMC
        pos = trading_days.searchsorted(edate)
        if timing == "AMC":
            reaction_pos = pos + 1 if pos < len(trading_days) and trading_days[pos] == edate else pos
        else:  # BMO or unknown -> same day
            reaction_pos = pos if pos < len(trading_days) and trading_days[pos] == edate else pos
        if reaction_pos <= 0 or reaction_pos >= len(trading_days):
            continue
        reaction_date = trading_days[reaction_pos]
        prior_close = prices.iloc[reaction_pos - 1]
        reaction_close = prices.iloc[reaction_pos]
        reaction_ret = np.log(reaction_close) - np.log(prior_close)
        rows.append({"reaction_date": reaction_date, "reaction_ret": reaction_ret, "ticker": ticker})
    return pd.DataFrame(rows)


def run_block(events: pd.DataFrame, mnq_close: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events["reaction_date"] >= pd.Timestamp(start)) & (events["reaction_date"] <= pd.Timestamp(end))]
    block = block[block["reaction_ret"] != 0]
    print(f"  n earnings-reaction events: {len(block):,}")

    log_mnq = np.log(mnq_close)
    for h in FORWARD_HORIZONS_DAYS:
        fwd = log_mnq.shift(-h) - log_mnq
        rows = []
        for _, row in block.iterrows():
            d = row["reaction_date"]
            fwd_aligned = fwd.reindex([d], method="ffill")
            if fwd_aligned.isna().all():
                continue
            r = fwd_aligned.iloc[0]
            if pd.isna(r):
                continue
            rows.append(r * np.sign(row["reaction_ret"]))
        if len(rows) < 10:
            print(f"    horizon={h}d: n={len(rows)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(rows, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "SPILLOVER/CONTINUATION" if res.point_estimate > 0 else "CONTRADICTS spillover"
        print(f"    horizon={h}d: n={len(rows):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    mnq_close = rth.groupby("trade_date")["close"].last()
    mnq_close.index = pd.to_datetime(mnq_close.index)
    mnq_close = mnq_close.sort_index()

    all_events = pd.concat([build_reaction_events(t) for t in TICKERS], ignore_index=True)
    print(f"Total earnings-reaction events across {len(TICKERS)} mega-caps: {len(all_events):,}")

    run_block(all_events, mnq_close, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(all_events, mnq_close, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests mega-cap constituent earnings-reaction spillover into MNQ's own forward return --")
    print("genuinely fresh, never tried in this program before.")


if __name__ == "__main__":
    main()
