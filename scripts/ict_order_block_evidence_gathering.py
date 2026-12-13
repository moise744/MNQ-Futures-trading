"""Discovery-phase evidence-gathering: ICT "Order Block" concept, part of
the owner-requested ICT deep-dive.

Claim: an order block is the last candle of OPPOSITE color immediately
before a strong impulsive move -- theorized to mark where large
institutional orders were placed (the absorption that preceded the
impulse). Price is expected to later return to ("mitigate"/"tap") that
candle's range and then continue in the impulse direction -- a
continuation/pullback entry, structurally the same trading claim as the
Fair Value Gap test (`ICT_FVG_EVIDENCE_GATHERING.md`) but with a DIFFERENT
zone-definition rule (the opposing candle's own range, not a 3-candle gap).

Verified via primary-source web research before operationalizing (RESEARCH_RULES.md
0.15). "Impulsive move" is operationalized via the CUSUM shock detector
already built and validated for Hypotheses G/O (2 standard deviations of
1-minute log returns) rather than inventing a new, untested threshold --
RESEARCH_RULES.md 0.11's "do not rebuild what already works."

Mechanism (0.6 -- source gives "institutional order placement" as pattern
language, not a structural loser; independently developed here): the
candle immediately preceding a fast impulsive move is where the LAST
absorption of opposite-direction flow happened before that flow was
overwhelmed -- if a large participant was accumulating there, unfilled
remaining size may still be resting nearby, or the same participant may be
willing to add more at a similar price if it revisits. Named loser: traders
who chase the impulse itself, with no reference to where the preceding
absorption happened, missing a potentially better (and per the claim,
support/resistance-confirmed) entry price.

Mechanism-timeframe check (0.16): execution-algorithm/institutional-
absorption mechanism, seconds to minutes -- 1-minute OHLCV, full 2020-2023
development block, no MBO needed.

Staleness gate (0.7): one of the most widely taught ICT concepts; high
prior, comparable to FVG's.

Not a pre-registered hypothesis test. No decision rule. Not logged against
the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.features.structural_breaks import cusum_filter_with_direction

BLOCK_SIZE = 30
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
N_BOOTSTRAP = 5000
MAX_FILL_WAIT_BARS = 240
MAX_SCAN_BACK = 5  # cap on how far back to look for the "last opposing candle" -- a stated, non-tuned bound


class _PM:
    def __init__(self, fill_ts, results):
        self.fill_ts = fill_ts
        self.results = results


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    o, h, l, c = df["open"].to_numpy(), df["high"].to_numpy(), df["low"].to_numpy(), df["close"].to_numpy()
    idx = df.index
    n = len(df)
    print(f"  {n:,} 1-minute bars")

    print("\nStep 1: detecting impulsive moves via the already-validated CUSUM shock detector "
          "(same threshold as Hypotheses G/O)...")
    close_series = df["close"]
    log_returns = np.log(close_series).diff().dropna()
    threshold = float(log_returns.std() * 2)
    events = cusum_filter_with_direction(log_returns, threshold)
    close_index = close_series.index
    print(f"  threshold={threshold:.6f}, {len(events)} shock events detected")

    print(f"\nStep 2: for each shock, scanning back up to {MAX_SCAN_BACK} bars for the last candle of "
          "opposite color (the order block)...")
    order_blocks = []  # (ob_bar_index, ob_low, ob_high, impulse_side)
    for ts, shock_dir in events:
        pos = close_index.searchsorted(ts, side="left")
        if pos >= n or pos < MAX_SCAN_BACK:
            continue
        impulse_side = shock_dir  # +1 up-impulse -> need last DOWN candle; -1 -> last UP candle
        ob_i = None
        for back in range(1, MAX_SCAN_BACK + 1):
            j = pos - back
            is_down = c[j] < o[j]
            is_up = c[j] > o[j]
            if impulse_side == 1 and is_down:
                ob_i = j
                break
            if impulse_side == -1 and is_up:
                ob_i = j
                break
        if ob_i is not None:
            order_blocks.append((ob_i, float(l[ob_i]), float(h[ob_i]), impulse_side, pos))

    print(f"  {len(order_blocks)} order blocks identified")

    print(f"\nStep 3: scanning forward (causal, max {MAX_FILL_WAIT_BARS} bars from the impulse bar) for "
          "the first bar that touches each order block's zone...")
    fill_touch_idx, fill_side = [], []
    for ob_i, ob_low, ob_high, impulse_side, impulse_pos in order_blocks:
        start = impulse_pos + 1
        end = min(n, start + MAX_FILL_WAIT_BARS)
        touched = None
        for j in range(start, end):
            if h[j] >= ob_low and l[j] <= ob_high:
                touched = j
                break
        if touched is not None:
            fill_touch_idx.append(touched)
            fill_side.append(impulse_side)

    n_touched = len(fill_touch_idx)
    print(f"  {n_touched} of {len(order_blocks)} order blocks ({n_touched / max(1, len(order_blocks)):.1%}) "
          f"touched within {MAX_FILL_WAIT_BARS} bars")

    print("\nStep 4: markout in the ORIGINAL IMPULSE DIRECTION from the touch bar's close "
          "(continuation-entry framing, same convention as the FVG test)...")
    close_arr = c
    pool = []
    for touch_i, s in zip(fill_touch_idx, fill_side):
        entry_price = float(close_arr[touch_i])
        results, valid = {}, True
        for label, hz in HORIZONS.items():
            j = touch_i + hz
            if j >= n:
                valid = False
                break
            results[label] = float((close_arr[j] - entry_price) * s)
        if valid:
            pool.append(_PM(idx[touch_i], results))
    print(f"  {len(pool)} markouts computed")

    baseline_by_horizon = {label: float(np.mean(close_arr[hz:] - close_arr[:-hz])) for label, hz in HORIZONS.items()}

    print("\n=== Order-block-fill continuation-entry vs. unconditional baseline ===")
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        base = baseline_by_horizon[label]
        excess = res.point_estimate - base
        sig = res.significant_at_05 and excess >= 2.0 and res.point_estimate > 0
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.4f} "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}] p={res.p_value:.3f} "
              f"baseline={base:+.4f} excess={excess:+.4f} {'SIG' if sig else ''}")

    print("\nDiscovery-phase evidence-gathering only. No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
