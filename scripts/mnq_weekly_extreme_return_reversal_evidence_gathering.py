"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.400+)
-- Track B, pivoting deliberately away from the now well-mined "coiled
spring" magnitude-persistence chain (per the standing instruction to
favor a genuinely new base mechanism or directional construction) to a
genuinely fresh DIRECTIONAL (Question B) construction: completing the
multi-scale "extreme move reversal" family at the one timescale never
directly tested -- a full ISO calendar WEEK.

This family already spans two scales: the 5-minute magnitude z-score
(v19.1, MARGINAL -- real development-block reversal, fades in
validation) and the 3-day cumulative-return extreme (v22.128, MARGINAL
-- development significant, validation correctly-signed but power-
limited). This screen asks the identical question one scale coarser:
does an extreme WEEKLY return (not merely a week-over-week SIGN, v22.242,
NULL -- a magnitude-blind test) predict reversal or continuation in the
immediately following week? Genuinely distinct from v22.242's own plain
lag-1 sign-persistence test, which never conditioned on the size of the
prior week's own move.

Mechanism, both tested with equal seriousness: REVERSAL (an extreme
week reflects a genuine overreaction/exhaustion -- capitulation selling
or euphoric buying that mean-reverts once the week's own forcing flow
is exhausted, the same account already partially supported at the
3-day scale, v22.128) vs. CONTINUATION (an extreme week reflects a
genuine, still-unfolding regime shift that the market continues to
price in the following week).

Construction: reuses the already-verified ISO-week grouping pattern
from mnq_weekly_range_persistence_evidence_gathering.py (Mon-Sun
calendar weeks, degenerate short weeks with <2 trading days dropped);
weekly return = log(week's own last-day close) - log(week's own
first-day open); causally z-scored against a trailing 12-week rolling
std (shifted one week, no lookahead); top/bottom decile = extreme
week; forward target = the immediately following week's own return,
signed onto the extreme week's own direction (REVERSAL prediction =
negative sign, CONTINUATION = positive) -- both directions' own mean
return and hit-rate/probability reported per the v22.385 probability-
first framing.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1
entirely untouched.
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

Z_WINDOW_WEEKS = 12
BLOCK_SIZE = 3
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_weekly(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(day_open=("open", "first"), day_close=("close", "last"))
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    iso = daily.index.isocalendar()
    daily["week_key"] = iso["year"].astype(str) + "-W" + iso["week"].astype(str).str.zfill(2)

    wk = daily.groupby("week_key").agg(
        week_start=("day_open", lambda s: daily.loc[s.index, :].index.min()),
        week_open=("day_open", "first"),
        week_close=("day_close", "last"),
        n_days=("day_open", "size"),
    )
    wk = wk.sort_values("week_start")
    wk = wk[wk["n_days"] >= 2]  # drop degenerate short weeks (holidays)
    wk["week_ret"] = np.log(wk["week_close"]) - np.log(wk["week_open"])
    wk["trailing_std"] = wk["week_ret"].rolling(Z_WINDOW_WEEKS, min_periods=Z_WINDOW_WEEKS).std().shift(1)
    wk["z"] = wk["week_ret"] / wk["trailing_std"]
    wk["next_week_ret"] = wk["week_ret"].shift(-1)
    wk = wk.set_index("week_start")
    return wk.dropna(subset=["z", "next_week_ret"])


def build_extreme_events(wk: pd.DataFrame, block: pd.DataFrame) -> pd.DataFrame:
    lo = block["z"].quantile(0.10)
    hi = block["z"].quantile(0.90)
    ev = block[(block["z"] <= lo) | (block["z"] >= hi)].copy()
    ev["direction"] = np.sign(ev["week_ret"])
    ev["reversal_signed_ret"] = -ev["direction"] * ev["next_week_ret"]
    ev["continuation_signed_ret"] = ev["direction"] * ev["next_week_ret"]
    ev["reversal_match"] = (ev["reversal_signed_ret"] > 0).astype(float)
    return ev


def run_block(ev: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    n = len(ev)
    print(f"  n extreme weeks: {n}")
    if n < 15:
        print("  too few observations, skipping")
        return None
    prob_res = block_bootstrap_mean(ev["reversal_match"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, null_value=0.5)
    rev_ret = block_bootstrap_mean((ev["reversal_signed_ret"] * 10000).tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000)
    print(f"  P(reversal wins)={prob_res.point_estimate:.4f} (95% CI [{prob_res.ci_low:.4f}, {prob_res.ci_high:.4f}]), p={prob_res.p_value:.4f}")
    print(f"  mean reversal-signed next-week return={rev_ret.point_estimate:+.2f}bp, p={rev_ret.p_value:.4f}")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": rev_ret.point_estimate, "ret_p": rev_ret.p_value}


def run_year(wk_full: pd.DataFrame, year: int):
    yr = wk_full[[d.year == year for d in wk_full.index]]
    ev = build_extreme_events(wk_full, yr)
    if len(ev) < 6:
        print(f"  {year}: too few obs ({len(ev)}), skipping")
        return
    prob_res = block_bootstrap_mean(ev["reversal_match"].tolist(), block_size=2, n_bootstrap=2000, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: n={len(ev)} P(reversal)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building weekly extreme-return panel...")
    wk = build_weekly(rth)
    print(f"Total usable weeks: {len(wk):,}")

    dev = wk[(wk.index >= DEV_START) & (wk.index <= DEV_END)]
    val = wk[(wk.index >= VAL_START) & (wk.index <= VAL_END)]

    ev_dev = build_extreme_events(wk, dev)
    ev_val = build_extreme_events(wk, val)

    run_block(ev_dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ev_val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(wk, year)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Weekly extreme-return reversal -- completes the multi-scale extreme-move-reversal family")
    print("(5-min v19.1, 3-day v22.128, now weekly) at the coarsest tested resolution.")


if __name__ == "__main__":
    main()
