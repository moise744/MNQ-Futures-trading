"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.237+)
-- Track B (owner-directed 2026-09-08): a genuinely fresh, mechanism
-independent construction never tested in this program -- the TIMING
PROFILE of overnight (CME Globex) volume, not its level (v22.102), its
range (v22.185), or the overnight return's own magnitude (v19.21,
v22.49/50) -- all of which use an AGGREGATE overnight measure. This is
the first screen in this program to use the TEMPORAL SHAPE of overnight
participation as its own conditioning variable.

Mechanism, named loser, both tested equally: LATE-CONCENTRATED overnight
volume (activity clustered close to the RTH open) plausibly reflects
urgent, informed pre-market positioning with little time left for
competitive liquidity to fully price it in before RTH begins -- the
overnight return should therefore carry MORE genuine information into
the RTH session. EARLY-CONCENTRATED overnight volume (activity clustered
soon after the prior RTH close) plausibly reflects calmer, less
information-driven flow -- by the time RTH opens, hours have passed for
that move to be re-evaluated, faded, or absorbed, so the overnight
return should carry LESS predictive content (or even revert). Fully
causal -- the overnight window and its own volume centroid are entirely
known before today's RTH session opens.

Construction: reuses the overnight-window-slicing infrastructure from
the already-validated overnight-range/-volume magnitude screens
(v22.102, v22.185) verbatim. For each overnight window, computes (1) the
overnight return (log of today's RTH open / prior RTH close, the same
"gap" quantity already used throughout this program) and (2) a volume-
weighted centroid: the mean bar-time-since-window-start, weighted by
each bar's own volume, normalized to a 0-1 fraction of the window's own
total length. Nights are split into EARLY-centroid and LATE-centroid
terciles (within each block separately, matching every other tercile
-conditioning screen in this program). Target: today's own RTH open-to
-close return, signed onto the overnight return's own sign (continuation
read).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the first run: dev 2020-2022,
validation 2023-2025. Per the standing Track B anti-overfitting rule,
this is a fresh, independently-motivated hypothesis, not a re-tuning of
any existing candidate or of MNQ_CAA1/XAUUSD_ARLB1 (both frozen,
untouched).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

RTH_START, RTH_END = "09:30", "16:00"
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full = full.sort_index()

    daily_rth = rth.groupby(rth.index.tz_convert("America/New_York").date).agg(
        rth_open=("open", "first"), rth_close=("close", "last")
    )
    daily_rth.index = pd.to_datetime(daily_rth.index)
    daily_rth = daily_rth.sort_index()
    daily_rth["rth_ret"] = np.log(daily_rth["rth_close"] / daily_rth["rth_open"])

    trading_dates = sorted(set(rth.index.tz_convert("America/New_York").date))
    rows = []
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        if len(window) == 0 or window["volume"].sum() == 0:
            continue
        window_minutes = (end_ts - start_ts).total_seconds() / 60.0
        elapsed_minutes = (window.index - start_ts).total_seconds() / 60.0
        vol = window["volume"].to_numpy()
        centroid_frac = float(np.average(elapsed_minutes, weights=vol)) / window_minutes

        overnight_open = window["open"].iloc[0]
        overnight_close = window["close"].iloc[-1]
        overnight_ret = np.log(overnight_close / overnight_open)

        rows.append({
            "trade_date": pd.Timestamp(today),
            "centroid_frac": centroid_frac,
            "overnight_ret": overnight_ret,
        })

    on = pd.DataFrame(rows).set_index("trade_date").sort_index()
    panel = on.join(daily_rth[["rth_ret"]], how="inner").dropna()
    return panel


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    lo = block["centroid_frac"].quantile(1 / 3)
    hi = block["centroid_frac"].quantile(2 / 3)
    early = block[block["centroid_frac"] <= lo]
    late = block[block["centroid_frac"] >= hi]
    print(f"  n days: {len(block):,}, EARLY-centroid n={len(early):,}, LATE-centroid n={len(late):,}")
    print(f"  centroid_frac terciles: lo={lo:.3f} hi={hi:.3f}  (0=all volume at window start, 1=all volume at RTH open)")

    for name, sub in [("EARLY-centroid", early), ("LATE-centroid", late)]:
        corr = block_bootstrap_correlation(
            sub["overnight_ret"].tolist(), sub["rth_ret"].tolist(),
            block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0,
        )
        sig = "SIGNIFICANT" if corr.p_value < 0.05 else "not significant"
        lean = "continuation" if corr.point_estimate > 0 else "reversion"
        print(f"  {name}: n={len(sub):,} r={corr.point_estimate:+.4f} p={corr.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    panel = build_daily_panel(full, rth)
    print(f"\nTotal panel size: {len(panel):,} trading days")
    print(f"Centroid_frac distribution: mean={panel['centroid_frac'].mean():.3f}, "
          f"median={panel['centroid_frac'].median():.3f}, std={panel['centroid_frac'].std():.3f}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether the TIMING (not level) of overnight volume conditions how much of the")
    print("overnight return's own information carries into the RTH session -- LATE-concentrated")
    print("(urgent/informed) predicted to carry MORE continuation signal than EARLY-concentrated.")


if __name__ == "__main__":
    main()
