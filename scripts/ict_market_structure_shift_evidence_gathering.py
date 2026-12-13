"""Discovery-phase evidence-gathering: ICT/SMC "Market Structure Shift"
(MSS) / "Change of Character" (CHoCH) concept -- the last of the
owner-requested ICT deep-dive's operationalizable candidates.

Claim: market structure is a sequence of swing highs/lows. An uptrend
prints Higher Highs and Higher Lows; a downtrend prints Lower Highs and
Lower Lows. A Break of Structure (BOS) confirms the prevailing trend
(price breaks the last swing high in an uptrend). A Change of
Character/Market Structure Shift is the OPPOSITE: while in an established
uptrend, price breaks BELOW the last confirmed swing low (failing to make
a Higher Low) -- signalling the uptrend may be reversing. Symmetric for a
downtrend broken to the upside.

**Disclosed up front, per the owner's request to build this anyway despite
the subjectivity concern raised earlier**: unlike FVG/Order Block/Liquidity
Sweep (fully mechanical, no discretion), real ICT/SMC practice applies MSS
across multiple timeframes with discretionary judgment about which swings
"count" (internal vs. external structure). This script operationalizes the
standard, textbook, single-timeframe, single-parameter version: swing
points are the classic K-bar fractal (a local extremum vs. K bars on each
side, K=2 is the standard "5-bar fractal" convention, tested alongside
K=5 as a stated-in-advance robustness companion -- not tuned to this data).
This is a genuine, disclosed simplification of full discretionary practice,
the same honesty standard already applied to every other Phase 5
hypothesis's approximated-entry disclosures (RESEARCH_RULES.md 0.4) -- a null
result here does not definitively rule out a more discretionary,
multi-timeframe version of the same underlying claim.

Mechanism (0.6, independently developed -- source gives "shift in
structure" as pattern language): a Higher-Low sequence reflects buyers
consistently stepping in above the prior low, absorbing selling before it
reaches the old extreme -- itself evidence of net buying pressure. A break
BELOW the last swing low means that absorption failed to reappear at the
expected level, which is evidence the buying pressure that sustained the
uptrend has genuinely weakened, not just noise. Named loser: trend-
following traders still positioned in the direction of the (now-ending)
prior trend, who get caught as the structural support that had been
holding price up is no longer there.

Mechanism-timeframe check (0.16): a trend/order-flow-persistence
mechanism, plausibly minutes to hours -- 1-minute OHLCV, full 2020-2023
development block, no MBO needed.

Staleness gate (0.7): one of the most widely taught SMC concepts; high
prior, comparable to the other three ICT candidates already tested this
session (FVG null, Order Block null, Liquidity Sweep real-but-trivial).

Not a pre-registered hypothesis test. Two fractal widths (K=2, K=5) tested
together as a stated-in-advance robustness set. No decision rule. Not
logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon

BLOCK_SIZE = 30
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
N_BOOTSTRAP = 5000
FRACTAL_WIDTHS = [2, 5]


class _PM:
    def __init__(self, fill_ts, results):
        self.fill_ts = fill_ts
        self.results = results


def detect_fractals(h, l, k):
    """Classic K-bar fractal swing points. A swing high at bar i requires
    high[i] to be the max over [i-k, i+k]; confirmed (causally knowable)
    only once bar i+k has printed. Returns two arrays of (bar_idx,
    confirmation_idx, price)."""
    n = len(h)
    swing_highs, swing_lows = [], []
    for i in range(k, n - k):
        window_h = h[i - k : i + k + 1]
        if h[i] == window_h.max() and (window_h == h[i]).sum() == 1:
            swing_highs.append((i, i + k, float(h[i])))
        window_l = l[i - k : i + k + 1]
        if l[i] == window_l.min() and (window_l == l[i]).sum() == 1:
            swing_lows.append((i, i + k, float(l[i])))
    return swing_highs, swing_lows


def run_for_k(k, h, l, c, idx, n):
    swing_highs, swing_lows = detect_fractals(h, l, k)
    print(f"    K={k}: {len(swing_highs)} swing highs, {len(swing_lows)} swing lows detected")

    # Merge into one causal stream, ordered by confirmation index.
    events = sorted(
        [(conf, "high", price, bar_i) for bar_i, conf, price in swing_highs]
        + [(conf, "low", price, bar_i) for bar_i, conf, price in swing_lows]
    )

    prev_high = last_high = None
    prev_low = last_low = None
    trend = None  # 'up', 'down', or None (undetermined)
    fired_break_of = None  # the (last_low or last_high) value already fired on, to fire once per shift

    signals = []  # (bar_index_of_break, side)
    ei = 0
    for i in range(n):
        # Process any swing confirmations that land exactly at this bar.
        while ei < len(events) and events[ei][0] == i:
            _conf, kind, price, _bar_i = events[ei]
            if kind == "high":
                prev_high, last_high = last_high, price
                if prev_high is not None and prev_low is not None and last_low is not None:
                    if last_high > prev_high and last_low > prev_low:
                        trend = "up"
                    elif last_high < prev_high and last_low < prev_low:
                        trend = "down"
            else:
                prev_low, last_low = last_low, price
                if prev_high is not None and last_high is not None and prev_low is not None:
                    if last_high > prev_high and last_low > prev_low:
                        trend = "up"
                    elif last_high < prev_high and last_low < prev_low:
                        trend = "down"
            ei += 1

        # Check for a structure break AGAINST the current trend, at this
        # bar's close -- fire once per distinct level (fresh-crossing
        # discipline, same convention as Hypotheses L/O).
        if trend == "up" and last_low is not None and c[i] < last_low and fired_break_of != ("low", last_low):
            signals.append((i, -1))
            fired_break_of = ("low", last_low)
        elif trend == "down" and last_high is not None and c[i] > last_high and fired_break_of != ("high", last_high):
            signals.append((i, 1))
            fired_break_of = ("high", last_high)

    print(f"    {len(signals)} Market Structure Shift signals detected")

    pool = []
    for bar_i, side in signals:
        entry_price = float(c[bar_i])
        results, valid = {}, True
        for label, hz in HORIZONS.items():
            j = bar_i + hz
            if j >= n:
                valid = False
                break
            results[label] = float((c[j] - entry_price) * side)
        if valid:
            pool.append(_PM(idx[bar_i], results))

    baseline_by_horizon = {label: float(np.mean(c[hz:] - c[:-hz])) for label, hz in HORIZONS.items()}
    print(f"    {len(pool)} markouts computed")
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        if len(values) < 30:
            print(f"      {label}: too few observations ({len(values)}), skipping")
            continue
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        base = baseline_by_horizon[label]
        excess = res.point_estimate - base
        sig = res.significant_at_05 and excess >= 2.0 and res.point_estimate > 0
        print(f"      {label}: n={res.n_observations} mean={res.point_estimate:+.4f} "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}] p={res.p_value:.3f} "
              f"baseline={base:+.4f} excess={excess:+.4f} {'SIG' if sig else ''}")


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    h, l, c = df["high"].to_numpy(), df["low"].to_numpy(), df["close"].to_numpy()
    idx = df.index
    n = len(df)
    print(f"  {n:,} 1-minute bars")

    print("\n=== Market Structure Shift (CHoCH) reversal check ===")
    for k in FRACTAL_WIDTHS:
        run_for_k(k, h, l, c, idx, n)

    print("\nDiscovery-phase evidence-gathering only. No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
