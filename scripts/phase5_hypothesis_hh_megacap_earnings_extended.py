"""Phase 5 -- Hypothesis HH: Mega-Cap Earnings-Reaction Index Continuation,
Extended (5 constituents) -- owner-directed follow-up to Hypothesis GG
(AAPL/MSFT only, n=21, mean+166.36pt, p=0.0752, NOT SUPPORTED but the
closest near-miss this continuation produced).

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_HH_PREREGISTRATION.md` -- the constituent list
(AAPL, MSFT, GOOGL, AMZN, META) was frozen BEFORE any GOOGL/AMZN/META
data was fetched or examined. Construction otherwise identical to GG's
own script (`phase5_hypothesis_gg_megacap_earnings_continuation.py`),
generalized to a configurable constituent list rather than hardcoded to
two names.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
MIN_GAP_DAYS = 5  # non-overlapping 5-day forward windows
CONSTITUENTS = ["aapl", "msft", "googl", "amzn", "meta"]  # frozen per PHASE5_HYPOTHESIS_HH_PREREGISTRATION.md


def load_stock(prefix: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    px = pd.read_csv(f"data/megacap_earnings/{prefix}_daily_2020_2023.csv", parse_dates=["date"])
    px["date"] = px["date"].dt.normalize()
    px = px.set_index("date").sort_index()
    earn = pd.read_csv(f"data/megacap_earnings/{prefix}_earnings_dates.csv", parse_dates=["date"])
    earn["date"] = earn["date"].dt.normalize()
    return px, earn


def reaction_return(px: pd.DataFrame, earnings_date: pd.Timestamp, timing: str) -> tuple[pd.Timestamp, float] | None:
    """Returns (reaction_session_close_date, reaction_return). AMC: next trading day's
    close vs. the earnings date's own close. BMO: earnings date's own close vs. prior
    trading day's close. Unknown: conservative cumulative next-day-vs-prior-day fallback."""
    idx = px.index
    if earnings_date not in idx:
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
    for prefix in CONSTITUENTS:
        px, earn = load_stock(prefix)
        n_amc = (earn["timing"] == "AMC").sum()
        n_bmo = (earn["timing"] == "BMO").sum()
        n_unk = (earn["timing"] == "unknown").sum()
        print(f"  {prefix.upper()}: {len(earn)} earnings dates ({n_amc} AMC, {n_bmo} BMO, {n_unk} unknown)")
        for _, row in earn.iterrows():
            r = reaction_return(px, row["date"], row["timing"])
            if r is None:
                continue
            reaction_date, reaction_ret = r
            events.append({"company": prefix, "earnings_date": row["date"].date(),
                            "reaction_date": reaction_date.date(), "reaction_ret": reaction_ret})

    ev = pd.DataFrame(events).sort_values("reaction_date").reset_index(drop=True)
    print(f"\nTotal raw events (5 companies, valid reaction return): {len(ev)}")

    mnq_dates_sorted = sorted(mnq_pos)
    def first_mnq_pos_on_or_after(d):
        for md in mnq_dates_sorted:
            if md >= d:
                return mnq_pos[md]
        return None

    ev["mnq_start_pos"] = ev["reaction_date"].apply(first_mnq_pos_on_or_after)
    ev = ev.dropna(subset=["mnq_start_pos"])
    ev["mnq_start_pos"] = ev["mnq_start_pos"].astype(int)

    selected, last_pos = [], -np.inf
    for _, row in ev.iterrows():
        if row["mnq_start_pos"] - last_pos >= MIN_GAP_DAYS:
            selected.append(row)
            last_pos = row["mnq_start_pos"]
    eff = pd.DataFrame(selected).reset_index(drop=True)
    n_dropped_overlap = len(ev) - len(eff)
    print(f"Non-overlapping effective bets: {len(eff)} ({n_dropped_overlap} dropped for overlapping windows)")
    print("Company composition of the non-overlapping sample:")
    print(eff["company"].value_counts().to_string())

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
    print("HYPOTHESIS HH RESULT: Mega-cap (5-constituent) earnings reaction -> MNQ 5-day continuation")
    print("=" * 78)
    print(f"n={len(eff)}, mean(aligned)={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_HH {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Comparison to GG (AAPL/MSFT only) ===")
    print(f"{'':<25}{'n':>6}{'mean':>10}{'p':>10}")
    print(f"{'GG (2 constituents)':<25}{21:>6}{166.36:>10.2f}{0.0752:>10.4f}")
    print(f"{'HH (5 constituents)':<25}{len(eff):>6}{res.point_estimate:>10.2f}{res.p_value:>10.4f}")

    trial = log_trial(
        hypothesis_id="H_HH_megacap_earnings_index_continuation_extended",
        description="Sign of AAPL/MSFT/GOOGL/AMZN/META's own post-earnings reaction-session return "
                    "(pooled, non-overlapping) predicts a continuing (same-direction) MNQ 5-day-forward "
                    "return -- PEAD applied at the single-constituent-to-index level; extends H_GG's own "
                    "2-constituent construction to 5, per owner direction",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "horizon_trading_days": 5,
                    "constituents": [c.upper() for c in CONSTITUENTS], "min_gap_days": MIN_GAP_DAYS},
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
