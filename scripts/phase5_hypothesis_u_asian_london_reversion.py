"""Phase 5 -- Hypothesis U: Asian-session-to-London-session liquidity-vacuum
reversion on MNQ. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_U_PREREGISTRATION.md`. This is the last trial in
the declared 45-trial MNQ variant budget. Nothing here may be adjusted
based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2023, 12, 31)


def _pivot_clock_time(df: pd.DataFrame, target_time) -> pd.Series:
    """For each NY calendar date, the close of the LAST bar at or before
    `target_time` NY-local wall clock -- asof-style, causal (only uses
    bars up to and including the target instant)."""
    sub = df[df["ny_time"] <= target_time]
    return sub.groupby("ny_date")["close"].last()


def main():
    print(f"Loading MNQ continuous front-month {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    df = df.copy()
    ny_index = df.index.tz_convert("America/New_York")
    df["ny_time"] = ny_index.time
    df["ny_date"] = ny_index.date
    print(f"  {len(df):,} minute bars loaded")

    # Asian session close: last bar at/before 03:00 ET.
    asian_close = _pivot_clock_time(df, pd.Timestamp("03:00").time())
    # London session close: last bar at/before 08:00 ET.
    london_close = _pivot_clock_time(df, pd.Timestamp("08:00").time())
    # Asian session OPEN reference: last bar at/before 19:00 ET on the PRIOR calendar date
    # (i.e. the close just before the Asian session begins that evening).
    pre_asian_close = _pivot_clock_time(df, pd.Timestamp("19:00").time())

    dates = sorted(set(asian_close.index) & set(london_close.index) & set(pre_asian_close.index))
    rows = []
    for i in range(1, len(dates)):
        d, d_prev = dates[i], dates[i - 1]
        if d_prev not in pre_asian_close.index or d not in asian_close.index or d not in london_close.index:
            continue
        asian_open_px = pre_asian_close.loc[d_prev]
        asian_close_px = asian_close.loc[d]
        london_close_px = london_close.loc[d]
        rows.append({
            "date": d,
            "asian_ret": asian_close_px - asian_open_px,
            "london_ret": london_close_px - asian_close_px,
        })
    events = pd.DataFrame(rows).dropna().reset_index(drop=True)
    print(f"  Valid trading days with full Asian+London session data: {len(events):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- correlation(asian_ret, london_ret) -- requires p<0.05 AND NEGATIVE (reversion)")
    print("=" * 70)
    result = block_bootstrap_correlation(
        events["asian_ret"].tolist(), events["london_ret"].tolist(),
        block_size=5, n_bootstrap=5000, seed=0,
    )
    print(f"  n={result.n_observations}  r={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")

    significant = result.p_value < 0.05
    correctly_signed = result.point_estimate < 0
    if not significant:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif not correctly_signed:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={result.p_value:.4f} < 0.05 but r is NOT negative"
    else:
        decision, reason = "SUPPORTED (reversion confirmed)", f"p={result.p_value:.4f} < 0.05 and r={result.point_estimate:+.4f} is negative, as predicted"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    if significant and correctly_signed:
        print("\n" + "=" * 70)
        print("FOLLOW-UP (only because Gate 1 passed): trading-rule mean P&L check, analogous to XAUUSD H2")
        print("=" * 70)
        events["signed_edge_return"] = -np.sign(events["asian_ret"]) * events["london_ret"]
        mean_edge = events["signed_edge_return"].mean()
        print(f"  Mean signed edge return (fade the Asian move, hold through London close): {mean_edge:+.2f} pts")
        print("  (MNQ round-trip cost context: this project's own established materiality floor is 2.0pt; "
              "commissions are negligible per Phase 7's H_S cost-viability finding, generalized here descriptively)")

    trial = log_trial(
        hypothesis_id="H_U_asian_london_session_reversion",
        description="Asian-session-to-London-session liquidity-vacuum reversion on MNQ (correlation test, "
                    "sign-gated, mechanism precedent from XAUUSD Hypothesis H2, tested fresh on MNQ per RESEARCH_RULES.md 0.12)",
        parameters={"sample_start": str(SAMPLE_START), "sample_end": str(SAMPLE_END),
                    "asian_window": "19:00-03:00 ET", "london_window": "03:00-08:00 ET"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=events["asian_ret"].tolist() if not (significant and correctly_signed)
                      else events["signed_edge_return"].tolist(),
        return_series_horizon="asian_to_london_session",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")
    print("\n*** This was the LAST trial in the declared 45-trial MNQ variant budget. ***")


if __name__ == "__main__":
    main()
