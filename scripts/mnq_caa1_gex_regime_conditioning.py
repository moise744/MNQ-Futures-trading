"""A third fresh mechanism-inventory angle: does dealer Gamma Exposure
(GEX) regime discriminate MNQ_CAA1's own continuation-after-absorption
edge? Genuinely distinct from every prior MNQ_CAA1 conditioning attempt
this session (all of which used the OHLC+volume-native clustering-ratio
classifier) -- this uses already-owned OHLC+OPTIONS data
(`data/external_macro/squeezemetrics_dix_gex.csv`), reusing the already-
built `load_gex`/`prior_value` infrastructure verbatim (Part II Sec II.8)
from the archived program and v20.3's own GEX-regime screen.

Mechanism, named loser (Part II Sec II.6), following the identical,
already-used dealer gamma-hedging theory from v20.3 (there applied to
intraday momentum, unconditionally NULL) -- now applied to a candidate
this program did not have when v20.3 was run: in a NEGATIVE gamma
regime, option dealers are short gamma and must trade WITH the
direction of any move to stay hedged (pro-cyclical), which should
AMPLIFY a breakout once a heavily-tested level gives way -- i.e.
MNQ_CAA1's own continuation edge should be STRONGER. In a POSITIVE
gamma regime, dealers hedge counter-cyclically (dampening), which
should WEAKEN the same edge (the level-test is more likely to fail to
follow through). Both regimes tested, direction not assumed in either.

PRE-REGISTERED HYPOTHESIS, stated before any result is seen: MNQ_CAA1's
own continuation edge is stronger in the NEGATIVE-gamma regime than the
POSITIVE-gamma regime. Disclosed, expected limitation stated up front
(not a rescue if it materializes): negative-gamma days are already
documented as intrinsically rare on MNQ/Nasdaq-100 in this program's own
prior work (v20.3, v20.10 -- roughly 12-15% of trading days), so this
test may be underpowered in the negative-gamma cell regardless of the
true effect. Both regimes reported in full regardless of outcome (Part
I Sec 12). Not a rescue of MNQ_CAA1, which is already PROMISING/
EXPLORATORY on its own unconditioned merits.

GEX known as of a trading day's own close conditions the FOLLOWING
trading day's own MNQ_CAA1 events only -- strictly causal.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)
from ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex, prior_value

HORIZON = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str, gex: pd.Series):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(raw_block, vol_thresh)
    events = marked[marked["test_dir"] != 0].copy()

    event_dates = pd.DatetimeIndex([pd.Timestamp(d) for d in events["trade_date"]])
    events["prior_gex"] = prior_value(gex, event_dates).to_numpy()
    events = events.dropna(subset=["prior_gex"])
    print(f"  n events (with valid prior-day GEX): {len(events):,}")

    log_close = np.log(rth_full["close"])
    fwd = log_close.shift(-HORIZON) - log_close

    for regime_name, mask in [("NEGATIVE gamma", events["prior_gex"] < 0), ("POSITIVE gamma", events["prior_gex"] >= 0)]:
        sub_events = events[mask]
        sub_fwd = fwd.reindex(sub_events.index).dropna()
        e = sub_events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]
        print(f"\n  --- {regime_name}, n={len(signed):,} "
              f"({len(sub_events['trade_date'].unique())} distinct days) ---")
        if len(signed) < 30:
            print("    too few events, skipping")
            continue
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONTINUATION-leaning" if res.point_estimate > 0 else "REVERSAL-leaning"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    mean_signed_ret={res.point_estimate:+.6f} [{interp}], p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)
    gex = load_gex()

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})", gex)
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})", gex)

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Pre-registered expectation: continuation edge stronger in NEGATIVE-gamma than POSITIVE-gamma")
    print("regime. Disclosed expected limitation: negative-gamma days are rare on MNQ (prior work: ~12-15%")
    print("of days), so this test may be underpowered regardless of the true effect. Not a rescue of")
    print("MNQ_CAA1, already PROMISING/EXPLORATORY on its own unconditioned merits.")


if __name__ == "__main__":
    main()
