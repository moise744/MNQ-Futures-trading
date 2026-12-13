"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.139+) --
a genuinely fresh, independently-motivated cross-asset mechanism never
tested in this program: does a multi-day EXTREME MOVE IN GOLD (a sharp
flight-to-safety rally, or an unusual sharp decline) predict MNQ's own
forward return -- the mirror direction of the just-tested (and MARGINAL/
weak) SPX-drawdown-to-gold screen (v22.139), here testing gold-to-MNQ
instead. Genuinely distinct from the MNQ-vs-QQQE breadth screen
(v22.112, internal NDX concentration) and the MNQ-vs-SPX relative-
strength screen (v22.44, both NULL, neither involved gold).

This candidate is being tested on its OWN independent merit ONLY, per
the owner's own explicit standing instruction (2026-09-06) against
portfolio-level overfitting -- it is NOT being chosen because it might
fill any specific historical losing month of any existing candidate.
Portfolio-fit, if any, is a strictly separate, second question to be
asked only after this candidate clears the ordinary two-gate/cost/
MAE-MFE/robustness bar on its own.

Mechanism, named loser (Part II Sec II.6): a sharp gold rally
(a genuine flight-to-safety signal, if the account tested in v22.139 is
correct) may be an early, cross-asset-confirming warning sign of
building risk-off sentiment that has not yet fully priced into equities
-- predicting MNQ WEAKNESS shortly after (a RISK-OFF-CONTAGION account).
Alternatively, gold's own extreme moves may carry no genuine forward
information for equities at all (a NO-RELATIONSHIP account, given the
already-weak, year-concentrated result found testing the mirror
direction). Both tested with equal seriousness.

Construction: causal trailing 3-day XAU/USD cumulative return
(NY-session daily closes), z-scored against a trailing 60-day rolling
distribution (identical methodology to the already-tested multi-day
constructions, reused for consistency); top decile (extreme GOLD RALLY,
the specific "flight to safety" signal) and bottom decile (extreme gold
decline) tested SEPARATELY, not pooled -- since the risk-off-contagion
account only predicts a specific sign following a gold RALLY, pooling
would blur a directional prediction with a magnitude-only one. Forward
3-day and 5-day MNQ return following each.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes as build_mnq_daily_closes
from mnq_multiday_extreme_move_reversal_evidence_gathering import EXTREME_DECILE, WINDOW_DAYS, ZSCORE_TRAILING_DAYS
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

FORWARD_HORIZONS_DAYS = [3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_xau_zscore(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    closes = closes.sort_index()
    log_ret = np.log(closes).diff()
    window_sum = log_ret.rolling(WINDOW_DAYS).sum()
    trailing_mean = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).mean()
    trailing_std = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).std()
    return ((window_sum - trailing_mean) / trailing_std).shift(1)  # 1-day conservative lag


def run_block(mnq_close: pd.Series, xau_z: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    idx = mnq_close.index
    xau_aligned = xau_z.reindex(idx, method="ffill")
    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))
    valid = xau_aligned.loc[block_mask].dropna()

    hi_thresh = valid.quantile(1 - EXTREME_DECILE)
    lo_thresh = valid.quantile(EXTREME_DECILE)
    rally_events = valid[valid >= hi_thresh]
    decline_events = valid[valid <= lo_thresh]

    log_mnq = np.log(mnq_close)
    for name, events in [("GOLD RALLY (risk-off-contagion predicts MNQ weakness)", rally_events),
                          ("GOLD DECLINE", decline_events)]:
        print(f"  --- {name}: n={len(events):,} ---")
        for h in FORWARD_HORIZONS_DAYS:
            fwd = log_mnq.shift(-h) - log_mnq
            sub_fwd = fwd.reindex(events.index).dropna()
            res = block_bootstrap_mean(sub_fwd.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "MNQ UP" if res.point_estimate > 0 else "MNQ DOWN"
            print(f"    horizon={h}d: n={len(sub_fwd):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ and XAU/USD corpora...")
    mnq_full = load_continuous_front_month(roll_adjust=True)
    mnq_rth = to_rth(mnq_full)
    mnq_close = build_mnq_daily_closes(mnq_rth)

    xau_full = load_range("2020-01-01", "2025-12-31")
    xau_ny = build_ny_session(xau_full)
    xau_z = build_xau_zscore(xau_ny)

    run_block(mnq_close, xau_z, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(mnq_close, xau_z, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests the mirror direction of v22.139 (SPX-drawdown->gold): does an extreme GOLD move predict")
    print("MNQ's own forward return, on independent merit -- portfolio-fit not considered at this stage.")


if __name__ == "__main__":
    main()
