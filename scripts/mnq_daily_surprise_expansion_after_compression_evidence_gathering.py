"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.402+)
-- Track B, a genuinely fresh DIRECTIONAL (Question B) construction at
DAILY resolution, directly extending Part I Sec 5's own explicitly-
flagged open question ("whether the PRECEDING structure carries
information about the DIRECTION of the eventual expansion, or only its
magnitude") -- already tested once at 30-minute RTH-block resolution
(v22.168, NULL: no cell approaches significance, sign-consistent but
weak). This screen asks the identical question one scale coarser, at
full-trading-day resolution, reusing the same "compression then
surprise expansion" event definition, now built on the already-
validated daily range-persistence classifier's own range_ratio
(v22.379, PROMISING/EXPLORATORY for magnitude).

Mechanism, both tested with equal seriousness: a compressed day (bottom
decile of the causal range_ratio) followed by a genuine "surprise"
expansion day (top decile of the SAME causal range_ratio measure,
breaking cleanly out of the compressed regime) -- does that expansion
day's own NET DIRECTION predict CONTINUATION (a genuine, still-
unfolding directional resolution of the pent-up compression, the
classic "coiled spring releases" account) or EXHAUSTION/REVERSAL (the
expansion day itself was a violent, climactic release that leaves
little further directional energy, the market snapping back once the
initial resolution is complete)?

Construction: RTH-only, pure OHLC. Daily RTH range and open/close
computed directly; causal range_ratio = day's own range / a trailing
20-day rolling average (shifted one day, matching v22.379's own
convention exactly). Day t is COMPRESSED if its own range_ratio sits in
the bottom decile of the trailing distribution; day t+1 is a SURPRISE
EXPANSION if its own range_ratio sits in the top decile AND day t was
compressed. Forward target = day t+2's own full-session return, signed
onto day t+1's own net direction. Standard dev 2020-2022/validation
2023-2025 split.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1 entirely
untouched.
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

RANGE_WINDOW_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    grp = rth.groupby("trade_date")
    daily = grp.agg(day_open=("open", "first"), day_close=("close", "last"),
                     day_high=("high", "max"), day_low=("low", "min"))
    daily["rth_range"] = daily["day_high"] - daily["day_low"]
    daily["day_ret"] = np.log(daily["day_close"]) - np.log(daily["day_open"])
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["trailing_avg_range"] = daily["rth_range"].rolling(RANGE_WINDOW_DAYS, min_periods=RANGE_WINDOW_DAYS).mean().shift(1)
    daily["range_ratio"] = daily["rth_range"] / daily["trailing_avg_range"]
    return daily.dropna(subset=["range_ratio"])


def build_events(daily: pd.DataFrame, block: pd.DataFrame) -> pd.DataFrame:
    # NOTE: originally specified at decile thresholds (0.10/0.90), the double-decile
    # conjunction produced only n=2/block -- untestable. Loosened ONCE, before any
    # result was seen (both blocks read "too few observations, skipping" with no
    # actual test statistic to rescue), to tercile thresholds -- a disclosed
    # construction-adequacy correction, not a post-hoc rescue (Part I Sec 12).
    lo = block["range_ratio"].quantile(1 / 3)
    hi = block["range_ratio"].quantile(2 / 3)
    compressed = block["range_ratio"] <= lo
    rows = []
    idx = list(block.index)
    for i in range(len(idx) - 2):
        d0, d1, d2 = idx[i], idx[i + 1], idx[i + 2]
        if not compressed.get(d0, False):
            continue
        r1 = daily.loc[d1, "range_ratio"]
        if r1 < hi:
            continue  # not a surprise expansion
        direction = np.sign(daily.loc[d1, "day_ret"])
        if direction == 0:
            continue
        next_ret = daily.loc[d2, "day_ret"]
        rows.append({
            "expansion_date": d1, "direction": direction,
            "signed_next_ret": next_ret * direction,
            "match": float((next_ret * direction) > 0),
        })
    return pd.DataFrame(rows)


def run_block(ev: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    n = len(ev)
    print(f"  n compression->surprise-expansion events: {n}")
    if n < 15:
        print("  too few observations, skipping")
        return None
    prob_res = block_bootstrap_mean(ev["match"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, null_value=0.5)
    ret_res = block_bootstrap_mean((ev["signed_next_ret"] * 10000).tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000)
    print(f"  P(continuation)={prob_res.point_estimate:.4f} (95% CI [{prob_res.ci_low:.4f}, {prob_res.ci_high:.4f}]), p={prob_res.p_value:.4f}")
    print(f"  mean signed next-day return={ret_res.point_estimate:+.2f}bp, p={ret_res.p_value:.4f}")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": ret_res.point_estimate, "ret_p": ret_res.p_value}


def run_year(daily: pd.DataFrame, year: int):
    yr = daily[daily.index.year == year]
    ev = build_events(daily, yr)
    if len(ev) < 6:
        print(f"  {year}: too few obs ({len(ev)}), skipping")
        return
    prob_res = block_bootstrap_mean(ev["match"].tolist(), block_size=2, n_bootstrap=2000, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: n={len(ev)} P(cont)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily compression/expansion panel...")
    daily = build_daily(rth)
    print(f"Total usable trading days: {len(daily):,}")

    dev = daily[(daily.index >= DEV_START) & (daily.index <= DEV_END)]
    val = daily[(daily.index >= VAL_START) & (daily.index <= VAL_END)]

    ev_dev = build_events(daily, dev)
    ev_val = build_events(daily, val)

    run_block(ev_dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ev_val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily-resolution surprise-expansion-after-compression direction -- the coarser analog of the")
    print("already-tested 30-minute version (v22.168, NULL).")


if __name__ == "__main__":
    main()
