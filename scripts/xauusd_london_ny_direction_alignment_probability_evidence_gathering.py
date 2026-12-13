"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.392+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

First XAU/USD screen since the v22.373 critical lookahead-bug discovery
(`XAUUSD_ARLB1`, now ARTIFACT) -- built and parameterized entirely
fresh, no assumption any MNQ result transfers (Part I Sec 2/22). A
genuinely fresh session-alignment construction: does the LONDON
session's own net direction predict the immediately-following NEW YORK
session's own net direction, on the SAME UTC calendar date? Distinct
from every already-tested London/NY construction: the already-NULL
London-range/NY-breakout screen (v22.70, tests a LEVEL BREAK of London's
own range, not a plain directional alignment) and the ARTIFACT'd Asian
-range/London-breakout mechanism (v22.373, an entirely different session
pair with the confirmed same-date tokyo+london lookahead defect).

**Causal-safety note, explicitly checked before running (per the
standing rule established at v22.373-374)**: this construction combines
`london` and `new_york` labels on the SAME utc_date, the same shape that
proved defective for tokyo+london -- but `session_label()`'s own
"NY wins overlap" convention only reassigns the LONDON/NY *overlap*
window to NY; it does not truncate London's own non-overlapping hours
into a residual fragment that occurs AFTER new_york the way it does for
tokyo (whose own local-hour definition straddles the UTC date boundary).
London's own non-overlap window (UTC ~08:00-13:00) and new_york's own
window (UTC ~13:00-22:00) remain in genuine chronological order on the
same UTC date -- verified directly below via a timestamp-ordering check
before trusting any result, per the v22.373 lesson that a causality
claim itself requires empirical verification, not reasoning alone.

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): CONTINUATION (genuine directional pressure established
during London's own deep-liquidity session carries into NY) vs.
EXHAUSTION/REVERSAL (London's own move is fully priced in by the time
NY's own deeper, US-domestic-driven liquidity arrives, and NY corrects
it) -- direction not assumed in advance.

Construction: london_direction = sign of the log return from the first
to the last `london`-labeled bar on a given utc_date; target = sign of
the log return from the first to the last `new_york`-labeled bar on the
SAME utc_date. Primary output: P(NY direction matches London direction)
tested against a null of 0.5 via block-bootstrap on the binary match
indicator.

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
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def verify_causal_ordering(full: pd.DataFrame) -> None:
    """Direct timestamp-ordering check, per the v22.373 standing lesson:
    verify london(D)'s own LAST bar timestamp precedes new_york(D)'s own
    FIRST bar timestamp, for every UTC date, before trusting this
    construction."""
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date
    london = full[full["session"] == "london"]
    ny = full[full["session"] == "new_york"]

    london_last = london.groupby("utc_date")["timestamp"].max()
    ny_first = ny.groupby("utc_date")["timestamp"].min()
    merged = pd.DataFrame({"london_last": london_last, "ny_first": ny_first}).dropna()
    violations = (merged["london_last"] >= merged["ny_first"]).sum()
    print(f"  Causal-ordering check: {len(merged):,} dates checked, {violations} violations "
          f"(london's own last bar AFTER ny's own first bar) -- {'PASS' if violations == 0 else 'FAIL'}")
    if violations > 0:
        raise RuntimeError("Causal-ordering check FAILED -- construction is not safe, aborting per v22.373 discipline")


def build_daily(full: pd.DataFrame) -> pd.DataFrame:
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date

    london = full[full["session"] == "london"]
    ny = full[full["session"] == "new_york"]

    london_daily = london.groupby("utc_date").agg(london_open=("open", "first"), london_close=("close", "last"))
    ny_daily = ny.groupby("utc_date").agg(ny_open=("open", "first"), ny_close=("close", "last"))

    daily = london_daily.join(ny_daily, how="inner")
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()

    daily["london_ret"] = np.log(daily["london_close"] / daily["london_open"])
    daily["ny_ret"] = np.log(daily["ny_close"] / daily["ny_open"])
    daily = daily[(daily["london_ret"] != 0) & (daily["ny_ret"] != 0)]
    daily["match"] = (np.sign(daily["ny_ret"]) == np.sign(daily["london_ret"])).astype(int)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    print(f"  n days: {len(block):,}")
    if len(block) < 15:
        print("  too few obs, skipping")
        return

    res = block_bootstrap_mean(block["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (block["ny_ret"] * np.sign(block["london_ret"])).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  P(NY continues London direction)={res.point_estimate:.3f} "
          f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
    print(f"  mean signed NY return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: P(London/NY direction continuation)\n{'=' * 90}")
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

    print("Verifying causal ordering of London -> NY on the same UTC date (v22.373 discipline)...")
    verify_causal_ordering(full)

    print("Building daily panel with London/NY direction alignment...")
    daily = build_daily(full)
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
