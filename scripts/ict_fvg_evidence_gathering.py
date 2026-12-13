"""Discovery-phase evidence-gathering: ICT "Fair Value Gap" (FVG) concept,
directly requested by the owner ("ICT concepts... never give up, do deep
research"). Verified via primary-source web research (not assumed from
memory) before operationalizing -- see RESEARCH_RULES.md 0.15's Claims Extraction
Pipeline.

Claim (widely taught in ICT/"Smart Money Concepts" retail trading content):
a Fair Value Gap is a 3-candle pattern where an impulsive middle candle
moves so forcefully that candle 1's wick and candle 3's wick do not overlap,
leaving an untraded price zone. FVGs "tend to be filled" -- price later
returns to trade through that zone -- and are commonly used as a
continuation/pullback entry: enter in the ORIGINAL IMPULSE DIRECTION when
price returns to touch the gap, expecting the impulse to resume.

Genuinely new to this project -- grepped `reports/` for "Fair Value Gap"/
"FVG" before starting: zero prior hits. Not a re-litigation of anything
closed (RESEARCH_RULES.md 0.22).

Mechanism (RESEARCH_RULES.md 0.6 -- source material gives pattern language only,
"market inefficiency"/"imbalance", not a structural loser; an independent
mechanism is developed here, the same discipline already used for
Hypotheses E, L, O when their own source material gave none): a fast,
one-directional impulse candle reflects urgent, aggressive market-order-
driven liquidity demand that outpaces resting liquidity at intermediate
prices, leaving a price zone few/no limit orders traded through. As the
initiating urgency subsides, other participants (institutions working large
orders algorithmically, e.g. VWAP/TWAP-style) may still need to trade
through that skipped zone, creating a plausible "magnet" back to it. Named
loser: momentum-chasing traders who entered right at the impulse's extreme,
with no cushion, who face a brief adverse retracement when later
participants' orders work back through the skipped zone before (if the
mechanism is real) the original direction resumes.

Mechanism-timeframe compatibility (RESEARCH_RULES.md 0.16): "execution algorithms"/
"liquidity provision" -- natural timeframe seconds to minutes. 1-minute
OHLCV is directly appropriate; no MBO/intrabar granularity required (this
is a bar-pattern concept, not a queue-position concept), so this test runs
on the FULL 2020-2023 development block, not just the MBO-only 2020 year.

Staleness gate (0.7), stated honestly in advance: FVG is one of the most
heavily marketed retail trading concepts of the last several years,
extremely publicly discussed -- a high staleness prior applies, at least as
strong as Hypothesis O's RSI(80/20). No independent academic/quantitative
validation was found in web research (checked explicitly, not assumed) --
only practitioner/marketing content, the same rank-6 source-hierarchy tier
as everything else in this family (RESEARCH_RULES.md 0.12).

Not a pre-registered hypothesis test. No decision rule. Not logged against
the variant budget (RESEARCH_RULES.md 0.20 Discovery phase). If this clears initial
screening, next step per 0.7 is formal pre-registration as a new Phase 5
hypothesis before any claim of validation.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon

BLOCK_SIZE = 30
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
N_BOOTSTRAP = 5000
MAX_FILL_WAIT_BARS = 240  # 4 hours -- a stated, non-tuned cap, not optimized


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    o, h, l, c = df["open"].to_numpy(), df["high"].to_numpy(), df["low"].to_numpy(), df["close"].to_numpy()
    idx = df.index
    n = len(df)
    print(f"  {n:,} 1-minute bars")

    print("\nStep 1: detecting Fair Value Gaps (causal -- knowable at candle 3's close)...")
    # Bullish FVG at candle i (the impulsive middle candle): low[i+1] > high[i-1].
    # Bearish FVG at candle i: high[i+1] < low[i-1].
    # Confirmed/knowable at bar i+1's close (candle 3 = i+1).
    bull_mask = np.zeros(n, dtype=bool)
    bear_mask = np.zeros(n, dtype=bool)
    bull_mask[1:-1] = l[2:] > h[:-2]
    bear_mask[1:-1] = h[2:] < l[:-2]
    bull_gap_bottom = np.full(n, np.nan)
    bull_gap_top = np.full(n, np.nan)
    bear_gap_bottom = np.full(n, np.nan)
    bear_gap_top = np.full(n, np.nan)
    bull_gap_bottom[1:-1] = h[:-2]
    bull_gap_top[1:-1] = l[2:]
    bear_gap_bottom[1:-1] = h[2:]
    bear_gap_top[1:-1] = l[:-2]

    n_bull, n_bear = int(bull_mask.sum()), int(bear_mask.sum())
    print(f"  {n_bull} bullish FVGs, {n_bear} bearish FVGs detected "
          f"({(n_bull + n_bear) / n:.2%} of all bars)")

    gap_sizes = np.concatenate([
        (bull_gap_top[bull_mask] - bull_gap_bottom[bull_mask]),
        (bear_gap_top[bear_mask] - bear_gap_bottom[bear_mask]),
    ])
    print(f"  Gap size (points): mean={gap_sizes.mean():.2f} median={np.median(gap_sizes):.2f} "
          f"p90={np.percentile(gap_sizes, 90):.2f}")

    print(f"\nStep 2: scanning forward (causal, max {MAX_FILL_WAIT_BARS} bars) for the first bar "
          "that touches each gap zone...")
    fill_wait_bars, fill_touch_idx, fill_side = [], [], []
    fvg_i = np.where(bull_mask | bear_mask)[0]
    for i in fvg_i:
        is_bull = bull_mask[i]
        gap_bot = bull_gap_bottom[i] if is_bull else bear_gap_bottom[i]
        gap_top = bull_gap_top[i] if is_bull else bear_gap_top[i]
        # Confirmed at bar i+1's close; scan starts at bar i+2 (the first bar
        # entirely after confirmation -- no lookahead).
        start = i + 2
        end = min(n, start + MAX_FILL_WAIT_BARS)
        touched = None
        for j in range(start, end):
            if h[j] >= gap_bot and l[j] <= gap_top:
                touched = j
                break
        if touched is not None:
            fill_wait_bars.append(touched - (i + 1))
            fill_touch_idx.append(touched)
            fill_side.append(1 if is_bull else -1)  # impulse direction: bull FVG -> long continuation

    n_touched = len(fill_touch_idx)
    print(f"  {n_touched} of {len(fvg_i)} FVGs ({n_touched / len(fvg_i):.1%}) touched within "
          f"{MAX_FILL_WAIT_BARS} bars; median wait when touched: "
          f"{np.median(fill_wait_bars):.0f} bars" if n_touched else "  none touched")

    print("\nStep 3: markout in the ORIGINAL IMPULSE DIRECTION from the fill-touch bar's close "
          "(continuation-entry framing, the dominant modern ICT usage)...")
    # NOT `compute_bar_markouts` here: many FVGs can resolve on the SAME
    # touch bar (median wait is only 2 bars), so `fill_touch_idx` contains
    # duplicate positions -- `compute_bar_markouts`'s `side.loc[ts]` assumes
    # a unique-per-timestamp signal and raises on a duplicate-indexed
    # Series. Positional lookup (below) handles duplicates correctly and
    # keeps every FVG as its own observation, which the markout claim
    # requires (each is a separate bet, not one signal per bar).
    close_arr = df["close"].to_numpy()
    pool = []
    for touch_i, s in zip(fill_touch_idx, fill_side):
        entry_price = float(close_arr[touch_i])
        results = {}
        valid = True
        for label, hz in HORIZONS.items():
            j = touch_i + hz
            if j >= n:
                valid = False
                break
            results[label] = float((close_arr[j] - entry_price) * s)
        if valid:
            pool.append({"fill_ts": idx[touch_i], "results": results})
    print(f"  {len(pool)} markouts computed")

    class _PM:
        def __init__(self, d):
            self.fill_ts = d["fill_ts"]
            self.results = d["results"]
    pool = [_PM(d) for d in pool]
    baseline_by_horizon = {label: float(np.mean(close_arr[hz:] - close_arr[:-hz])) for label, hz in HORIZONS.items()}

    print("\n=== FVG-fill continuation-entry vs. unconditional baseline ===")
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        base = baseline_by_horizon[label]
        excess = res.point_estimate - base
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.4f} "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}] p={res.p_value:.3f} "
              f"baseline={base:+.4f} excess={excess:+.4f} "
              f"{'SIG' if res.significant_at_05 and excess >= 2.0 and res.point_estimate > 0 else ''}")

    print("\nDiscovery-phase evidence-gathering only. No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
