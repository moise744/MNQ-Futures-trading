"""Re-run of the 2024 out-of-sample replication check
(`hypothesis_s_2024_validation_replication.py`) under the FULLY CORRECTED
trading-day construction (`phase8_hypothesis_s_full_correction_retest.py`),
now that the Sunday/holiday session-boundary bug fix is complete and
verified (`reports/PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`).

The original check ran on the buggy raw-UTC-date construction and found
the 2024 block itself inconclusive (see printed result below for the
corrected figures; the original's own qualitative characterization was
already "inconclusive," not a clean replication either way -- this
re-check asks whether that characterization still holds, not whether a
clean pass flips to a clean fail).

This is a bug-correction re-run of an ALREADY-LOGGED trial
(`H_S_2024_validation_replication`), not a new hypothesis -- per this
project's own established convention this session (the core Sunday-
contamination re-test itself was not logged as a fresh trial for the same
reason), this is NOT logged against the variant budget again. Applies
H_S's exact frozen construction and decision rule, unchanged -- only the
underlying day-construction bug is fixed, identical to every other Phase
8 correction this session.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile
from scripts.phase8_hypothesis_s_intraday_characterization import build_signal_events

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def run_on_block(start: date, end: date, label: str):
    minute = load_continuous_front_month(start=start, end=end)
    profile = build_fully_corrected_profile(minute)
    eff_sample = build_signal_events(profile)

    closes = profile["close"].to_numpy()
    n = len(closes)
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    idx = eff_sample["signal_row_idx"].to_numpy()
    eff_sample["fwd_ret_5d"] = [profile["fwd_ret_5d"].iloc[i] if i + 5 < n else np.nan for i in idx]
    eff_sample = eff_sample.dropna(subset=["fwd_ret_5d"])

    print(f"=== {label} (FULLY CORRECTED construction) ===")
    print(f"Effective non-overlapping bets: {len(eff_sample)}")
    if len(eff_sample) < 5:
        print("Too few effective bets to test meaningfully.\n")
        return None

    res = block_bootstrap_mean(eff_sample["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material
    print(f"n={len(eff_sample)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}, REPLICATES={supported}\n")
    return eff_sample, res, supported


def main():
    print("Re-checking Hypothesis S's exact frozen construction on 2024 (out-of-sample validation block) "
          "under the corrected trading-day construction\n")
    run_on_block(date(2024, 1, 1), date(2024, 12, 31), "2024 validation block")
    print("Diagnostic bug-correction re-run of an already-logged trial. Not logged against the variant budget again.")


if __name__ == "__main__":
    main()
