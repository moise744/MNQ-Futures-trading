"""OHLC-Based Technical Edge Discovery Program -- freeze-and-confirm pass
(Part I Sec 9) on the ONE feature that cleared the full 4-method
consistency bar in the Phase G ML discovery screen
(MNQ_OHLC_PHASEG_ML_DISCOVERY_EVIDENCE_GATHERING.md): distance from the
current close to the prior trading day's own high, continuously
measured, causally vol-normalized.

FROZEN, PRE-REGISTERED BEFORE ANY RESULT IN THIS SCRIPT WAS SEEN:

1. Construction is copied EXACTLY from the ML script's own
   `dist_to_pdh` definition -- (close - prior_day_high) / close /
   (causal 5-min-return vol estimate + 1e-9) -- not re-derived or
   "cleaned up," per Part I Sec 9's own no-modification-after-freezing
   rule. Changing the definition now would test a different, new
   candidate, not confirm this one.
2. Primary horizon: 10 minutes, matching the ML pass's own label
   exactly (the horizon the SFI/MDA/PCA signal was actually found at).
   Secondary horizons 5 and 15 minutes, this program's own standing
   multi-horizon convention, decided here in advance, not chosen after
   seeing which horizon looks best.
3. Test: block-bootstrap CORRELATION between dist_to_pdh and the
   forward log return (a simple, interpretable, manually-specified test
   -- not another black-box model -- Part II Sec II.14's own
   "simplify whenever simplification does not cost validated quality"
   applies directly: if the same signal the ML pass found is real, a
   plain correlation should detect it too). No sign is assumed in
   advance -- the ML pass's own SFI/MDA measures show PREDICTIVE POWER,
   not which direction the relationship runs.
4. Same dev 2020-2022 / validation 2023-2025 split used throughout this
   entire program.
5. GIVEN THIS IS THE STRONGEST LEAD OF THE SESSION, a year-by-year
   replication check is run REGARDLESS of whether this passes both
   gates -- a deliberate, disclosed exception to the normal
   "only-replicate-gate-passers" rule, decided here before any result is
   seen, precisely because this session's own recurring lesson is that
   even gate-passing 2-block results have repeatedly turned out to be
   concentrated in a single year.
6. Disclosure: the 2023-2025 validation block's own AGGREGATE 13-feature
   model AUC (0.5113) was already computed once in the Phase G ML
   script. This specific SINGLE-FEATURE dist_to_pdh correlation on that
   block was never previously computed -- this is a genuinely first
   look at this specific relationship in the validation block, not a
   second look at an already-seen result.

Budget-free Discovery-phase / freeze-and-confirm work (RESEARCH_RULES.md Part II
Sec II.12) -- still NOT a formally pre-registered hypothesis in the
variant-budget sense (Part II Sec II.13); if this survives, formal
pre-registration and the owner's own confirmation before spending
MNQ-OHLC budget would be the next, separate step.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

RTH_START, RTH_END = "09:30", "16:00"
FORWARD_HORIZONS = [10, 5, 15]  # 10 first (the ML pass's own label horizon), then the standing pair
VOL_LOOKBACK_MINUTES = 20 * 390
BLOCK_SIZE = 30

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    """IDENTICAL to the Phase G ML script's own dist_to_pdh construction -- copied, not
    re-derived, per the freeze discipline stated above."""
    df = df.copy()
    df["trade_date"] = df.index.date
    df["log_close"] = np.log(df["close"])

    ret_5m = df["log_close"].diff(5)
    ret_5m_vol = ret_5m.rolling(VOL_LOOKBACK_MINUTES).std().shift(1)

    daily_high = df.groupby("trade_date")["high"].max()
    prior_day_high = daily_high.shift(1)
    df["prior_day_high"] = df["trade_date"].map(prior_day_high)
    df["dist_to_pdh"] = (df["close"] - df["prior_day_high"]) / df["close"] / (ret_5m_vol.abs() + 1e-9)

    for h in FORWARD_HORIZONS:
        df[f"fwd_ret_{h}m"] = df["log_close"].shift(-h) - df["log_close"]
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = df.dropna(subset=["dist_to_pdh"])
    for h in FORWARD_HORIZONS:
        s = sub.dropna(subset=[f"fwd_ret_{h}m"])
        xs = s["dist_to_pdh"].to_numpy()
        ys = s[f"fwd_ret_{h}m"].to_numpy()
        res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "further from PDH -> UP" if res.point_estimate > 0 else "further from PDH -> DOWN"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  horizon={h}m: n={len(s):,}, r={res.point_estimate:+.4f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def run_year(df: pd.DataFrame, year: int, horizon: int):
    sub = df[(df.index.year == year)].dropna(subset=["dist_to_pdh", f"fwd_ret_{horizon}m"])
    xs = sub["dist_to_pdh"].to_numpy()
    ys = sub[f"fwd_ret_{horizon}m"].to_numpy()
    res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  {year}: n={len(sub):,}, r={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nYear-by-year replication (10-minute horizon, PRE-COMMITTED regardless of gate outcome)")
    print("=" * 78)
    for year in YEARS:
        run_year(sig, year, 10)

    print(f"\n{'=' * 78}\nFreeze-and-confirm conclusion (Part I Sec 9)")
    print("=" * 78)
    print("Frozen construction, no modification after seeing results. Two-gate discipline (Part I Sec 10):")
    print("only encouraging if dev AND validation agree in sign and significance at the 10-minute horizon.")


if __name__ == "__main__":
    main()
