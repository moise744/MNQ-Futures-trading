"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.325+) --
continuing the owner-authorized MBO reopening for Track B. A genuinely
fresh combination: does the DIRECTION of REAL aggressor order flow
during a heavy-volume test of the prior RTH day's own high/low predict
the eventual outcome -- distinct from `MNQ_CAA1`'s own frozen mechanism
(v22.6-11), which uses a pure OHLC+VOLUME MAGNITUDE proxy (a causal
volume-ratio tercile) and cannot see WHICH side (aggressive buying vs.
aggressive selling) is actually doing the heavy trading at the level.
This is genuinely new Discovery-phase work -- `MNQ_CAA1`'s own
registered specification is entirely untouched throughout.

Named loser (Part II Sec II.6), both tested with equal seriousness:
AGGRESSOR-CONFIRMS account -- when the level is tested by heavy volume
that is ALSO aggressor-imbalanced in the breakout's own direction (e.g.
resistance tested by aggressive BUYING), that is a genuinely more
informed, more likely-to-eventually-succeed test than one where the
heavy volume is actually two-sided or contrary (mechanically consistent
with `MNQ_CAA1`'s own already-validated continuation-after-absorption
finding, but now directly verified with real flow direction instead of
inferred from total volume alone). AGGRESSOR-CONTRARIAN account -- heavy
volume that is net SELLING into a test of resistance (or net buying into
a test of support) reflects genuine two-sided contention/defense, a
more decisively rejected/fought level, favoring the FADE instead.

Construction: reuses the prior-RTH-day-level infrastructure verbatim
(v21.3/`MNQ_CAA1`'s own sibling screens); a "test" event = price
approaches within TOLERANCE_FRAC of the level without a genuine close
break (the same tolerance-based definition already used for `MNQ_CAA1`
itself, v22.6); at each test event, the REAL aggressor order-flow
imbalance over the preceding IMBALANCE_WINDOW_MIN minutes (buy_vol -
sell_vol, signed) is computed from the already-cached, already-verified
2020 MBO extraction; events are split by whether that real flow
CONFIRMS the breakout-direction bias (aggressive buying at resistance /
aggressive selling at support) or CONTRADICTS it. Forward return signed
onto the CONTINUATION direction (an eventual break, matching `MNQ_CAA1`'s
own registered direction) in each subgroup.

Genuinely OHLC+MBO, single-period (2020 only -- the only MBO block with
both real order flow AND the genuine OHLCV data `MNQ_CAA1`'s own level
construction depends on; the 2026 block's MBO-reconstructed close series
was never validated for this kind of tolerance-based intrabar level-test
detection). NOT a two-gate test -- honestly disclosed as Discovery-phase,
single-period research. Budget-free -- no variant budget consumed
(MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely
untouched.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels, to_rth,
)

TOLERANCE_FRAC = 0.10  # matches MNQ_CAA1's own registered tolerance (10% of the prior day's own range)
IMBALANCE_WINDOW_MIN = 5
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"


def find_level_tests(rth: pd.DataFrame) -> pd.DataFrame:
    """A 'test' event: the bar's own high comes within TOLERANCE_FRAC of the prior day's own high
    WITHOUT a genuine close break (mirror for the low). One event per day per direction (the first
    qualifying bar), matching MNQ_CAA1's own established convention."""
    rth = rth.copy()
    phi = rth["prior_day_high"].to_numpy()
    plo = rth["prior_day_low"].to_numpy()
    prior_range = phi - plo
    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    closes = rth["close"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)

    test_dir = np.zeros(n, dtype=int)  # +1 = test of resistance (prior high), -1 = test of support (prior low)
    tested_up_today, tested_down_today = set(), set()
    for i in range(n):
        if np.isnan(phi[i]) or prior_range[i] <= 0:
            continue
        d = dates[i]
        tol = TOLERANCE_FRAC * prior_range[i]
        near_hi = (phi[i] - highs[i]) <= tol and highs[i] <= phi[i] and closes[i] < phi[i]
        near_lo = (lows[i] - plo[i]) <= tol and lows[i] >= plo[i] and closes[i] > plo[i]
        if near_hi and d not in tested_up_today:
            test_dir[i] = 1
            tested_up_today.add(d)
        if near_lo and d not in tested_down_today:
            test_dir[i] = -1
            tested_down_today.add(d)
    rth["test_dir"] = test_dir
    return rth


def main():
    print("Loading MNQ continuous front-month OHLCV corpus for 2020...")
    full = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31), roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = find_level_tests(rth)

    print("Loading cached 2020 MBO order-flow...")
    flow_2020 = pd.read_parquet(CACHE_DIR / "flow_2020.parquet")
    flow_2020 = flow_2020.groupby("minute", as_index=False).agg(buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"))
    mf = flow_2020.set_index("minute").sort_index().reindex(rth.index, fill_value=0)
    total = mf["buy_vol"] + mf["sell_vol"]
    signed = mf["buy_vol"] - mf["sell_vol"]
    roll_signed = signed.rolling(IMBALANCE_WINDOW_MIN).sum()
    roll_total = total.rolling(IMBALANCE_WINDOW_MIN).sum()
    rth["ofi"] = (roll_signed / roll_total.replace(0, np.nan))  # not shifted: includes the test bar's own window, by design

    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close

    events = rth[rth["test_dir"] != 0].dropna(subset=["ofi"]).copy()
    print(f"\nTotal level-test events with valid real order flow: {len(events):,} "
          f"(resistance-tests={int((events['test_dir'] == 1).sum())}, support-tests={int((events['test_dir'] == -1).sum())})")

    # AGGRESSOR-CONFIRMS: flow direction matches the eventual-breakout direction (buying at resistance, selling at support)
    confirms = events[np.sign(events["ofi"]) == events["test_dir"]]
    contradicts = events[np.sign(events["ofi"]) == -events["test_dir"]]
    print(f"  AGGRESSOR-CONFIRMS subset: n={len(confirms):,}")
    print(f"  AGGRESSOR-CONTRADICTS subset: n={len(contradicts):,}")

    for name, sub in [("AGGRESSOR-CONFIRMS", confirms), ("AGGRESSOR-CONTRADICTS", contradicts)]:
        print(f"\n  -- {name}, forward return signed onto CONTINUATION (eventual breakout) direction --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            s = sub.dropna(subset=[col])
            if len(s) < 30:
                print(f"    horizon={h}m: too few obs (n={len(s)}), skipping")
                continue
            signed_ret = s[col] * s["test_dir"]
            res = block_bootstrap_mean(signed_ret.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION (eventual break)" if res.point_estimate > 0 else "FADE (level holds)"
            print(f"    horizon={h}m: n={len(signed_ret):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Real aggressor order-flow direction at a heavy-volume prior-day-level test, distinct from")
    print("MNQ_CAA1's own volume-MAGNITUDE-only proxy. 2020-only, single-period, NOT a two-gate test.")


if __name__ == "__main__":
    main()
