"""Stage 2 follow-up (budget-free): does the dev-block big-move quartile
pattern found in `opening_range_bigmove_and_filter_characterization.py`
(Q1: 5.8% vs Q4: 55.3% chance of a top-quartile rest-of-day range) hold
out-of-sample on 2024, or is it a dev-block artifact -- matching this
project's own established discipline of checking every striking pattern
before trusting it (per the last-30-min VIX lesson).

The dev-block quartile boundaries (both for opening_range and for the
"big move" threshold) are FROZEN from dev data only and applied unchanged
to validation -- never re-derived from 2024's own data, which would be a
lookahead/regime-matching artifact in itself.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, ".")

import pandas as pd

from scripts.intraday_early_range_persistence_evidence_gathering import build_panel as build_opening_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)


def _self_test():
    # Frozen dev-derived thresholds applied to a held-out set must not be
    # re-derived from that held-out set's own quantiles.
    dev = pd.DataFrame({"x": range(100)})
    frozen_q75 = dev["x"].quantile(0.75)
    valid = pd.DataFrame({"x": range(200, 210)})  # a shifted, disjoint range
    n_above_frozen = (valid["x"] >= frozen_q75).sum()
    assert n_above_frozen == len(valid), "frozen threshold from dev must apply unchanged to a shifted valid set"
    print("Self-test passed.")


def main():
    _self_test()

    print("\nLoading MNQ 1-minute RTH bars 2020-2024...")
    rth = build_rth_bars(date(2020, 1, 1), date(2024, 12, 31))
    panel = build_opening_panel(rth)
    panel["date"] = pd.to_datetime(panel["date"])

    dev = panel[panel["date"] <= pd.Timestamp(DEV_END)]
    valid = panel[panel["date"] >= pd.Timestamp(VALID_START)]

    # FROZEN from dev only.
    open_q = dev["opening_range"].quantile([0.25, 0.5, 0.75])
    rest_top_q = dev["rest_range"].quantile(0.75)
    print(f"  Frozen (dev-derived) opening-range quartile cuts: 25%={open_q[0.25]:.2f}  50%={open_q[0.5]:.2f}  "
          f"75%={open_q[0.75]:.2f}")
    print(f"  Frozen (dev-derived) 'big move' threshold (top-quartile rest_range): {rest_top_q:.2f}pt")

    def classify(x):
        if x < open_q[0.25]:
            return "Q1 (smallest)"
        elif x < open_q[0.5]:
            return "Q2"
        elif x < open_q[0.75]:
            return "Q3"
        return "Q4 (largest)"

    print(f"\n{'='*90}\nDEV BLOCK (re-derived for reference, matches the earlier characterization)\n{'='*90}")
    dev = dev.assign(open_quartile=dev["opening_range"].apply(classify))
    for q in ["Q1 (smallest)", "Q2", "Q3", "Q4 (largest)"]:
        sub = dev[dev["open_quartile"] == q]
        p_big = (sub["rest_range"] >= rest_top_q).mean()
        print(f"  {q}: n={len(sub)}  P(big move) = {100*p_big:.1f}%")

    print(f"\n{'='*90}\nVALIDATION BLOCK (2024, genuinely out-of-sample, frozen dev thresholds applied unchanged)\n{'='*90}")
    valid = valid.assign(open_quartile=valid["opening_range"].apply(classify))
    for q in ["Q1 (smallest)", "Q2", "Q3", "Q4 (largest)"]:
        sub = valid[valid["open_quartile"] == q]
        if len(sub) == 0:
            print(f"  {q}: n=0 (no validation-block days fell in this dev-derived bucket)")
            continue
        p_big = (sub["rest_range"] >= rest_top_q).mean()
        print(f"  {q}: n={len(sub)}  P(big move) = {100*p_big:.1f}%  (baseline would be 25.0% if uninformative)")


if __name__ == "__main__":
    main()
