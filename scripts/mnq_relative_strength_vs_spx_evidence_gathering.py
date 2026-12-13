"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.43+) --
a genuinely fresh angle never tested under this program: MNQ's own
RELATIVE STRENGTH against the broad market (S&P 500 cash index) --
does Nasdaq-100 outperformance or underperformance relative to the
broader market, over a trailing window, predict MNQ's own forward
return? A classic sector-rotation / relative-strength question, distinct
from every prior screen this program has run (all of which use MNQ's
own price/volume/options data exclusively, never a cross-index
relative-value construction).

WHY THIS, NOW: per the owner's own standing strategic goal (find a
genuinely independent, combinable edge), a cross-index relative-value
signal is a structurally different kind of input from anything already
tried -- it depends on the RELATIONSHIP between two markets, not on
either market's own internal price/volume/options structure. Data
already owned, no new download: `data/external_macro/
sp500_daily_full_history.csv` (SPX cash-index daily close, full history
through the present) -- DAILY resolution only (no intraday SPX/ES data
in this project), so this screen is necessarily a daily-level
construction, predicting MNQ's own forward 1/3/5-DAY return, not an
intraday scalp signal directly -- consistent with this program's own
established practice for other daily-frequency inputs (COT, VIX9D).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: a MOMENTUM/PERSISTENCE account -- Nasdaq-100 outperformance
reflects a genuine, still-unfolding sector tailwind (growth-stock
re-rating, a favorable rate environment for long-duration tech cash
flows) that continues, with underweight value/broad-market investors the
structurally slow-to-rotate losing side. A REVERSION account -- relative-
strength extremes attract sector-rotation/relative-value flow (investors
trimming the "hot" outperformer to fund purchases of relative laggards),
which the book's own asymmetric-dynamical-liquidity account (already used
elsewhere in this program) would predict should erode any easily-
observable persistence over time as this becomes a well-known, heavily
monitored relationship.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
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

SPX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "sp500_daily_full_history.csv"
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

    print("Loading S&P 500 (SPX cash index) daily history...")
    spx = pd.read_csv(SPX_PATH, parse_dates=["date"]).set_index("date")["close"].sort_index()

    panel = pd.DataFrame(index=mnq_daily.index)
    panel["mnq_close"] = mnq_daily
    panel["spx_close"] = spx.reindex(panel.index, method="ffill")
    panel = panel.dropna()

    mnq_log = np.log(panel["mnq_close"])
    spx_log = np.log(panel["spx_close"])

    for w in RELATIVE_STRENGTH_WINDOW_DAYS:
        # Causal: trailing w-day MNQ return minus trailing w-day SPX return, known as of today's own close.
        panel[f"rel_strength_{w}d"] = (mnq_log - mnq_log.shift(w)) - (spx_log - spx_log.shift(w))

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
    print("Daily-level, cross-index relative-strength construction (MNQ vs SPX), genuinely distinct from")
    print("every prior screen (all MNQ-internal). Momentum and reversion pre-registered as equally")
    print("plausible, informative outcomes -- not a directional bet.")


if __name__ == "__main__":
    main()
