"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.391+)
-- Track B, continuing under the owner's own refined objective (v22.385):
primary output is CONDITIONAL DIRECTIONAL PROBABILITY, effect size, year
-by-year stability, and dev/validation OOS result -- NOT a trading
strategy. No thresholds/entries/stops/filters engineered.

A genuinely fresh session-TRANSITION construction, mirroring the
overnight-gap alignment logic but at an INTRADAY scale: does the
direction of the last 15 minutes BEFORE MNQ's own lowest-volume midday
lull (11:45-12:00 ET, immediately preceding the already-established
"lunch doldrums" window, v22.125-126) predict the direction of the first
15 minutes AFTER the lull (13:15-13:30 ET)? A genuinely novel session
-transition pairing, distinct from the overnight close-to-open gap
(v22.26 family) and from the midday-lull BREAKOUT construction itself
(v22.125-126, MARGINAL/cost-rejected, which tests a breakout of the
lull's own range, not alignment across it).

Mechanism, both tested with equal seriousness (Part II Sec II.6, name
the loser): CONTINUATION (genuine directional pressure survives the
low-liquidity midday gap, reasserting once volume returns) vs.
EXHAUSTION/REVERSAL (the pre-lull move reflects thin-liquidity noise
that reverses once the more liquid afternoon session re-establishes fair
value) -- direction not assumed in advance.

Construction: RTH-only, pure OHLC. pre_lull_direction = sign of the log
return from 11:45 ET to 12:00 ET; post_lull_direction (target) = sign of
the log return from 13:15 ET to 13:30 ET. Primary output: P(post-lull
direction matches pre-lull direction) tested against a null of 0.5 via
block-bootstrap on the binary match indicator.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched -- a genuinely NEW
base mechanism.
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

PRE_START, PRE_END = "11:45", "12:00"
POST_START, POST_END = "13:15", "13:30"
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rows = []
    for date, grp in rth.groupby("trade_date"):
        times = grp.index.time
        pre = grp[(times >= pd.Timestamp(PRE_START).time()) & (times < pd.Timestamp(PRE_END).time())]
        post = grp[(times >= pd.Timestamp(POST_START).time()) & (times < pd.Timestamp(POST_END).time())]
        if len(pre) < 10 or len(post) < 10:
            continue
        pre_ret = np.log(pre["close"].iloc[-1] / pre["open"].iloc[0])
        post_ret = np.log(post["close"].iloc[-1] / post["open"].iloc[0])
        if pre_ret == 0 or post_ret == 0:
            continue
        rows.append({
            "trade_date": pd.Timestamp(date), "pre_direction": np.sign(pre_ret),
            "post_ret": post_ret, "match": 1 if np.sign(post_ret) == np.sign(pre_ret) else 0,
        })
    return pd.DataFrame(rows).set_index("trade_date").sort_index()


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    print(f"  n days: {len(block):,}")
    if len(block) < 15:
        print("  too few obs, skipping")
        return

    res = block_bootstrap_mean(block["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (block["post_ret"] * block["pre_direction"]).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=5, n_bootstrap=3000, seed=0, null_value=0.0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  P(post-lull continues pre-lull direction)={res.point_estimate:.3f} "
          f"[CI {res.ci_low:.3f},{res.ci_high:.3f}], p(vs 0.5)={res.p_value:.4f} [{sig}]")
    print(f"  mean signed post-lull return={ret_res.point_estimate:+.6f}, p={ret_res.p_value:.4f}")


def run_year_check(daily: pd.DataFrame, years: list[int]):
    print(f"\n{'=' * 90}\nYear-by-year: P(pre-lull/post-lull continuation)\n{'=' * 90}")
    for year in years:
        sub = daily[(daily.index >= pd.Timestamp(f"{year}-01-01")) & (daily.index <= pd.Timestamp(f"{year}-12-31"))]
        if len(sub) < 30:
            print(f"  {year}: too few obs, skipping")
            continue
        res = block_bootstrap_mean(sub["match"].tolist(), block_size=5, n_bootstrap=3000, seed=0, null_value=0.5)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {year}: n={len(sub)}, P(continuation)={res.point_estimate:.3f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily panel with pre-lull/post-lull direction alignment...")
    daily = build_daily(rth)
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
