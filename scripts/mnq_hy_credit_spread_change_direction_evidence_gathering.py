"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.240+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): a genuinely fresh, fundamentally
-grounded conditioning variable never tested as a direct MNQ predictor
in this program -- the day-over-day CHANGE in the ICE BofA US High Yield
Option-Adjusted Spread (FRED BAMLH0A0HYM2), already-owned data
(`data/external_macro/fred_bamlh0a0hym2.csv`), never used on this active
program's own MNQ track before. Distinct from every options/volatility
-surface series already tested (GEX, DIX, VIX9D, VIX-futures positioning,
SKEW) and from the already-tested real-yield/nominal-yield/yield-curve
-slope screens (v22.87-91, v22.142) -- this is a genuine CREDIT-market
signal, not a rates or equity-options one, a structurally different risk
channel.

Disclosed coverage limitation (`reference_ice_bofa_fred_blocked.md`,
already-documented memory): FRED's own copy of this ICE BofA series is
blocked to ~2023-08-onward only, unlike DGS10/DFII10/DGS2/VIXCLS which
are unaffected. This does NOT support this program's own standard
2020-2022/2023-2025 split -- a narrower within-window split is used
instead (dev 2023-08 through 2024-12, validation 2025-01 through 2026
-08), matching the already-established precedent for other narrow
-coverage series in this program (VIX9D, SMH, calendar-spread).

Mechanism, named loser (Part II Sec II.6): the widely-cited "credit
leads equity" account -- WIDENING high-yield spreads reflect
deteriorating risk appetite and tightening financial conditions among
the most credit-sensitive borrowers, a classic early-warning signal for
broader risk-asset weakness (the same logic already used for VIX-futures
positioning and dealer-gamma screens elsewhere in this program).
NARROWING spreads reflect easing conditions, predicting strength. A
CONTRARIAN/already-priced-in account (bond-market credit spreads are
professionally, continuously monitored -- a famous relationship this
program's own staleness gate, Part II Sec II.7, expects to often already
be arbitraged into prices) is tested with equal seriousness.

Construction: daily frequency, reuses the DFII10 screen's own verified
lag/reindex/signed-correlation pattern verbatim (v22.87). BAMLH0A0HYM2's
own day-over-day change, using a 1-business-day-lagged value (a
conservative choice avoiding same-day lookahead, no confirmed real-time
publish-time verification done for this series); MNQ's own forward
1/3/5-trading-day RTH close-to-close return, signed onto the spread
change's own direction (a NEGATIVE result = confirms the credit-leads
-equity account; POSITIVE = contradicts it).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not a
pre-registered hypothesis, no variant budget consumed.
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

HY_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_bamlh0a0hym2.csv"
FORWARD_HORIZONS_DAYS = [1, 3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2023-08-01", "2024-12-31"
VAL_START, VAL_END = "2025-01-01", "2026-08-31"


def load_hy_spread_change() -> pd.Series:
    df = pd.read_csv(HY_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["BAMLH0A0HYM2"].dropna().sort_index()
    change = df.diff()
    return change.shift(1)


def build_daily_closes(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    closes = rth.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(daily_close: pd.Series, hy_change: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = daily_close.index
    hc_aligned = hy_change.reindex(idx, method="ffill")

    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    for h in FORWARD_HORIZONS_DAYS:
        fwd = np.log(daily_close.shift(-h)) - np.log(daily_close)
        sub = pd.DataFrame({"hc": hc_aligned, "fwd": fwd}).loc[block_mask].dropna()
        sub = sub[sub["hc"] != 0]
        signed = (sub["fwd"] * -np.sign(sub["hc"])).tolist()  # negate: widening spread -> predicted DOWN
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONFIRMS credit-leads-equity" if res.point_estimate > 0 else "CONTRADICTS credit-leads-equity"
        print(f"  horizon={h}d: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    hy_change = load_hy_spread_change()
    print(f"HY spread data range: {hy_change.dropna().index.min().date()} to {hy_change.dropna().index.max().date()}")

    run_block(daily_close, hy_change, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_close, hy_change, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the 'credit leads equity' account directly on MNQ, using already-owned FRED")
    print("BAMLH0A0HYM2 (HY OAS) data, never used as a direct predictor on this track before.")


if __name__ == "__main__":
    main()
