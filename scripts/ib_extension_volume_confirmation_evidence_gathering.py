"""Discovery-phase evidence-gathering: Initial Balance (IB) extension with
volume confirmation -- a Market Profile concept genuinely distinct from
Hypothesis S (Value Area breakdown, which compares TODAY's close to
YESTERDAY's already-finished profile, 5-trading-day hold) and from the
already-falsified Hypothesis C (opening-range breakout, which used the
9:30 ET CASH-EQUITY open specifically, 30-minute range, "cash-market
information-synthesis-lag" mechanism -- confirmed distinct by reading
Hypothesis C's own pre-registration before building this).

Mechanism: the Initial Balance is the price range established in a
session's first 60 minutes -- Market Profile theory's own standard window,
anchored to the FUTURES contract's own session (not the cash-equity open).
Price later extending beyond the IB is a real, observable event; the
claim under test is that VOLUME at the moment of extension separates two
different populations: a volume-CONFIRMED extension (genuine, broad
participation pushing price beyond the IB) should continue toward the
session close, while an UNCONFIRMED (thin-volume) extension is more likely
a brief probe that reverts back into the IB range -- directly analogous in
spirit to H_S's own Value-Area-breakdown-rejection logic, but applied
intraday, to the CURRENT session's own developing range, with a same-day
hold instead of a 5-day hold. Named loser: traders who fade every IB
extension by default (assuming mean-reversion), or who chase every IB
extension by default (assuming continuation) -- without checking whether
real participation (volume) actually distinguishes the two cases.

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

IB_MINUTES = 60


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < IB_MINUTES + 30:
            continue
        g = g.sort_index()
        ib = g.iloc[:IB_MINUTES]
        ib_high, ib_low = ib["high"].max(), ib["low"].min()
        rest = g.iloc[IB_MINUTES:]
        avg_min_vol = ib["volume"].mean()  # baseline "typical" per-minute volume from the IB itself

        # Find the FIRST bar in `rest` that breaks above ib_high or below ib_low.
        breakout_up_mask = rest["high"] > ib_high
        breakout_down_mask = rest["low"] < ib_low
        first_up_idx = rest.index[breakout_up_mask][0] if breakout_up_mask.any() else None
        first_down_idx = rest.index[breakout_down_mask][0] if breakout_down_mask.any() else None

        # Use whichever breakout happens first chronologically (a session can only have one "first" extension).
        candidates = [(idx, "up") for idx in ([first_up_idx] if first_up_idx is not None else [])] + \
                     [(idx, "down") for idx in ([first_down_idx] if first_down_idx is not None else [])]
        if not candidates:
            continue
        breakout_time, direction = min(candidates, key=lambda x: x[0])

        breakout_bar = g.loc[breakout_time]
        breakout_vol = breakout_bar["volume"]
        breakout_close = breakout_bar["close"]
        session_close = g["close"].iloc[-1]

        markout = (session_close - breakout_close) if direction == "up" else (breakout_close - session_close)
        # markout: positive = continuation in the breakout's own direction, negative = reversion

        records.append({
            "date_only": day, "direction": direction, "breakout_vol": breakout_vol,
            "avg_min_vol": avg_min_vol, "vol_ratio": breakout_vol / avg_min_vol if avg_min_vol > 0 else np.nan,
            "markout": markout,
        })

    df = pd.DataFrame(records).dropna(subset=["vol_ratio"])
    print(f"  {len(df)} sessions with a valid IB extension event\n")
    print(f"Direction split: {df['direction'].value_counts().to_string()}")

    print("\n=== Check 1 (premise): does an IB extension, unconditionally, show any continuation "
          "or reversion tendency to the close? ===")
    res_all = block_bootstrap_mean(df["markout"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={len(df)}, mean markout={res_all.point_estimate:+.2f} pts, p={res_all.p_value:.4f}, "
          f"CI=[{res_all.ci_low:+.2f},{res_all.ci_high:+.2f}]")

    median_ratio = df["vol_ratio"].median()
    confirmed = df[df["vol_ratio"] >= median_ratio]
    unconfirmed = df[df["vol_ratio"] < median_ratio]
    print(f"\n=== Check 2 (the actual claim): does volume-confirmed (top half by vol_ratio) extension "
          "continue MORE than unconfirmed (bottom half)? ===")
    res_c = block_bootstrap_mean(confirmed["markout"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    res_u = block_bootstrap_mean(unconfirmed["markout"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  Confirmed (n={len(confirmed)}): mean={res_c.point_estimate:+.2f}, p={res_c.p_value:.4f}")
    print(f"  Unconfirmed (n={len(unconfirmed)}): mean={res_u.point_estimate:+.2f}, p={res_u.p_value:.4f}")

    print("\n=== Check 3: extreme volume-confirmation subset (top quartile vol_ratio) -- should show "
          "the STRONGEST continuation if the mechanism is real ===")
    q75 = df["vol_ratio"].quantile(0.75)
    extreme = df[df["vol_ratio"] >= q75]
    res_extreme = block_bootstrap_mean(extreme["markout"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={len(extreme)}, mean={res_extreme.point_estimate:+.2f}, p={res_extreme.p_value:.4f}, "
          f"(vs. unconditional mean={res_all.point_estimate:+.2f})")

    print("\n=== Check 4: regime breakdown by year (all events, unconditional) ===")
    df2 = df.copy()
    df2["year"] = pd.to_datetime(df2["date_only"]).dt.year
    for yr in sorted(df2["year"].unique()):
        sub = df2[df2["year"] == yr]
        if len(sub) < 20:
            continue
        t, p = stats.ttest_1samp(sub["markout"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['markout'].mean():+.2f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
