"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
an OHLC+options screen combining two already-investigated, independently
motivated pieces: the RTH-only intraday-momentum construction from the GHLZ
literature screen (`mnq_phaseC_intraday_momentum_literature_evidence_
gathering.py`, RESEARCH_RULES.md v19.18, NULL unconditionally and in a realized-
volatility-regime split) and dealer Gamma Exposure (GEX), already owned
(`data/external_macro/squeezemetrics_dix_gex.csv`) and already validated as
a MAGNITUDE predictor on this exact instrument in the archived program
(Hypothesis RRRRRR, GEX -> forward RTH range). Per Part I Sec 3/Sec 19's own
v20.0 broadening, GEX is now a full PRIMARY input, not merely a
volatility-magnitude conditioning variable -- this screen asks the
DIRECTION question (Part I Sec 6) that has not yet been formally tested on
this dataset with this session's own standard methodology.

Mechanism, named loser (Part II Sec II.6): dealer gamma-hedging theory
(well-established in options-market-making literature -- see e.g. the
mechanism SqueezeMetrics's own GEX metric is built to measure) predicts a
SPECIFIC, falsifiable directional interaction, not just a magnitude effect:
in a NEGATIVE gamma regime, option dealers are short gamma and must trade
WITH the direction of any move to stay hedged (buy as price rises, sell as
it falls) -- this is mechanically pro-cyclical and should AMPLIFY existing
intraday moves (the first-half-hour move should predict a same-signed
last-half-hour move -- MOMENTUM). In a POSITIVE gamma regime, dealers are
long gamma and hedge counter-cyclically (sell as price rises, buy as it
falls) -- mechanically dampening/mean-reverting, which should WEAKEN or
REVERSE the same relationship. Uninformed directional traders positioned
against the dealer-hedging flow are the structurally slow counterparty.
Both regimes tested, direction not assumed in either.

Data scope/labeling (Part I Sec 3): OHLC (RTH intraday bars, MNQ) + options
(GEX, daily, SqueezeMetrics via data/external_macro/) -- explicitly labeled
OHLC+options, never to be silently merged with a pure-OHLC finding.
GEX known as of a trading day's own close is used to condition the FOLLOWING
trading day only (`prior_value`, reused from `ml3_gex_vxn_momentum_
direction_evidence_gathering.py` per Part II Sec II.8's reuse discipline) --
strictly causal, no lookahead.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start: dev 2020-2022, validation
2023-2025, matching this session's own established convention (GEX/DIX data
covers 2011-2026, well beyond what's needed).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.mnq_phaseC_intraday_momentum_literature_evidence_gathering import build_daily, to_rth
from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex, prior_value

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = daily.dropna(subset=["first_half_hour_ret", "last_half_hour_ret", "gex"])
    print(f"  Total days with both windows + GEX: {len(sub):,}")

    xs = sub["first_half_hour_ret"].to_numpy()
    ys = sub["last_half_hour_ret"].to_numpy()
    res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    interp = "MOMENTUM" if res.point_estimate > 0 else "REVERSAL"
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  UNCONDITIONAL: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} [{sig}]")

    for regime_name, regime_df in [
        ("NEGATIVE-gamma (predicted MOMENTUM)", sub[sub["gex"] < 0]),
        ("POSITIVE-gamma (predicted REVERSAL/weaker)", sub[sub["gex"] >= 0]),
    ]:
        if len(regime_df) < 30:
            print(f"  {regime_name}: too few obs (n={len(regime_df)}), skipping")
            continue
        xs_r = regime_df["first_half_hour_ret"].to_numpy()
        ys_r = regime_df["last_half_hour_ret"].to_numpy()
        res_r = block_bootstrap_correlation(xs_r.tolist(), ys_r.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp_r = "MOMENTUM" if res_r.point_estimate > 0 else "REVERSAL"
        sig_r = "SIGNIFICANT" if res_r.p_value < 0.05 else "not significant"
        print(f"  {regime_name}: n={len(regime_df):,}, r={res_r.point_estimate:+.4f} [{interp_r}], "
              f"p={res_r.p_value:.4f} [{sig_r}], CI=[{res_r.ci_low:+.4f},{res_r.ci_high:+.4f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    daily = build_daily(rth)
    print(f"Total RTH trading days with both windows present: {len(daily):,}")

    print("Loading GEX (SqueezeMetrics), aligning causally (prior trading day's own value only)...")
    gex = load_gex()
    daily["gex"] = prior_value(gex, daily.index)
    n_neg = (daily["gex"] < 0).sum()
    n_pos = (daily["gex"] >= 0).sum()
    print(f"  GEX coverage: {daily['gex'].notna().sum():,} / {len(daily):,} days. "
          f"Negative-gamma days: {n_neg:,}, positive-gamma days: {n_pos:,}")

    dev = daily[(daily.index.date >= pd.Timestamp(DEV_START).date()) & (daily.index.date <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index.date >= pd.Timestamp(VAL_START).date()) & (daily.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+options screen (Part I Sec 3, v20.0). Split-sample discipline (Part I Sec 10): a result")
    print("is only described as encouraging if BOTH development and validation independently show the")
    print("SAME regime-dependence pattern (negative-gamma stronger momentum than positive-gamma) with")
    print("clearing significance -- and, per this session's own relearned lesson, checked year-by-year")
    print("before being trusted if it does.")


if __name__ == "__main__":
    main()
