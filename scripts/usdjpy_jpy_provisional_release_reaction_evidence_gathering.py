"""FX Macro Nowcasting Program -- Session 3 (JPY) direct follow-up: the
"already priced" check (RESEARCH_RULES.md Part I Sec 5.4) for Japan Customs' own
provisional trade-release calendar.

Budget-free Discovery-phase evidence-gathering (RESEARCH_RULES.md Part I Sec 17,
Part II Sec 12/13/II.12 Discovery-vs-Validation separation) -- NOT a
pre-registered hypothesis, NOT logged against any variant budget. The
question: does USD/JPY show a measurable, distinguishable-from-noise price
reaction specifically on/around Japan Customs' own provisional "First 10/20
Days" trade-release dates, using the 107-release calendar built in Session
3 (`data/jpy_trade_stats/japan_customs_provisional_release_calendar.csv`)?

Reuses the already-established |2-day abs log reaction| vs. ordinary-day
magnitude-comparison methodology (block_bootstrap_difference), the same
construction already used for Hypotheses I/O/GG on this track (RESEARCH_RULES.md
II.8 -- reuse existing infrastructure, do not rebuild). This is a magnitude
question, not a directional one: no predicted sign, since the point is
simply "is this release type moving the market at all, or is the earliness
this project found in Session 3 already-priced/ignored by the time it could
be acted on."

Two release-type subsets (10-day, 20-day) are checked separately, since the
20-day release covers two-thirds of the reference month and could plausibly
carry more information than the 10-day one -- disclosed as a genuinely
two-sided open question, not assumed either way before running.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample

SYMBOL = "usdjpy"
BLOCK_SIZE = 5
CALENDAR_CSV = "data/jpy_trade_stats/japan_customs_provisional_release_calendar.csv"

# The calendar spans Jan 2021 - Aug 2026; USD/JPY corpus covers 2008-2026.
# Use the calendar's own full available span -- no dev/validation split
# needed for a pure Discovery-phase "does a reaction exist at all" check.
START, END = "2020-12-01", "2026-08-31"


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def nearest_trading_day_at_or_after(target: pd.Timestamp, trading_dates: list) -> pd.Timestamp | None:
    """Japan Customs release dates are Japan business days; USD/JPY trades
    continuously except weekends, so almost every release date should
    already be a trading day -- but map forward defensively in case a
    release lands on a corpus gap (e.g. a rare global holiday thinness)."""
    for d in trading_dates:
        if d >= target:
            return d
    return None


def two_day_abs_reaction(daily: pd.DataFrame, event_dates: set) -> tuple[list, list]:
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)
    event_vals, ordinary_vals = [], []
    for i in range(n - 2):
        d0 = pd.Timestamp(dates[i]).normalize()
        reaction = abs(np.log(closes[i + 2]) - np.log(opens[i]))
        if d0 in event_dates:
            event_vals.append(reaction)
        else:
            ordinary_vals.append(reaction)
    return event_vals, ordinary_vals


def run_check(daily: pd.DataFrame, event_dates: set, label: str):
    event_vals, ordinary_vals = two_day_abs_reaction(daily, event_dates)
    if len(event_vals) < 5:
        print(f"\n--- {label} --- too few matched events (n={len(event_vals)}), skipping formal test")
        return None
    res = block_bootstrap_difference(
        event_vals, ordinary_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  Release days: n={len(event_vals)}, mean |2d reaction|={np.mean(event_vals):.6f}")
    print(f"  Ordinary days: n={len(ordinary_vals)}, mean |2d reaction|={np.mean(ordinary_vals):.6f}")
    print(f"  Difference (release - ordinary): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res


def main():
    cal = pd.read_csv(CALENDAR_CSV)
    cal["release_date"] = pd.to_datetime(cal["release_date"])
    print(f"Provisional-release calendar: {len(cal)} releases, "
          f"{cal['release_date'].min().date()} .. {cal['release_date'].max().date()}")
    print(cal["period_type"].value_counts())

    daily = build_daily(START, END)
    trading_dates = daily["date_only"].tolist()

    # Map every release date to its own actual (or next) USD/JPY trading day.
    cal["trading_date"] = cal["release_date"].apply(
        lambda d: nearest_trading_day_at_or_after(pd.Timestamp(d), trading_dates)
    )
    unmapped = cal["trading_date"].isna().sum()
    if unmapped:
        print(f"\nWARNING: {unmapped} release dates could not be mapped to a trading day within corpus range.")
    cal = cal.dropna(subset=["trading_date"])
    shifted = (cal["trading_date"] != cal["release_date"].dt.normalize()).sum()
    print(f"\n{shifted} of {len(cal)} release dates required forward-mapping to the next trading day "
          f"(weekend/gap landing).")

    all_dates = set(cal["trading_date"])
    ten_day_dates = set(cal.loc[cal["period_type"] == "10d", "trading_date"])
    twenty_day_dates = set(cal.loc[cal["period_type"] == "20d", "trading_date"])

    print("\n" + "=" * 78)
    print("CHECK 1 -- ALL provisional releases (10d + 20d combined)")
    print("=" * 78)
    run_check(daily, all_dates, "All provisional releases, 2021-2026")

    print("\n" + "=" * 78)
    print("CHECK 2 -- First-10-days releases only")
    print("=" * 78)
    run_check(daily, ten_day_dates, "First-10-days releases only")

    print("\n" + "=" * 78)
    print("CHECK 3 -- First-20-days releases only (covers 2/3 of the reference month)")
    print("=" * 78)
    run_check(daily, twenty_day_dates, "First-20-days releases only")

    print("\n" + "=" * 78)
    print("Discovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Interpretation guide: a significant, elevated |2-day reaction| on release days would mean the")
    print("market DOES pay attention to this early-partial release (evidence it is not simply ignored --")
    print("but says nothing yet about whether the reaction is efficient/already-priced or exploitable).")
    print("A null result would mean the provisional release, despite genuinely leading the full monthly")
    print("statistic by ~2.5 weeks, produces no detectable market reaction of its own -- either because it")
    print("is overshadowed by the eventual full release, or because it is too partial/noisy to move price.")


if __name__ == "__main__":
    main()
