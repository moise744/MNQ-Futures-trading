"""Discovery-phase evidence-gathering: intraday half-hour momentum, from a
genuinely new, top-tier academic source not previously tested in this
project -- Gao, Han, Li & Zhou, "Market Intraday Momentum" (SSRN 2440866,
published in the Journal of Financial Economics track). Surfaced via an
owner-directed literature-search research pass, per RESEARCH_RULES.md 0.15's Claims
Extraction Pipeline (confirmed via grep: only cited in passing, in another
paper's own reference list, in GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md
-- never itself tested here).

NOT the same claim as the already-closed CONDITIONAL_OVERNIGHT_REVERSAL
candidate (overnight_return -> full-session intraday_return, a "tug of war"
reversal story, disconfirmed). This is a distinct, narrower, same-direction
(momentum, not reversal) claim about the specific first and last half-hours
of the regular session:

  Claim: the FIRST half-hour return of the day (from the prior day's cash
  close to 10:00am ET, capturing overnight information digestion) POSITIVELY
  predicts the LAST half-hour return (15:30-16:00pm ET), on SPY 1993-2013.
  The paper's own footnote 2 states the result is similar using S&P 500
  futures directly -- i.e., this has independent prior evidence in a futures
  market, not just an ETF, which is exactly the kind of corroboration this
  project's source hierarchy (0.12) treats as meaningfully strengthening a
  candidate before it's even tested here.

Mechanism / named loser (0.6): two complementary stories from the paper --
(1) Bogousslavsky (2016) infrequent-portfolio-rebalancing: some institutions
rebalance in the first half hour, others in the last, both trading in the
same direction as the day's initial information shock; (2) late-informed
traders who are slow to process the morning's news trade near the close (to
avoid overnight risk, and to use the close's high liquidity) in the same
direction as that information. Named loser in either story: market makers
providing liquidity to this late, correlated flow without pricing in that
it is directionally informed by the morning's move, and/or the passive
capital on the other side of end-of-day/closing-auction rebalancing flow.

Natural timeframe (0.16): session dynamics / institutional rebalancing --
minutes to hours. This is a genuinely intraday-tradeable candidate if it
survives, unlike H_S's 5-day hold.

Data: MNQ's own already-owned 1-minute OHLCV, 2020-2023 development block
(same window as every other Discovery-phase screen this session). Session
boundaries follow the exact 09:30/16:00 ET cash-session convention already
established in overnight_intraday_reversal_evidence_gathering.py /
Hypothesis Q, for direct methodological consistency (0.11) -- this project's
own MNQ data trades nearly 24h, but the paper's mechanism (institutional
rebalancing, closing-auction dynamics) is a CASH-SESSION phenomenon, so cash
RTH boundaries are the right choice, not an arbitrary one.

Not a pre-registered hypothesis test. Block-bootstrap significance
throughout (block_size=1 -- distinct trading days, no known overlapping-
window construction here, unlike weekly-cadence candidates). No decision
rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)
FIRST_HH_END = time(10, 0)
LAST_HH_START = time(15, 30)
SECOND_LAST_HH_START = time(15, 0)
N_BOOTSTRAP = 5000


def build_ny_frame(close: pd.Series) -> pd.DataFrame:
    ny_index = close.index.tz_convert("America/New_York")
    return pd.DataFrame(
        {"close": close.to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
        index=close.index,
    )


def _price_at_or_after(day_df: pd.DataFrame, t: time):
    bars = day_df.index[day_df["ny_time"] >= t]
    if len(bars) == 0:
        return None
    return day_df.loc[bars.min(), "close"]


def _price_at_or_before(day_df: pd.DataFrame, t: time):
    bars = day_df.index[day_df["ny_time"] <= t]
    if len(bars) == 0:
        return None
    return day_df.loc[bars.max(), "close"]


def compute_days(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for ny_date, day_df in frame.groupby("ny_date"):
        open_bars = day_df.index[day_df["ny_time"] >= CASH_OPEN]
        close_bars = day_df.index[day_df["ny_time"] <= CASH_CLOSE]
        if len(open_bars) == 0 or len(close_bars) == 0:
            continue
        cash_close_px = day_df.loc[close_bars.max(), "close"]
        p_10am = _price_at_or_after(day_df, FIRST_HH_END)
        p_1500 = _price_at_or_after(day_df, SECOND_LAST_HH_START)
        p_1530 = _price_at_or_after(day_df, LAST_HH_START)
        if p_10am is None or p_1500 is None or p_1530 is None:
            continue
        rows.append({
            "date": ny_date,
            "cash_close_px": cash_close_px,
            "p_10am": p_10am,
            "p_1500": p_1500,
            "p_1530": p_1530,
        })
    days = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    # r1: first half-hour return, prior day's cash close -> today's 10:00am (captures overnight
    # information digestion, exactly as GHLZ construct it -- p0,t = p13,t-1).
    days["r1"] = days["p_10am"] - days["cash_close_px"].shift(1)
    # r12: second-to-last half-hour return (15:00 -> 15:30), the paper's secondary predictor.
    days["r12"] = days["p_1530"] - days["p_1500"]
    # r13: last half-hour return (15:30 -> 16:00), the target.
    days["r13"] = days["cash_close_px"] - days["p_1530"]
    return days


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    frame = build_ny_frame(df["close"])
    days = compute_days(frame)
    days = days.dropna(subset=["r1", "r12", "r13"]).reset_index(drop=True)
    print(f"  {len(days)} usable trading days\n")

    print("=== Check 1: does r1 (first half-hour, since prior close) predict r13 (last half-hour)? "
          "GHLZ predict POSITIVE. ===")
    res1 = block_bootstrap_correlation(days["r1"].to_numpy(), days["r13"].to_numpy(),
                                        block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={len(days)}, r={res1.point_estimate:+.4f}, p={res1.p_value:.4f}, "
          f"CI=[{res1.ci_low:+.4f},{res1.ci_high:+.4f}]")
    slope, intercept, r_lin, p_lin, se = stats.linregress(days["r1"], days["r13"])
    r2 = r_lin ** 2
    print(f"  OLS: slope={slope:+.4f}, R^2={r2:.4f} (paper's own SPY R^2 was 1.6%)")

    print("\n=== Check 2: does r12 (second-to-last half-hour) ALSO predict r13, and does adding it "
          "to r1 improve the joint fit (as the paper found)? ===")
    res2 = block_bootstrap_correlation(days["r12"].to_numpy(), days["r13"].to_numpy(),
                                        block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  r12 alone: r={res2.point_estimate:+.4f}, p={res2.p_value:.4f}")
    import statsmodels.api as sm
    X = sm.add_constant(days[["r1", "r12"]])
    model = sm.OLS(days["r13"], X).fit()
    print(f"  Joint OLS: r1 coef={model.params['r1']:+.4f} (p={model.pvalues['r1']:.4f}), "
          f"r12 coef={model.params['r12']:+.4f} (p={model.pvalues['r12']:.4f}), "
          f"joint R^2={model.rsquared:.4f}")

    print("\n=== Check 3: economic significance -- a timing rule using sign(r1) to trade the last "
          "half-hour (long if r1>0, short if r1<0, enter at 15:30, exit at 16:00) ===")
    side = np.sign(days["r1"])
    pnl = (side * days["r13"]).to_numpy()
    pnl_valid = pnl[side != 0]
    res3 = block_bootstrap_mean(list(pnl_valid), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={res3.n_observations}, mean P&L={res3.point_estimate:+.3f}pts/trade, "
          f"CI=[{res3.ci_low:+.3f},{res3.ci_high:+.3f}], p={res3.p_value:.4f}")
    baseline_r13 = days["r13"].mean()
    print(f"  (baseline, unconditional mean r13 = {baseline_r13:+.3f}pts/day, for comparison)")

    print("\n=== Check 4: regime breakdown by year ===")
    days["year"] = pd.to_datetime(days["date"]).dt.year
    for yr, sub in days.groupby("year"):
        if len(sub) < 30:
            continue
        r_y, p_y = stats.pearsonr(sub["r1"], sub["r13"])
        print(f"  {yr}: n={len(sub)}, r={r_y:+.4f}, p={p_y:.4f}")

    print("\n=== Check 5: volatility-conditioning -- does predictability rise on high-|r1| days, "
          "as the paper's own finding predicts (stronger on more volatile days)? ===")
    threshold = days["r1"].abs().quantile(0.75)
    high_vol = days[days["r1"].abs() >= threshold]
    r_hv, p_hv = stats.pearsonr(high_vol["r1"], high_vol["r13"])
    print(f"  Top-quartile |r1| (n={len(high_vol)}): r={r_hv:+.4f}, p={p_hv:.4f}")
    low_vol = days[days["r1"].abs() < threshold]
    r_lv, p_lv = stats.pearsonr(low_vol["r1"], low_vol["r13"])
    print(f"  Bottom 3 quartiles |r1| (n={len(low_vol)}): r={r_lv:+.4f}, p={p_lv:.4f}")

    print("\n=== Check 6: r12->r13 follow-up -- this is an UNPLANNED result from Check 2, a distinct, "
          "narrower claim (adjacent-half-hour momentum into the close) from GHLZ's own primary r1->r13 "
          "story, which failed Check 1. Treated as its own new candidate needing separate scrutiny "
          "(RESEARCH_RULES.md 0.19), not folded into the closed GHLZ claim. ===")
    for yr, sub in days.groupby("year"):
        if len(sub) < 30:
            continue
        r_y, p_y = stats.pearsonr(sub["r12"], sub["r13"])
        print(f"  {yr}: n={len(sub)}, r={r_y:+.4f}, p={p_y:.4f}")
    side12 = np.sign(days["r12"])
    pnl12 = (side12 * days["r13"]).to_numpy()
    pnl12_valid = pnl12[side12 != 0]
    res6 = block_bootstrap_mean(list(pnl12_valid), block_size=1, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  Trading rule (sign(r12), enter 15:30 exit 16:00): n={res6.n_observations}, "
          f"mean P&L={res6.point_estimate:+.3f}pts/trade, CI=[{res6.ci_low:+.3f},{res6.ci_high:+.3f}], "
          f"p={res6.p_value:.4f}")
    threshold12 = days["r12"].abs().quantile(0.75)
    high12 = days[days["r12"].abs() >= threshold12]
    r_h12, p_h12 = stats.pearsonr(high12["r12"], high12["r13"])
    print(f"  Top-quartile |r12| (n={len(high12)}): r={r_h12:+.4f}, p={p_h12:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
