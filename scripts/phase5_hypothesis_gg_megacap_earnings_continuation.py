"""Phase 5 -- Hypothesis GG: Mega-Cap Constituent Earnings-Reaction Predicts
MNQ Index-Level Continuation. Tests whether AAPL/MSFT's own post-earnings
reaction-session return predicts a CONTINUING (same-direction) MNQ
5-trading-day-forward return -- a post-earnings-announcement-drift (PEAD)
story applied at the single-constituent-to-index level.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_GG_PREREGISTRATION.md` -- no definition,
threshold, or window may be changed after seeing output.

All 32 sourced earnings dates (16 AAPL + 16 MSFT) came back confirmed
AMC (after market close) via SEC EDGAR's own acceptanceDateTime field --
so the reaction session is uniformly "the next trading day" for every
event, no BMO branching needed in practice.
"""
from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
MIN_GAP_DAYS = 5  # non-overlapping 5-day forward windows


def load_stock(prefix: str) -> pd.DataFrame:
    px = pd.read_csv(f"data/megacap_earnings/{prefix}_daily_2020_2023.csv", parse_dates=["date"])
    px["date"] = px["date"].dt.normalize()
    px = px.set_index("date").sort_index()
    earn = pd.read_csv(f"data/megacap_earnings/{prefix}_earnings_dates.csv", parse_dates=["date"])
    earn["date"] = earn["date"].dt.normalize()
    return px, earn


def reaction_return(px: pd.DataFrame, earnings_date: pd.Timestamp, timing: str) -> tuple[pd.Timestamp, float] | None:
    """Returns (reaction_session_close_date, reaction_return). AMC: next trading day's
    close vs. the earnings date's own close. BMO: earnings date's own close vs. prior
    trading day's close. Unknown: cumulative next-day-vs-prior-day (conservative fallback,
    not needed here since all 32 events came back confirmed AMC)."""
    idx = px.index
    if earnings_date not in idx:
        # earnings_date itself might not be a trading day (shouldn't happen for AMC on a weekday,
        # but guard anyway) -- find the next available trading day.
        later = idx[idx > earnings_date]
        if len(later) == 0:
            return None
        earnings_date = later[0]
    pos = idx.get_loc(earnings_date)
    if timing == "AMC":
        if pos + 1 >= len(idx):
            return None
        reaction_date = idx[pos + 1]
        ret = px["close"].iloc[pos + 1] - px["close"].iloc[pos]
        return reaction_date, ret
    elif timing == "BMO":
        if pos == 0:
            return None
        reaction_date = idx[pos]
        ret = px["close"].iloc[pos] - px["close"].iloc[pos - 1]
        return reaction_date, ret
    else:  # unknown -- conservative cumulative fallback
        if pos == 0 or pos + 1 >= len(idx):
            return None
        reaction_date = idx[pos + 1]
        ret = px["close"].iloc[pos + 1] - px["close"].iloc[pos - 1]
        return reaction_date, ret


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)
    mnq_dates = list(profile["date_only"])
    mnq_closes = profile["close"].to_numpy()
    mnq_pos = {d: i for i, d in enumerate(mnq_dates)}

    events = []
    for prefix in ("aapl", "msft"):
        px, earn = load_stock(prefix)
        for _, row in earn.iterrows():
            r = reaction_return(px, row["date"], row["timing"])
            if r is None:
                continue
            reaction_date, reaction_ret = r
            events.append({"company": prefix, "earnings_date": row["date"].date(),
                            "reaction_date": reaction_date.date(), "reaction_ret": reaction_ret})

    ev = pd.DataFrame(events).sort_values("reaction_date").reset_index(drop=True)
    print(f"Total raw events (both companies, valid reaction return): {len(ev)}")

    # Map each event's reaction_date to an MNQ trading-day position (using the corrected
    # trading-day construction); the MNQ forward window starts the trading day ON/AFTER the
    # reaction_date (>= handles the case where reaction_date itself isn't an MNQ trading day,
    # e.g. falls on a stock-market holiday that isn't an MNQ holiday, or vice versa).
    mnq_dates_sorted = sorted(mnq_pos)
    def first_mnq_pos_on_or_after(d):
        for md in mnq_dates_sorted:
            if md >= d:
                return mnq_pos[md]
        return None

    ev["mnq_start_pos"] = ev["reaction_date"].apply(first_mnq_pos_on_or_after)
    ev = ev.dropna(subset=["mnq_start_pos"])
    ev["mnq_start_pos"] = ev["mnq_start_pos"].astype(int)

    # Non-overlapping filter: keep only the first event (chronologically) of any pair whose
    # 5-day-forward MNQ windows would otherwise overlap.
    selected, last_pos = [], -np.inf
    for _, row in ev.iterrows():
        if row["mnq_start_pos"] - last_pos >= MIN_GAP_DAYS:
            selected.append(row)
            last_pos = row["mnq_start_pos"]
    eff = pd.DataFrame(selected).reset_index(drop=True)
    n_dropped_overlap = len(ev) - len(eff)
    print(f"Non-overlapping effective bets: {len(eff)} ({n_dropped_overlap} dropped for overlapping windows)")

    fwd_rets = []
    for _, row in eff.iterrows():
        pos = row["mnq_start_pos"]
        if pos + 5 >= len(mnq_closes):
            fwd_rets.append(np.nan)
            continue
        fwd_rets.append(mnq_closes[pos + 5] - mnq_closes[pos])
    eff["mnq_fwd_ret_5d"] = fwd_rets
    eff = eff.dropna(subset=["mnq_fwd_ret_5d"])
    eff["aligned"] = np.sign(eff["reaction_ret"]) * eff["mnq_fwd_ret_5d"]

    print(f"\nEffective bets with valid forward return: {len(eff)}")
    print(eff[["company", "earnings_date", "reaction_date", "reaction_ret", "mnq_fwd_ret_5d", "aligned"]].to_string(index=False))

    res = block_bootstrap_mean(eff["aligned"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS GG RESULT: Mega-cap earnings reaction -> MNQ 5-day continuation")
    print("=" * 78)
    print(f"n={len(eff)}, mean(aligned)={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_GG {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="H_GG_megacap_earnings_index_continuation",
        description="Sign of AAPL/MSFT's own post-earnings reaction-session return (pooled, "
                    "non-overlapping) predicts a continuing (same-direction) MNQ 5-day-forward return "
                    "-- PEAD applied at the single-constituent-to-index level",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "horizon_trading_days": 5,
                    "constituents": ["AAPL", "MSFT"], "min_gap_days": MIN_GAP_DAYS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(eff),
        sharpe_ratio=None,
        return_series=eff["aligned"].tolist(),
        return_series_horizon="5d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
