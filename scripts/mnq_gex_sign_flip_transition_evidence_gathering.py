"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.216+)
-- continuing the fourth-independent-directional-edge search: a fresh
TRANSITION-EVENT framing of dealer Gamma Exposure (GEX, SqueezeMetrics,
already owned and validated as a magnitude predictor -- Hypothesis
RRRRRR, GEX -> forward RTH range), genuinely distinct from every prior
GEX construction this program has tried (a static REGIME split: v20.3
intraday-momentum-by-regime NULL, v22.21 MNQ_CAA1-by-regime
inconclusive/power-limited, v22.10 order-flow-by-regime NULL). None of
those asked about the TRANSITION itself -- the specific day GEX crosses
from negative to positive (or the reverse), the day dealer hedging flow
mechanically REVERSES DIRECTION, not merely which side of zero it sits
on.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: FLIP-TO-NEGATIVE account -- the transition into
negative-gamma territory forces dealers to begin trading WITH the
prevailing direction (pro-cyclical hedging) for the first time in a
while, a genuine regime change that should coincide with, or shortly
precede, amplified directional movement (favoring whichever direction
price is already moving on the flip day). FLIP-TO-POSITIVE account is
the mirror -- a shift into dampening/counter-cyclical hedging should
coincide with a REVERSAL of whatever move was underway, since dealers
now trade AGAINST the prevailing direction.

Construction: daily, using the already-validated GEX series (prior
trading day's own value only, `prior_value`, reused verbatim from the
GEX-regime screen to avoid any lookahead). A flip event = today's own
GEX sign differs from yesterday's own GEX sign. Two flip types tested
separately (to-negative, to-positive); for each, the SAME trading day's
own full-session return is used as the "prevailing direction" (sign),
and the FOLLOWING day's own full-session return is the forward target,
signed onto that prevailing direction -- i.e. does the flip day's own
move continue (flip-to-negative account) or reverse (flip-to-positive
account) the next day.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Both flip types disclosed regardless of outcome (Part I Sec
12 anti-cherry-picking).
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
from ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex, prior_value

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(day_open=("open", "first"), day_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["full_ret"] = np.log(daily["day_close"] / daily["day_open"])

    print("Loading GEX (SqueezeMetrics), aligning causally (prior trading day's own value only)...")
    gex = load_gex()
    daily["gex"] = prior_value(gex, daily.index)
    daily["gex_sign"] = np.sign(daily["gex"])
    daily["prior_gex_sign"] = daily["gex_sign"].shift(1)
    daily["flip_to_negative"] = (daily["gex_sign"] < 0) & (daily["prior_gex_sign"] >= 0)
    daily["flip_to_positive"] = (daily["gex_sign"] >= 0) & (daily["prior_gex_sign"] < 0)

    daily["next_open"] = daily["day_open"].shift(-1)
    daily["next_close"] = daily["day_close"].shift(-1)
    daily["next_day_ret"] = np.log(daily["next_close"] / daily["next_open"])
    return daily.dropna(subset=["full_ret", "gex_sign", "prior_gex_sign", "next_day_ret"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]

    for name, mask, predicted in [
        ("FLIP-TO-NEGATIVE (predicted CONTINUATION)", block["flip_to_negative"], "continuation"),
        ("FLIP-TO-POSITIVE (predicted REVERSAL)", block["flip_to_positive"], "reversal"),
    ]:
        sub = block[mask]
        sub = sub[sub["full_ret"] != 0]
        print(f"\n  {name}: n={len(sub):,}")
        if len(sub) < 15:
            print("    too few events, skipping")
            continue
        signed = (sub["next_day_ret"] * np.sign(sub["full_ret"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        actual = "continuation" if res.point_estimate > 0 else "reversal"
        match = "MATCHES prediction" if actual == predicted else "CONTRADICTS prediction"
        print(f"    next-day return signed onto flip-day direction: mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({actual}, {match})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily GEX-sign-flip panel...")
    panel = build_daily_panel(rth)
    print(f"Total usable trading days with GEX coverage: {len(panel):,}")
    print(f"  Total flip-to-negative days: {panel['flip_to_negative'].sum():,}")
    print(f"  Total flip-to-positive days: {panel['flip_to_positive'].sum():,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("GEX sign-FLIP (transition event), genuinely distinct from every prior static GEX-regime split.")


if __name__ == "__main__":
    main()
