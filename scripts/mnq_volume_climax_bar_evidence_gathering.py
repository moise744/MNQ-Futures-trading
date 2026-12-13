"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.29+) --
a genuinely fresh candidate never before tested in this program: the
DAY'S OWN VOLUME-CLIMAX BAR -- the single 1-minute bar with the highest
volume within each RTH session -- and whether its own directional close
predicts continuation or reversal over the following minutes.

This is a distinct construction from everything already tested: unlike
the breakout-absorption family (MNQ_CAA1 and relatives), which conditions
on volume AT AN OBJECTIVELY DEFINED PRICE LEVEL, this candidate makes no
reference to any price level at all -- it identifies the single moment
of maximum transactional intensity within the session, wherever price
happens to be, and asks whether THAT moment's own directional resolution
carries forward information. It also combines Part I Sec 5's own "volume"
and "time-of-day" families in a way not yet tried (the climax bar's own
timing within the session is recorded and reported descriptively).

MECHANISM, named loser (Part II Sec II.6), both tested with equal
seriousness: the volume-climax bar marks the point of maximum
participation/most decisive transactional activity for the day -- a
CONTINUATION account holds this reflects a genuine, information-driven
surge (news, a large institutional order, a decisive directional
resolution) that has more room to keep influencing price through the
rest of the session; a REVERSAL account holds the climax instead marks a
capitulation/exhaustion point -- the point at which the last, most
urgent participants finish transacting, after which the move is
structurally more likely to fade as that urgency dissipates and normal
two-sided liquidity reasserts itself.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP -> SCALP
-> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = an RTH session in progress.
EVENT = the single bar with that day's own maximum volume. MICROSTRUCTURE
REACTION = tested directly via forward return, signed onto the climax
bar's own directional close (close > open = bullish). ENTRY = at the
climax bar's own close (necessarily known only in hindsight relative to
the FULL session's own eventual maximum -- see the disclosed lookahead
caveat below). STOP/SCALP: not derived here -- Stage 1 Discovery only.

IMPORTANT DISCLOSED CAVEAT (Part II Sec II.10, no-lookahead discipline):
identifying "the day's own maximum-volume bar" as it happens in real time
requires knowing that no LATER bar in the same session will have higher
volume -- information not genuinely available until the session ends.
This screen is therefore an HONEST, EXPLICITLY-LABELED LOOKAHEAD
DIAGNOSTIC, not a live-tradable signal in its tested form: it answers
"does the day's own eventual volume climax carry forward information,
in principle" as a Discovery-phase existence question, before any real
entry-timing research (e.g., "is a bar's volume unusually likely to be
the day's own eventual maximum once it exceeds some rolling multiple of
the trailing average, in a way detectable in real time") is attempted.
Any promising result here would require a SEPARATE, genuinely causal
follow-up construction before being treated as tradable.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1 trial). Split-
sample discipline (Part I Sec 10) applied from this first run: dev
2020-2022, validation 2023-2025. Data scope: pure OHLC+volume, RTH session
only (Part I Sec 3). One event per trading day -- daily-level
significance via block-bootstrap with block_size=5 (~1 trading week),
matching this program's own established convention for daily series
(e.g. v19.13, v22.26).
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

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 5  # daily-level series, ~1 trading week
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_climax_events(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["minutes_since_open"] = rth.groupby("trade_date").cumcount()
    idx_of_max = rth.groupby("trade_date")["volume"].idxmax()
    events = rth.loc[idx_of_max].copy()
    events["direction"] = np.sign(events["close"] - events["open"])
    events = events[events["direction"] != 0]
    return events


def run_block(rth_full: pd.DataFrame, events_all: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    events = events_all[(events_all.index.date >= pd.Timestamp(start).date()) & (events_all.index.date <= pd.Timestamp(end).date())].copy()
    print(f"  n climax-bar events: {len(events):,} "
          f"({(events['direction'] == 1).sum():,} bullish, {(events['direction'] == -1).sum():,} bearish)")
    print(f"  climax-bar timing (minutes since RTH open): "
          f"mean={events['minutes_since_open'].mean():.1f}, median={events['minutes_since_open'].median():.1f}, "
          f"pct in first 30min={100 * (events['minutes_since_open'] < 30).mean():.1f}%, "
          f"pct in last 30min={100 * (events['minutes_since_open'] > 360).mean():.1f}%")

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    events_all = build_climax_events(rth)

    run_block(rth, events_all, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, events_all, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("A genuinely fresh candidate (the day's own volume-climax bar), explicitly labeled as an honest")
    print("lookahead diagnostic (identifying the day's own EVENTUAL max-volume bar requires session-end")
    print("hindsight) -- an existence question, not yet a live-tradable construction. Continuation and")
    print("reversal pre-registered as equally plausible, informative outcomes.")


if __name__ == "__main__":
    main()
