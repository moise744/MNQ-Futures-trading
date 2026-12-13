"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.163+) --
continuing the fourth-independent-edge search with a genuinely fresh
cross-market mechanism: does an INDEPENDENT foreign index's own overnight
session return -- Nikkei 225 (Asian session, trades hours before MNQ's
own RTH open) or DAX (European session, overlapping MNQ's own premarket)
-- predict MNQ's own next RTH-session return? Distinct from every prior
overnight construction (v19.21's own overnight-return screen, the gap-
fill family, the overnight-VWAP-deviation candidate), all of which use
MNQ's OWN overnight price action -- this uses an INDEPENDENT market's
own return as the predictor, a genuine cross-market risk-sentiment-
transmission question, never before asked in this program.

Data already owned, no new download: `data/intl_indices/
n225_daily_2020_2023.csv`, `gdaxi_daily_2020_2023.csv` (daily closes,
2020-2023 only -- a disclosed coverage limitation, narrower than this
program's own usual 2020-2025 window; dev/validation split adjusted
accordingly, matching the precedent already set for other coverage-
limited sources, e.g. VIX9D, SMH).

Mechanism, named loser (Part II Sec II.6): a risk-sentiment-transmission
account -- a global risk-on/risk-off shift often first appears in
whichever major market is open, and carries through time zones as
follow-through capital reallocation reaches the next region to open
(Asia -> Europe -> US); slow-to-react participants who wait for their
own local session to open are the structurally lagging, and thus
losing, side if the move continues (CONTINUATION). A REVERSION account
(a foreign-session move is idiosyncratic/local and mean-reverts once
genuinely global information is reassessed by the time the US session
opens) is tested with equal seriousness.

Construction: daily resolution (matching the already-established
convention for other daily cross-asset inputs -- COT, real yields, DXY).
Causal (already-closed, known) foreign-index daily return -> MNQ's own
forward 1-day RTH return (next trading day, matching business-day
alignment between markets).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2021, validation 2022-2023 (narrowed per the
disclosed coverage limitation).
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

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "intl_indices"
FULL_START, FULL_END = date(2020, 1, 1), date(2023, 12, 31)
DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2023-12-31"


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    daily = rth.groupby("trading_date")["close"].last().sort_index()
    return daily


def load_index(path: Path, col: str) -> pd.Series:
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.tz_localize(None).dt.normalize()
    return df.set_index("date")[col].sort_index()


def run_block(panel: pd.DataFrame, pred_col: str, start: str, end: str, label: str):
    sub = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    s = sub.dropna(subset=[pred_col, "fwd_ret_1d"])
    if len(s) < 30:
        print(f"    {label}: too few obs (n={len(s)}), skipping")
        return
    r, p = stats.pearsonr(s[pred_col], s["fwd_ret_1d"])
    interp = "CONTINUATION" if r > 0 else "REVERSION"
    sig = "SIGNIFICANT" if p < 0.05 else "not significant"
    print(f"    {label}: n={len(s):,}  r={r:+.4f} [{interp}]  p={p:.4f} [{sig}]")


def main():
    print("Loading MNQ RTH bars 2020-2023...")
    rth = build_rth_bars(FULL_START, FULL_END)
    mnq_daily = build_daily_closes(rth)
    mnq_log = np.log(mnq_daily)

    print("Loading Nikkei 225 and DAX daily history...")
    n225 = load_index(DATA_DIR / "n225_daily_2020_2023.csv", "n225_close")
    gdaxi = load_index(DATA_DIR / "gdaxi_daily_2020_2023.csv", "gdaxi_close")

    panel = pd.DataFrame(index=mnq_daily.index)
    panel["mnq_close"] = mnq_daily
    panel["n225_close"] = n225.reindex(panel.index, method="ffill")
    panel["gdaxi_close"] = gdaxi.reindex(panel.index, method="ffill")
    panel["fwd_ret_1d"] = mnq_log.shift(-1) - mnq_log
    panel["n225_ret"] = np.log(panel["n225_close"]).diff()
    panel["gdaxi_ret"] = np.log(panel["gdaxi_close"]).diff()
    panel = panel.dropna(subset=["mnq_close"])

    for name, col in [("Nikkei 225", "n225_ret"), ("DAX", "gdaxi_ret")]:
        print(f"\n{'=' * 90}\n{name} own-session return -> MNQ next-session return\n{'=' * 90}")
        print("  DEVELOPMENT (2020-2021):")
        run_block(panel, col, DEV_START, DEV_END, "dev")
        print("  VALIDATION (2022-2023):")
        run_block(panel, col, VAL_START, VAL_END, "val")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests an INDEPENDENT foreign market's own return as an MNQ lead-lag predictor -- genuinely")
    print("distinct from every prior overnight construction (all MNQ-internal). Coverage limited to")
    print("2020-2023; continuation and reversion pre-registered as equally plausible outcomes.")


if __name__ == "__main__":
    main()
