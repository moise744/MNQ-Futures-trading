"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.138+) --
a genuinely fresh, independently-motivated cross-asset mechanism never
tested in this program: does a multi-day EQUITY MARKET extreme decline
(S&P 500, already-owned data, `data/external_macro/sp500_daily_full_
history.csv`, full 1970-2026 coverage) predict a forward move in
XAU/USD via a "flight to safety" account -- genuinely distinct from
every prior XAU/USD construction, including the already-tested (and
NULL) multi-day extreme-move-IN-GOLD-ITSELF construction (v22.130) and
the already-tested MNQ-vs-SPX relative-strength screen (v22.44, which
tested MNQ's own forward return, not gold's).

This candidate is being tested on its OWN independent merit ONLY, per
the owner's own explicit standing instruction (2026-09-06): it is NOT
being chosen because it might fill any specific historical losing
month of `MNQ_CAA1`/`XAUUSD_ARLB1`/the multi-day high-volume candidate
-- no reference to those candidates' own monthly P&L was made in
choosing or designing this construction. Portfolio-fit, if any, is
strictly a SECOND, separate question to be asked only after this
candidate clears the ordinary two-gate/cost/MAE-MFE/robustness bar on
its own.

Mechanism, named loser (Part II Sec II.6): SAFE-HAVEN account -- a
sharp, multi-day equity selloff triggers institutional and retail
flight to gold as a store of value, a genuine, well-documented
cross-asset flow (distinct from any REVERSAL account for gold's own
price, since this only concerns equity stress, not gold's own recent
behavior). A CORRELATED-LIQUIDATION account is equally plausible and
tested with equal seriousness: severe equity drawdowns can trigger
margin calls and forced liquidation across ALL held assets, including
gold, producing a DECLINE in gold alongside equities rather than a
safe-haven rally (documented in some historical crises, e.g. March
2020's own initial "sell everything" phase).

Construction: causal trailing 3-day SPX cumulative return, z-scored
against a trailing 60-day rolling distribution of the same 3-day-sum
series (identical methodology to the already-validated MNQ multi-day
construction, reused for methodological consistency, not because it
worked there); bottom decile (extreme SPX decline) defines the event;
forward 3-day and 5-day XAU/USD return (NY-session daily closes)
following the SPX event, unsigned (tested directly as "does gold rise"
here, not signed onto any gold-side variable).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

SPX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "sp500_daily_full_history.csv"
WINDOW_DAYS = 3
ZSCORE_TRAILING_DAYS = 60
EXTREME_DECILE = 0.10
FORWARD_HORIZONS_DAYS = [3, 5]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def load_spx_zscore() -> pd.Series:
    df = pd.read_csv(SPX_PATH, parse_dates=["date"])
    close = df.set_index("date")["close"].dropna().sort_index()
    log_ret = np.log(close).diff()
    window_sum = log_ret.rolling(WINDOW_DAYS).sum()
    trailing_mean = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).mean()
    trailing_std = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).std()
    z = (window_sum - trailing_mean) / trailing_std
    # Conservative 1-day lag: SPX's own full-day return z-score is only safely known-and-usable
    # the FOLLOWING day (avoiding same-day lookahead into gold's own still-open NY session).
    return z.shift(1)


def build_xau_daily_close(ny: pd.DataFrame) -> pd.Series:
    closes = ny.groupby("trade_date")["close"].last()
    closes.index = pd.to_datetime(closes.index)
    return closes.sort_index()


def run_block(xau_close: pd.Series, spx_z: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    idx = xau_close.index
    spx_aligned = spx_z.reindex(idx, method="ffill")
    block_mask = (idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end))

    valid = spx_aligned.loc[block_mask].dropna()
    thresh = valid.quantile(EXTREME_DECILE)
    events = valid[valid <= thresh]
    print(f"  n extreme SPX-decline events: {len(events):,} (z <= {thresh:.2f})")

    log_xau = np.log(xau_close)
    for h in FORWARD_HORIZONS_DAYS:
        fwd = log_xau.shift(-h) - log_xau
        sub_fwd = fwd.reindex(events.index).dropna()
        res = block_bootstrap_mean(sub_fwd.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "SAFE-HAVEN (gold rises)" if res.point_estimate > 0 else "CORRELATED-LIQUIDATION (gold falls too)"
        print(f"    horizon={h}d: n={len(sub_fwd):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    xau_close = build_xau_daily_close(ny)
    spx_z = load_spx_zscore()

    run_block(xau_close, spx_z, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(xau_close, spx_z, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the SPX-extreme-decline safe-haven-flow account on XAU/USD, on its own independent")
    print("merit -- portfolio-fit with existing candidates is explicitly NOT considered at this stage.")


if __name__ == "__main__":
    main()
