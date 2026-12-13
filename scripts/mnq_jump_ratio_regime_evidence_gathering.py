"""MNQ Jump-Ratio Regime -- Evidence Gathering (RESEARCH_RULES.md v22.416/417).

Track B, phase 3 of the v22.408 research-strategy revision: a genuinely fresh
market-STATE variable, tested as the primary object of study in its own
right, not layered onto an existing candidate. Distinct from every prior
state variable this program has tried (rolling range, swing-point density,
Roll/Corwin-Schultz implied spread, activity-clustering ratio (Fano factor
of volume), VPIN, correlation regime) -- this uses the standard
Barndorff-Nielsen & Shephard (2004, 2006) jump-vs-diffusion decomposition of
a day's own realized variance: how much of a session's own total variance
is attributable to a handful of large "jump" moves vs. ordinary continuous
diffusion. A "jump-dominated" day and a "pure-diffusion" day can carry
identical realized volatility yet reflect structurally different market
behavior -- a discrete information shock vs. ordinary noise trading.

Question A (magnitude): does today's own jump ratio predict TOMORROW's own
RTH range -- the same "coiled spring" target already used throughout this
program's own persistence-classifier family (v22.166/379/etc), for direct
comparability.

Question B (direction): conditioned on today's own jump ratio regime, does
today's own net RTH direction predict tomorrow's own net RTH direction --
JUMP-CONTINUES (a genuine information shock, still being priced in) vs.
JUMP-EXHAUSTS (a climactic move that reverses) tested with equal seriousness
against the DIFFUSION regime's own baseline.

Both metrics (hit-rate/probability AND mean-return) are reported for
Question B, per the v22.385 refined objective. Fully causal: today's own
jump ratio and direction use only bars up to and including today's own RTH
close; the target is strictly tomorrow's own session.

Budget-free Discovery-phase screen -- not logged against any variant
budget. MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, block_bootstrap_difference
from scripts.mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

DEV_START, DEV_END = date(2020, 1, 1), date(2022, 12, 31)
VAL_START, VAL_END = date(2023, 1, 1), date(2025, 12, 31)


def build_daily_jump_panel(rth: pd.DataFrame) -> pd.DataFrame:
    """Per-RTH-day: realized variance (RV), bipower variation (BV), jump
    ratio = max(0, RV-BV)/RV, the day's own net direction, and the day's
    own RTH range (for the forward magnitude target).
    """
    df = rth.copy()
    df["day"] = df.index.tz_convert("America/New_York").date
    df["log_ret"] = np.log(df["close"]).diff()
    # first bar of each day has no valid intraday return -- drop it per-day, not globally
    df.loc[df["day"] != df["day"].shift(1), "log_ret"] = np.nan

    rows = []
    for day, g in df.groupby("day", sort=True):
        r = g["log_ret"].dropna().to_numpy()
        if len(r) < 30:
            continue
        rv = float(np.sum(r ** 2))
        bv = float((np.pi / 2.0) * np.sum(np.abs(r[1:]) * np.abs(r[:-1])))
        jump_component = max(0.0, rv - bv)
        jump_ratio = jump_component / rv if rv > 0 else np.nan
        day_open = float(g["open"].iloc[0])
        day_close = float(g["close"].iloc[-1])
        day_high = float(g["high"].max())
        day_low = float(g["low"].min())
        rows.append({
            "day": day, "rv": rv, "bv": bv, "jump_ratio": jump_ratio,
            "net_return": np.log(day_close / day_open),
            "direction": 1 if day_close > day_open else (-1 if day_close < day_open else 0),
            "rth_range": day_high - day_low,
        })
    daily = pd.DataFrame(rows).sort_values("day").reset_index(drop=True)
    daily["fwd_range"] = daily["rth_range"].shift(-1)
    daily["fwd_direction"] = daily["direction"].shift(-1)
    daily["fwd_net_return"] = daily["net_return"].shift(-1)
    return daily.dropna(subset=["jump_ratio", "fwd_range", "fwd_direction"]).reset_index(drop=True)


def block(daily: pd.DataFrame, start: date, end: date) -> pd.DataFrame:
    d = daily[(daily["day"] >= start) & (daily["day"] <= end)].copy()
    d["tercile"] = pd.qcut(d["jump_ratio"], 3, labels=["LOW", "MID", "HIGH"])
    return d


def question_a(dev: pd.DataFrame, val: pd.DataFrame):
    print(f"\n{'='*74}\nQUESTION A (magnitude): jump ratio -> tomorrow's RTH range\n{'='*74}")
    results = {}
    for label, d in [("dev", dev), ("validation", val)]:
        lo = d[d["tercile"] == "LOW"]["fwd_range"]
        hi = d[d["tercile"] == "HIGH"]["fwd_range"]
        res = block_bootstrap_difference(hi.to_numpy(), lo.to_numpy(), block_size_a=5, block_size_b=5)
        diff, p = res.point_estimate, res.p_value
        print(f"  {label}: n_lo={len(lo)} n_hi={len(hi)}  mean_lo={lo.mean():.2f}  mean_hi={hi.mean():.2f}  "
              f"diff(hi-lo)={diff:+.2f}  p={p:.4f}")
        results[label] = (diff, p, len(lo), len(hi))
    return results


def question_b(dev: pd.DataFrame, val: pd.DataFrame):
    print(f"\n{'='*74}\nQUESTION B (direction): jump-regime x today's direction -> tomorrow's direction\n{'='*74}")
    results = {}
    for label, d in [("dev", dev), ("validation", val)]:
        for regime in ["HIGH", "LOW"]:
            sub = d[d["tercile"] == regime]
            match = (sub["fwd_direction"] == sub["direction"]).astype(float).to_numpy()
            res_prob = block_bootstrap_mean(match, block_size=5, null_value=0.5)
            prob, p_prob = res_prob.point_estimate, res_prob.p_value
            signed_fwd = (sub["fwd_net_return"] * sub["direction"]).to_numpy()
            res_mean = block_bootstrap_mean(signed_fwd, block_size=5, null_value=0.0)
            mean_signed, p_mean = res_mean.point_estimate, res_mean.p_value
            print(f"  {label} / {regime}-jump (n={len(sub)}): P(continuation)={prob:.3f} (p={p_prob:.4f})   "
                  f"mean signed fwd return={mean_signed:+.6f} (p={p_mean:.4f})")
            results[(label, regime)] = (prob, p_prob, mean_signed, p_mean, len(sub))
    return results


def year_by_year_magnitude(daily: pd.DataFrame):
    print(f"\n{'='*74}\nYEAR-BY-YEAR (Question A: jump ratio -> tomorrow's RTH range, full sample)\n{'='*74}")
    for year in range(2020, 2026):
        d = daily[daily["day"].apply(lambda x: x.year) == year].copy()
        if len(d) < 60:
            continue
        try:
            d["tercile"] = pd.qcut(d["jump_ratio"].rank(method="first"), 3, labels=["LOW", "MID", "HIGH"])
        except ValueError:
            print(f"  {year}: skipped -- degenerate jump_ratio distribution")
            continue
        lo = d[d["tercile"] == "LOW"]["fwd_range"]
        hi = d[d["tercile"] == "HIGH"]["fwd_range"]
        if len(lo) < 10 or len(hi) < 10:
            continue
        res = block_bootstrap_difference(hi.to_numpy(), lo.to_numpy(), block_size_a=5, block_size_b=5)
        diff, p = res.point_estimate, res.p_value
        sig = "SIG" if p < 0.05 else "ns"
        print(f"  {year}: n_lo={len(lo)} n_hi={len(hi)}  diff={diff:+.2f}  p={p:.4f}  [{sig}]")


def year_by_year_direction(daily: pd.DataFrame, regime: str):
    print(f"\n{'='*74}\nYEAR-BY-YEAR (Question B: {regime}-jump mean signed forward return, full sample)\n{'='*74}")
    for year in range(2020, 2026):
        d = daily[daily["day"].apply(lambda x: x.year) == year].copy()
        if len(d) < 60:
            continue
        try:
            d["tercile"] = pd.qcut(d["jump_ratio"].rank(method="first"), 3, labels=["LOW", "MID", "HIGH"])
        except ValueError:
            print(f"  {year}: skipped -- degenerate jump_ratio distribution")
            continue
        sub = d[d["tercile"] == regime]
        if len(sub) < 15:
            print(f"  {year}: n={len(sub)} too few, skipped")
            continue
        signed_fwd = (sub["fwd_net_return"] * sub["direction"]).to_numpy()
        res = block_bootstrap_mean(signed_fwd, block_size=5, null_value=0.0)
        sig = "SIG" if res.p_value < 0.05 else "ns"
        print(f"  {year}: n={len(sub)}  mean signed fwd return={res.point_estimate:+.6f}  p={res.p_value:.4f}  [{sig}]")


def _self_test():
    """Boundary case: a session with one enormous return surrounded by tiny
    ones should show a HIGH jump ratio; a session with uniform small returns
    should show jump_ratio close to 0.
    """
    rng = np.random.default_rng(0)
    small = rng.normal(0, 0.0005, 60)
    rv_diff = float(np.sum(small ** 2))
    bv_diff = float((np.pi / 2.0) * np.sum(np.abs(small[1:]) * np.abs(small[:-1])))
    jr_diff = max(0.0, rv_diff - bv_diff) / rv_diff
    assert jr_diff < 0.35, f"diffusion-only series should show a low jump ratio, got {jr_diff}"

    jumpy = small.copy()
    jumpy[30] = 0.03  # one enormous 3% jump amid tiny noise
    rv_jump = float(np.sum(jumpy ** 2))
    bv_jump = float((np.pi / 2.0) * np.sum(np.abs(jumpy[1:]) * np.abs(jumpy[:-1])))
    jr_jump = max(0.0, rv_jump - bv_jump) / rv_jump
    assert jr_jump > 0.85, f"a single dominant jump should push the ratio near 1, got {jr_jump}"
    assert jr_jump > jr_diff, "jump-dominated series must show a strictly higher ratio than diffusion-only"
    print(f"Self-test passed: diffusion-only jump_ratio={jr_diff:.3f}, single-jump-dominated jump_ratio={jr_jump:.3f}")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {DEV_START} -> {VAL_END} ...")
    minute = load_continuous_front_month(start=DEV_START, end=VAL_END)
    rth = to_rth(minute)
    daily = build_daily_jump_panel(rth)
    print(f"Daily observations with a valid forward day: {len(daily)}")

    dev = block(daily, DEV_START, DEV_END)
    val = block(daily, VAL_START, VAL_END)
    print(f"dev n={len(dev)}  validation n={len(val)}")

    qa = question_a(dev, val)
    qb = question_b(dev, val)
    year_by_year_magnitude(daily)
    year_by_year_direction(daily, "HIGH")


if __name__ == "__main__":
    main()
