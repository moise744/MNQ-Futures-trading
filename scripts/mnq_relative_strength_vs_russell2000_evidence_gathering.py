"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.161+) --
continuing the fourth-independent-edge search: MNQ's own relative
strength against the RUSSELL 2000 (small-cap index) -- genuinely
distinct from the already-tested QQQE breadth-divergence screen
(v22.112, NULL, which measured INTERNAL Nasdaq-100 concentration) and
the already-tested MNQ-vs-SPX relative-strength screen (v22.44, NULL,
broad LARGE-cap market). Large-cap-growth vs. small-cap is a classic,
well-documented "risk appetite" / quality spread in macro/equity
strategy commentary, structurally distinct from either prior pairing:
SPX is itself large-cap and heavily Nasdaq-correlated by construction
(mega-cap tech is a large SPX weight), while Russell 2000 draws from a
genuinely different economic segment (smaller, more domestically-
levered, more credit-sensitive firms) -- a cleaner "quality/risk"
contrast than SPX provides.

Data already owned, no new download: `data/external_macro/
russell2000_daily_full_history.csv` (full history through the present).
DAILY resolution only, so (as with the SPX and COT screens) this
predicts MNQ's own forward 1/3/5-DAY return, not an intraday signal
directly.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: a RISK-APPETITE/MOMENTUM account -- MNQ outperforming
Russell 2000 reflects "flight to quality" (large, liquid, profitable
mega-cap tech favored over smaller, more credit-sensitive/leveraged
names during risk-off or rate-uncertain periods) that persists while
the underlying macro driver persists, with underweight
quality/momentum-chasing latecomers the structurally slow-to-rotate
losing side. A REVERSION account -- the spread is a well-known,
heavily-monitored macro relative-value trade (small-cap vs mega-cap
tech, closely tracked via the IWM/QQQ ratio in practitioner commentary)
that competitive relative-value flow keeps mean-reverting, consistent
with the book's own asymmetric-dynamical-liquidity account already used
elsewhere in this program.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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

RUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "russell2000_daily_full_history.csv"
FULL_START, FULL_END = date(2020, 1, 1), date(2025, 12, 31)
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
RELATIVE_STRENGTH_WINDOW_DAYS = [5, 10]
FORWARD_HORIZONS_DAYS = [1, 3, 5]


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    daily = rth.groupby("trading_date")["close"].last().sort_index()
    return daily


def run_block(panel: pd.DataFrame, start: str, end: str, rs_window: int):
    sub = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    for h in FORWARD_HORIZONS_DAYS:
        col = f"fwd_ret_{h}d"
        s = sub.dropna(subset=[f"rel_strength_{rs_window}d", col])
        if len(s) < 30:
            print(f"    horizon={h}d: too few obs (n={len(s)}), skipping")
            continue
        r, p = stats.pearsonr(s[f"rel_strength_{rs_window}d"], s[col])
        interp = "MOMENTUM/PERSISTENCE" if r > 0 else "REVERSION"
        sig = "SIGNIFICANT" if p < 0.05 else "not significant"
        print(f"    horizon={h}d: n={len(s):,}  r={r:+.4f} [{interp}]  p={p:.4f} [{sig}]")


def main():
    print("Loading MNQ RTH bars 2020-2025...")
    rth = build_rth_bars(FULL_START, FULL_END)
    mnq_daily = build_daily_closes(rth)

    print("Loading Russell 2000 daily history...")
    rut = pd.read_csv(RUT_PATH, parse_dates=["date"]).set_index("date")["close"].sort_index()

    panel = pd.DataFrame(index=mnq_daily.index)
    panel["mnq_close"] = mnq_daily
    panel["rut_close"] = rut.reindex(panel.index, method="ffill")
    panel = panel.dropna()

    mnq_log = np.log(panel["mnq_close"])
    rut_log = np.log(panel["rut_close"])

    for w in RELATIVE_STRENGTH_WINDOW_DAYS:
        panel[f"rel_strength_{w}d"] = (mnq_log - mnq_log.shift(w)) - (rut_log - rut_log.shift(w))

    for h in FORWARD_HORIZONS_DAYS:
        panel[f"fwd_ret_{h}d"] = mnq_log.shift(-h) - mnq_log

    for w in RELATIVE_STRENGTH_WINDOW_DAYS:
        print(f"\n{'=' * 90}\nRelative strength window = {w} trading days\n{'=' * 90}")
        print(f"\n  DEVELOPMENT ({DEV_START}..{DEV_END}):")
        run_block(panel, DEV_START, DEV_END, w)
        print(f"\n  VALIDATION ({VAL_START}..{VAL_END}):")
        run_block(panel, VAL_START, VAL_END, w)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily-level, cross-index relative-strength construction (MNQ vs Russell 2000, a genuine")
    print("large-cap-growth vs small-cap risk-appetite spread) -- momentum and reversion pre-registered")
    print("as equally plausible, informative outcomes -- not a directional bet.")


if __name__ == "__main__":
    main()
