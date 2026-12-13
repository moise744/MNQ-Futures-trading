"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.28+) --
a genuinely fresh, classical-TA-grounded candidate never before tested in
this program: ACCUMULATION/DISTRIBUTION (A/D) LINE DIVERGENCE. The A/D
line (Chaikin) is a running, volume-weighted measure of buying vs. selling
pressure within each bar's own range: CLV = ((close-low)-(high-close)) /
(high-low) (+1 = close at the bar's own high, -1 = close at the bar's own
low), and the A/D line is the causal cumulative sum of CLV * volume.

MECHANISM, named loser (Part II Sec II.6): when price makes a new local
high but the A/D line does NOT confirm it (a "bearish divergence"), the
new price high was achieved on relatively weak internal buying pressure
(closes nearer the bar's own low despite the higher price extreme, or on
thin volume) -- plausibly late, uninformed breakout-chasers pushing price
to a fresh extreme without genuine sustained participation behind it, a
structurally weak hand vulnerable to reversal once that thin push
exhausts. The symmetric bullish-divergence account applies to new lows.
The CONTRASTING "confirmed" case (price and A/D both make a fresh
extreme together) is tested as a natural comparison group: a genuinely
new price extreme WITH strong underlying volume-weighted participation is
the CONTINUATION-consistent account (real, participation-backed
directional pressure, not exhaustion).

This is a well-known, decades-old technical construction (Chaikin) --
per the staleness gate (Part II Sec II.7), a real prior expectation this
screen may simply be arbitraged away in a modern, algorithmically-
monitored instrument is disclosed up front, not discovered only after
the result comes back null.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP -> SCALP
-> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = a trailing 60-bar (~1 hour)
window exists within the current RTH day. EVENT = the current bar sets a
fresh 60-bar price extreme (high or low). MICROSTRUCTURE REACTION =
whether the A/D line's own causal running value ALSO sets a fresh 60-bar
extreme in the same direction (CONFIRMED) or fails to (DIVERGENT).
ENTRY = at the event bar's own close, betting reversal (divergent case)
or continuation (confirmed case). STOP/SCALP: not derived here -- Stage 1
Discovery only.

No-lookahead discipline: both the price extreme and the A/D extreme used
for the "is this bar a fresh extreme" test are computed over the PRIOR 60
bars only (shifted by one bar before the rolling window), never including
the current bar's own value -- the current bar's own high/low/A-D value
is compared AGAINST that already-known prior extreme, not against a
window that already contains itself.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1 trial). Split-
sample discipline (Part I Sec 10) applied from this first run: dev
2020-2022, validation 2023-2025. Data scope: pure OHLC+volume, RTH session
only (Part I Sec 3) -- MNQ's own exchange-reported volume, used freely.
Rolling windows computed per-day (grouped by trade_date) to avoid
cross-day contamination at the start of each session.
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

WINDOW_BARS = 60  # ~1 hour, trailing, prior-bars-only (no lookahead)
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_ad_divergence(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rng = (rth["high"] - rth["low"]).replace(0, np.nan)
    clv = ((rth["close"] - rth["low"]) - (rth["high"] - rth["close"])) / rng
    ad_vol = clv * rth["volume"]
    rth["ad_cum"] = ad_vol.groupby(rth["trade_date"]).cumsum()

    def prior_roll(series: pd.Series, how: str) -> pd.Series:
        shifted = series.shift(1)
        grouped = shifted.groupby(rth["trade_date"])
        if how == "max":
            return grouped.transform(lambda s: s.rolling(WINDOW_BARS, min_periods=WINDOW_BARS).max())
        return grouped.transform(lambda s: s.rolling(WINDOW_BARS, min_periods=WINDOW_BARS).min())

    prior_price_high = prior_roll(rth["high"], "max")
    prior_price_low = prior_roll(rth["low"], "min")
    prior_ad_high = prior_roll(rth["ad_cum"], "max")
    prior_ad_low = prior_roll(rth["ad_cum"], "min")

    new_price_high = rth["high"] > prior_price_high
    new_price_low = rth["low"] < prior_price_low
    ad_confirms_high = rth["ad_cum"] > prior_ad_high
    ad_confirms_low = rth["ad_cum"] < prior_ad_low

    rth["event"] = "none"
    rth.loc[new_price_high & ad_confirms_high, "event"] = "confirmed_high"
    rth.loc[new_price_high & ~ad_confirms_high, "event"] = "divergent_high"
    rth.loc[new_price_low & ad_confirms_low, "event"] = "confirmed_low"
    rth.loc[new_price_low & ~ad_confirms_low, "event"] = "divergent_low"
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]

    log_close = np.log(rth_full["close"])
    groups = {
        "DIVERGENT (expect REVERSAL)": {
            "divergent_high": -1,  # new price high, A/D failed to confirm -> expect DOWN
            "divergent_low": 1,    # new price low, A/D failed to confirm -> expect UP
        },
        "CONFIRMED (expect CONTINUATION)": {
            "confirmed_high": 1,   # new price high, A/D confirms -> expect continued UP
            "confirmed_low": -1,   # new price low, A/D confirms -> expect continued DOWN
        },
    }

    for group_name, event_map in groups.items():
        mask = block["event"].isin(event_map.keys())
        events = block[mask].copy()
        events["direction"] = events["event"].map(event_map)
        print(f"\n  --- {group_name} (n={len(events):,}) ---")
        if len(events) < 30:
            print("    too few events, skipping")
            continue
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(events.index).dropna()
            e = events.loc[sub_fwd.index]
            signed = sub_fwd * e["direction"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONFIRMS OWN HYPOTHESIS" if res.point_estimate > 0 else "CONTRADICTS OWN HYPOTHESIS"
            print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = build_ad_divergence(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A genuinely fresh, classical-TA-grounded construction (A/D line divergence, Chaikin) never")
    print("tested in this program. Disclosed staleness-gate expectation: a well-known, decades-old")
    print("indicator may simply be arbitraged away in a modern, algorithmically-monitored instrument.")


if __name__ == "__main__":
    main()
