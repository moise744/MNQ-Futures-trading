"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.190+)
-- continuing the fourth-independent-directional-edge search: does
TODAY's own RTH closing-30-minute momentum (15:30-16:00 ET) predict
TOMORROW's own RTH opening-30-minute continuation (09:30-10:00 ET)?
Genuinely distinct from the already-tested SAME-day closing-window
screen (v19.13, NULL, which correlated the pre-close move against the
closing-window move within the SAME session) -- this crosses the
overnight boundary, testing whether a "smart money positions into the
close" story carries information past the gap itself, into the
FOLLOWING day's own early continuation specifically (not merely whether
the day's own overnight RETURN predicts the open, already tested via
Liu & Tse, v19.21, MARGINAL, which used the full overnight return, not
the closing-30-minute momentum specifically).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: INFORMED-POSITIONING/CONTINUATION account -- institutional
participants who trade into the close (VWAP/TWAP execution algorithms
completing large orders, portfolio rebalancing) often reflect genuine,
still-unfolding directional conviction that continues once trading
resumes the next session, with participants unaware of that
institutional flow the losing side. EXHAUSTION/REVERSAL account (equally
plausible) -- a strong closing-30-minute move could instead reflect a
short-term, low-liquidity closing-imbalance/MOC-auction effect that
naturally unwinds by the next session's own opening, with late chasers
of the closing move the losing side.

Construction: RTH-only, pure OHLC. For each trading day, closing_mom =
log(RTH close) - log(price at 15:30 ET); opening_mom (the FOLLOWING
trading day) = log(price at 10:00 ET) - log(RTH open). Forward return
signed onto the PRIOR day's own closing-momentum direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["time"] = rth.index.time
    log_close = np.log(rth["close"])

    rows = []
    for d, day_df in rth.groupby("trade_date"):
        day_df = day_df.sort_index()
        try:
            rth_open = day_df.iloc[0]["open"]
            rth_close = day_df.iloc[-1]["close"]
            at_1530 = day_df[day_df["time"] <= pd.Timestamp("15:30").time()].iloc[-1]["close"]
            at_1000_rows = day_df[day_df["time"] >= pd.Timestamp("10:00").time()]
            if at_1000_rows.empty:
                continue
            at_1000 = at_1000_rows.iloc[0]["close"]
        except IndexError:
            continue
        rows.append({"trade_date": pd.Timestamp(d), "rth_open": rth_open, "rth_close": rth_close,
                     "close_1530": at_1530, "open_1000": at_1000})
    panel = pd.DataFrame(rows).set_index("trade_date").sort_index()
    panel["closing_mom"] = np.log(panel["rth_close"] / panel["close_1530"])
    panel["opening_mom_next"] = np.log(panel["open_1000"] / panel["rth_open"]).shift(-1)
    panel["closing_mom_dir"] = np.sign(panel["closing_mom"])
    return panel.dropna(subset=["closing_mom_dir", "opening_mom_next"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    events = block[block["closing_mom_dir"] != 0]
    print(f"  n trading days: {len(events):,}")
    signed = (events["opening_mom_next"] * events["closing_mom_dir"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION (informed positioning)" if res.point_estimate > 0 else "REVERSAL (exhaustion)"
    print(f"  next-day opening momentum signed onto prior closing-momentum direction: "
          f"mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building closing-momentum / next-day-opening-momentum panel...")
    panel = build_daily_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether closing-window momentum carries over the overnight gap into the next day's own")
    print("opening continuation -- genuinely distinct from the same-day closing-window screen (v19.13).")


if __name__ == "__main__":
    main()
