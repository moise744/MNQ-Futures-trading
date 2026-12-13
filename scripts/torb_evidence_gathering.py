"""Discovery-phase evidence-gathering: Timely Opening Range Breakout (TORB),
from Tsai, Wu, Syu, Lei, Wu, Ho & Wang, "Assessing the Profitability of
Timely Opening Range Breakout on Index Futures Markets" (IEEE Access, 2019,
DOI 10.1109/ACCESS.2019.2899177, gold open access). Surfaced via a second,
intraday-targeted literature-search research pass (owner explicitly
requested continued hunting with a stated interest in intraday-tradeable
edges, after the first research pass's finds -- Cheng & Madhavan, George &
Hwang -- and this session's own Gao/Han/Li/Zhou intraday-momentum test all
failed to replicate on MNQ).

Directly on-topic: the paper tests E-mini NASDAQ 100 futures (2001-2013)
among its five markets, finding the strategy's BEST NASDAQ probe time is
just 1 minute, with a 17.51% annual return, p<3% (vs. only 5.58% for the
closest daily-bar-based comparison strategy, TRB). MNQ tracks the same
underlying index (Nasdaq-100) as the paper's own E-mini NASDAQ contract --
this is about as close to a direct prior-instrument replication as this
project's candidate pool has had (Gao/Han/Li/Zhou's own S&P futures
corroboration was the only comparable case, and that one failed outright).

Mechanism / named loser (0.6): the paper's own stated story (never assumed
here, tested) is that the first few minutes of trading, when volume and
volatility peak (their PMMV/PMVR measures), reveal informed (largely
institutional) order flow; their own TAIEX transaction-level analysis finds
TORB signals move in the same direction as institutional/foreign-investor
net buying. Named loser: retail/uninformed participants on the other side
of that early directional flow, who get run over as the breakout continues
through the session.

NOT the same construction as this session's already-closed "Initial
Balance extension + volume confirmation" candidate (Template B) -- that
test required a volume-confirmation filter and tested IB extension as its
own premise; TORB is a pure price-breakout-of-the-first-N-minutes rule,
swept across several natural, PRE-SPECIFIED probe times (1/5/15/30
minutes) rather than a single filtered construction, closely mirroring the
paper's own methodology (which finds the shortest probe times work best in
US markets specifically).

Natural timeframe (0.16): session dynamics / early-session informed order
flow -- minutes to hours. Genuinely intraday-tradeable (same-day entry and
exit), matching the owner's stated interest.

Data: MNQ 1-minute OHLCV, 2020-2023 development block, cash session
(09:30-16:00 ET), matching this project's own established session-boundary
convention (0.11). Reuses this project's own standard round-trip cost tiers
(LOW/MEDIUM/HIGH = $1.00/$2.00/$4.00, `phase7_hypothesis_s_cost_viability.py`)
for cost-sensitivity, on top of a gross (cost-free) first look, per 0.4's
fill-approximation honesty requirement (fill assumed at each triggering
bar's own close -- an approximation OHLCV cannot avoid).

Multiple probe times are tested and ALL reported honestly (0.19 -- sweeping
a parameter during Discovery is fine, cherry-picking the best one to report
is not). Not a pre-registered hypothesis test. Block-bootstrap significance
throughout (block_size=1, distinct trading days). No decision rule. Not
logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
PROBE_MINUTES = [1, 5, 15, 30]
COST_LEVELS_POINTS = {"Gross (no cost)": 0.0, "LOW ($1.00 RT)": 0.5, "MEDIUM ($2.00 RT)": 1.0, "HIGH ($4.00 RT)": 2.0}
N_BOOTSTRAP = 5000


def build_ny_frame(close: pd.Series) -> pd.DataFrame:
    ny_index = close.index.tz_convert("America/New_York")
    return pd.DataFrame(
        {"close": close.to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
        index=close.index,
    )


def compute_torb_pnl_for_probe(frame: pd.DataFrame, probe_minutes: int) -> pd.DataFrame:
    rows = []
    for ny_date, day_df in frame.groupby("ny_date"):
        session = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)]
        if len(session) < probe_minutes + 5:
            continue
        observed = session.iloc[:probe_minutes]
        rest = session.iloc[probe_minutes:]
        if len(observed) == 0 or len(rest) == 0:
            continue
        resistance = observed["close"].max()
        support = observed["close"].min()
        close_px = session["close"].iloc[-1]

        rest_vals = rest["close"].to_numpy()
        above = np.where(rest_vals > resistance)[0]
        below = np.where(rest_vals < support)[0]
        first_above = above[0] if len(above) > 0 else None
        first_below = below[0] if len(below) > 0 else None

        side = 0
        entry_px = None
        if first_above is not None and (first_below is None or first_above < first_below):
            side = 1
            entry_px = rest_vals[first_above]
        elif first_below is not None:
            side = -1
            entry_px = rest_vals[first_below]

        if side == 0:
            continue
        pnl_gross = side * (close_px - entry_px)
        rows.append({"date": ny_date, "side": side, "entry_px": entry_px, "close_px": close_px,
                      "pnl_gross": pnl_gross})
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    frame = build_ny_frame(df["close"])
    n_days_total = frame["ny_date"].nunique()
    print(f"  {n_days_total} total trading days\n")

    for probe in PROBE_MINUTES:
        print(f"=== Probe time = {probe} minute(s) (paper's own best NASDAQ probe time: 1 minute) ===")
        trades = compute_torb_pnl_for_probe(frame, probe)
        n_signal_days = len(trades)
        print(f"  {n_signal_days}/{n_days_total} days triggered a breakout signal "
              f"({100*n_signal_days/n_days_total:.1f}%)")

        for label, cost_pts in COST_LEVELS_POINTS.items():
            pnl = trades["pnl_gross"].to_numpy() - cost_pts
            res = block_bootstrap_mean(list(pnl), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
            print(f"    {label:22s}: mean={res.point_estimate:+.3f}pts/trade, "
                  f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}], p={res.p_value:.4f}")

        print(f"  Long vs. short signals: {int((trades['side']==1).sum())} long, "
              f"{int((trades['side']==-1).sum())} short")

        trades["year"] = pd.to_datetime(trades["date"]).dt.year
        print("  Regime breakdown (gross, no cost):")
        for yr, sub in trades.groupby("year"):
            if len(sub) < 20:
                continue
            res_y = block_bootstrap_mean(list(sub["pnl_gross"].to_numpy()), block_size=1,
                                          n_bootstrap=2000, seed=0)
            print(f"    {yr}: n={len(sub)}, mean={res_y.point_estimate:+.3f}pts, p={res_y.p_value:.4f}")
        print()

    print("All checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
