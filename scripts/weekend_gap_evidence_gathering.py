"""Discovery-phase evidence-gathering: MNQ weekend gap (Friday close to
Sunday evening reopen) reversion/continuation -- confirmed via grep to be
untested anywhere in this project's history (distinct from the already-
tested daily overnight gap / "Conditional overnight-intraday reversal",
which used single-session overnight gaps, not the weekend-specific one).

Mechanism: the weekend gap accumulates roughly 60 hours of news/information
with essentially no ability to trade MNQ (vs. a single overnight session's
~17 hours), and the Sunday-evening reopen is thin, low-liquidity trading
distinct from the deep, regular Monday NY session. Two candidate
consequences, both real possibilities in the literature on weekend/reopen
effects: (a) the initial reopen move, made in thin liquidity by whoever is
first to react, overshoots and partially reverts once regular Monday
liquidity arrives, or (b) the gap reflects genuine accumulated information
and persists. Named loser: whichever population is wrong -- momentum
chasers of the reopen gap if (a), or fade-the-gap traders if (b).

Data: MNQ's own already-owned 1-minute OHLCV. Zero new data cost. Not a
pre-registered hypothesis test. Block-bootstrap significance throughout.
No decision rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

GAP_THRESHOLD_HOURS = 20  # distinguishes weekly weekend closures from shorter daily maintenance breaks


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()

    print(f"Identifying weekend gaps (time gaps >= {GAP_THRESHOLD_HOURS}h between consecutive bars)...")
    time_diffs = minute.index.to_series().diff()
    gap_mask = time_diffs >= pd.Timedelta(hours=GAP_THRESHOLD_HOURS)
    gap_positions = np.where(gap_mask.to_numpy())[0]
    print(f"  {len(gap_positions)} weekend gaps found")

    closes = minute["close"].to_numpy()
    opens = minute["open"].to_numpy()
    n = len(minute)

    records = []
    for pos in gap_positions:
        friday_close = closes[pos - 1]
        reopen_open = opens[pos]
        gap = reopen_open - friday_close
        if gap == 0:
            continue
        # Forward markouts FROM THE REOPEN BAR's OWN CLOSE (fully causal -- decision made once the
        # reopen bar itself has closed, not using the gap to predict the reopen bar's own move).
        reopen_close = closes[pos]
        markouts = {}
        for label, h in {"1h": 60, "1d": 390, "1w": 1950}.items():  # approx bars: 1h, 1 session (~6.5h), 1 week
            if pos + h < n:
                markouts[label] = (closes[pos + h] - reopen_close) * np.sign(gap)
        if markouts:
            records.append({"gap_idx": pos, "gap": gap, **markouts})

    df = pd.DataFrame(records)
    print(f"  {len(df)} usable weekend-gap events\n")
    print(f"Gap size distribution: mean={df['gap'].abs().mean():.2f}, median={df['gap'].abs().median():.2f} pts")

    print("\n=== Check 1: does the reopen's continued move (after the gap bar itself) persist in the "
          "gap's own direction, or reverse? ===")
    for label in ["1h", "1d", "1w"]:
        if label not in df.columns:
            continue
        sub = df.dropna(subset=[label])
        # block_size capped well below n to avoid the degenerate-bootstrap artifact (block_size>=n
        # forces every resample to be the entire original array, zero variance, mechanical p=0.0000 --
        # the exact bug already caught once before in this project, for Hypothesis O's intracandle check).
        block = min({"1h": 5, "1d": 10, "1w": 15}[label], max(len(sub) // 4, 1))
        res = block_bootstrap_mean(sub[label].tolist(), block_size=block, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, block_size={block}, mean markout={res.point_estimate:+.2f} pts, "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")

    print("\n=== Check 2: large gaps only (top quartile |gap|) -- should show the effect most clearly "
          "if either story is real ===")
    threshold = df["gap"].abs().quantile(0.75)
    large = df[df["gap"].abs() >= threshold]
    for label in ["1h", "1d", "1w"]:
        if label not in large.columns:
            continue
        sub = large.dropna(subset=[label])
        block = min({"1h": 5, "1d": 10, "1w": 15}[label], max(len(sub) // 4, 1))
        res = block_bootstrap_mean(sub[label].tolist(), block_size=block, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, block_size={block}, mean markout={res.point_estimate:+.2f} pts, "
              f"p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 1d horizon ===")
    df2 = df.dropna(subset=["1d"]).copy()
    df2["year"] = minute.index[df2["gap_idx"]].year
    for yr in sorted(df2["year"].unique()):
        sub = df2[df2["year"] == yr]
        if len(sub) < 10:
            continue
        t, p = stats.ttest_1samp(sub["1d"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['1d'].mean():+.2f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
