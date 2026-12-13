"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.393+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

A genuinely fresh XAU/USD screen, built and parameterized entirely fresh
(no assumption the MNQ result transfers, Part I Sec 2/22): the simplest
possible daily-resolution construction never yet tested on gold --
yesterday's own NY-session return predicting today's own NY-session
return (a plain lag-1 daily autocorrelation). Distinct from the already
-tested week-over-week return persistence screen (v22.243, NULL, weekly
not daily resolution) and mirrors MNQ's own already-tested daily lag-1
screen (v22.364, MARGINAL) as an independent cross-instrument test, not
an assumption of transfer.

Uses ONLY the already-established, causally-uncomplicated NY-session
infrastructure (`build_ny_session`) -- no tokyo/london same-date pairing
of any kind, so the v22.373 causal-safety concern does not apply here.

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): CONTINUATION (a genuine, still-unfolding directional shift)
vs. REVERSAL (yesterday's own move overextends and mean-reverts) --
direction not assumed in advance.

Construction: NY-session-only. yesterday_direction = sign of the prior
NY trading day's own full-session (open-to-close) return; target = sign
of today's own NY full-session return. Primary output: P(today's
direction matches yesterday's direction) tested against a null of 0.5
via block-bootstrap on the binary match indicator.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025. `XAUUSD_ARLB1` remains ARTIFACT (v22.373)
and is not touched or resurrected by this genuinely new, independent
screen.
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

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(ny: pd.DataFrame) -> pd.DataFrame:
    grp = ny.groupby("trade_date")
    daily = grp.agg(ny_open=("open", "first"), ny_close=("close", "last"))
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["ny_ret"] = np.log(daily["ny_close"] / daily["ny_open"])
    daily = daily[daily["ny_ret"] != 0]

    daily["prior_direction"] = np.sign(daily["ny_ret"]).shift(1)
    daily["match"] = (np.sign(daily["ny_ret"]) == daily["prior_direction"]).astype(int)
    return daily.dropna(subset=["prior_direction"])


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    print(f"  n days: {len(block):,}")
    if len(block) < 15:
        print("  too few obs, skipping")
        return

    res = block_bootstrap_mean(block["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (block["ny_ret"] * block["prior_direction"]).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  P(continues prior day's direction)={res.point_estimate:.3f} "
          f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
    print(f"  mean signed return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: P(daily lag-1 continuation)\n{'=' * 90}")
    for year in years:
        sub = daily[(daily.index >= pd.Timestamp(f"{year}-01-01")) & (daily.index <= pd.Timestamp(f"{year}-12-31"))]
        if len(sub) < 30:
            print(f"  {year}: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(sub)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute corpus (2019-2026)...")
    full = load_range("2019-01-01", "2026-08-31")
    ny = build_ny_session(full)

    print("Building daily panel with lag-1 direction...")
    daily = build_daily(ny)
    print(f"Total usable trading days: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_year_check(daily, [2020, 2021, 2022, 2023, 2024, 2025])

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Primary output: conditional directional probability (P(continuation) vs. 50%), effect size,")
    print("year-by-year stability, and dev/validation OOS result -- per the v22.385 refined objective.")


if __name__ == "__main__":
    main()
