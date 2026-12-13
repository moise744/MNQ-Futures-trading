"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.252+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): a fresh conditioning of the
continuation-after-absorption mechanism (`MNQ_CAA1`'s own sibling
construction on XAU/USD, v22.38, NULL -- did not transfer from MNQ)
using the just-validated GVZ magnitude classifier (v22.249) -- a
genuinely new regime dimension never used as a conditioning variable on
this base candidate before. Not a rescue of the closed NULL result --
an independently-motivated new question about whether the mechanism is
regime-dependent, pre-registered before results are seen, both regimes
reported regardless of outcome (Part I Sec 12). MNQ_CAA1 itself remains
entirely frozen and untouched -- this only re-examines the already-NULL
XAU/USD sibling construction.

Mechanism, named loser: HIGH-GVZ (elevated fear/hedging demand) plausibly
reflects a market state where heavy-volume tests of a level are more
likely genuine, information-driven pressure building toward an eventual
break (favoring the continuation account); LOW-GVZ (calm conditions)
plausibly reflects a state where such tests are more often absorbed and
defended (favoring the fade/no-effect account already found). Both
regimes tested with equal seriousness.

Construction: reuses the identical frozen construction from the parent
screen (v22.38) verbatim; GVZCLS's own level, 1-business-day-lagged,
terciled within each block (only HIGH and LOW compared).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run: dev 2020-2022, validation 2023
-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import (
    build_ny_session, build_prior_day_levels, compute_vol_ratio, find_absorption_tests,
    HIGH_VOLUME_TERCILE,
)

GVZ_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_gvzcls.csv"
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_gvz_level() -> pd.Series:
    df = pd.read_csv(GVZ_PATH, parse_dates=["observation_date"])
    df = df.set_index("observation_date")["GVZCLS"].dropna().sort_index()
    return df.shift(1)


def run_block(ny_full: pd.DataFrame, gvz_level: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    raw_block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) &
                         (ny_full["trade_date"] <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(raw_block, vol_thresh)
    events = marked[marked["test_dir"] != 0].copy()

    gvz_aligned = gvz_level.reindex(pd.to_datetime(events["trade_date"]), method="ffill").to_numpy()
    events["gvz"] = gvz_aligned
    events = events.dropna(subset=["gvz"])
    print(f"  n absorption-test events with GVZ available: {len(events):,}")

    gvz_lo = events["gvz"].quantile(1 / 3)
    gvz_hi = events["gvz"].quantile(2 / 3)
    low_gvz = events[events["gvz"] <= gvz_lo]
    high_gvz = events[events["gvz"] >= gvz_hi]
    print(f"  LOW-GVZ n={len(low_gvz):,}, HIGH-GVZ n={len(high_gvz):,}")

    log_close = np.log(ny_full["close"])
    for name, sub_events in [("LOW-GVZ", low_gvz), ("HIGH-GVZ", high_gvz)]:
        if len(sub_events) < 30:
            print(f"    [{name}] too few events, skipping")
            continue
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            fwd_events = fwd.reindex(sub_events.index)
            signed = (fwd_events * sub_events["test_dir"]).dropna().tolist()
            if len(signed) < 20:
                continue
            res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    [{name:>9}] {h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus and GVZ series...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny = build_prior_day_levels(ny)
    ny = compute_vol_ratio(ny)
    gvz_level = load_gvz_level()

    run_block(ny, gvz_level, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, gvz_level, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether GVZ regime discriminates the continuation-after-absorption mechanism's own")
    print("failed cross-instrument transfer to XAU/USD (v22.38, NULL) -- MNQ_CAA1 itself untouched.")


if __name__ == "__main__":
    main()
