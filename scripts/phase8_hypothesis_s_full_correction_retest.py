"""Phase 8 -- FULLY corrected H_S re-test, extending the Sunday-merge fix
(`phase8_hypothesis_s_sunday_corrected_retest.py`) after a deeper check
found the SAME session-orphaning pattern also affects three identifiable
US-market-holiday evenings (the day whose OWN daytime session is closed
for the holiday, but whose evening Globex reopen -- heading into the next
real trading day -- gets stranded under the holiday's own calendar date,
exactly like Sunday's evening sliver was).

Found via a general, DATA-DRIVEN check (any corrected trading-date with
<700 one-minute bars, roughly half a normal ~1350-1400-bar day), not by
guessing dates in advance. Of 7 candidates flagged this way, THREE are
confirmed genuine session-boundary artifacts of the Sunday type -- a PURE
evening-reopen sliver (18:00-23:59 ET, zero day-session bars, because the
exchange was fully closed all day): 2022-12-26 (Christmas observed),
2023-01-02 (New Year's observed), 2023-12-25 (Christmas). These are
merged forward using the identical logic as the Sunday fix.

FOUR dates are explicitly NOT merged, and disclosed instead:
  - 2021-04-02 and 2023-04-07 (Good Friday): inspected directly -- these
    are the OPPOSITE shape from the Sunday-type bug. Bars run 00:00-09:14
    ET only (a day-session TAIL, zero evening-reopen bars), because the
    exchange closes early for the holiday and does not reopen until
    Monday. This is structurally identical to a perfectly ordinary,
    non-holiday Friday (e.g. 2022-12-23, 2022-12-30: 1020 bars,
    00:00-16:59, the same "continuation of Thursday night into Friday's
    own day session" pattern) -- just truncated earlier by the holiday
    close. An ordinary Friday is already correctly treated as its own
    trading day, never merged into Thursday; Good Friday is the same kind
    of session, only thinner. Merging it into Thursday would conflate two
    distinct sessions' closes/Value Areas into one row -- that would BE
    the bug, not the fix. Left as a genuinely thin but legitimate trading
    day, disclosed, not patched. (An earlier version of this script
    incorrectly merged these two dates forward, which silently relabeled
    the same orphaned chunk onto the following Saturday -- a non-trading
    day -- reproducing the very problem it was meant to fix, caught by
    inspecting the exact bar structure before trusting the result.)
  - 2020-01-01: the corpus's own first calendar day -- an unavoidable
    edge (no prior day exists to have "orphaned" bars from), not a bug.
  - 2020-02-28: inspected directly -- bars run 00:00-10:58 ET then stop,
    a genuine DATA GAP during the initial COVID-crash week, not a
    session-boundary duplication. Fixing this would require fabricating
    an association this data doesn't support; it is left as a real,
    somewhat-incomplete trading day and disclosed as a known limitation,
    not patched.

Diagnostic-critical, not logged against the variant budget, same
category as the Sunday-only re-test this extends.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
MIN_GAP = 5
LOW_BAR_THRESHOLD = 700  # roughly half a normal ~1350-1400-bar day -- flags candidate orphaned sessions

# Confirmed, individually-inspected genuine session-boundary artifacts (holiday evenings whose
# daytime session was closed, orphaning the evening Globex reopen under the holiday's own date) --
# the same PURE evening-reopen-sliver shape as Sunday (18:00-23:59 ET, zero day-session bars).
HOLIDAY_MERGE_DATES = {
    date(2022, 12, 26),  # Christmas observed (Dec 25 2022 was a Sunday)
    date(2023, 1, 2),    # New Year's Day observed (Jan 1 2023 was a Sunday)
    date(2023, 12, 25),  # Christmas Day
}
# Explicitly NOT merged, disclosed instead (see module docstring):
#   2021-04-02, 2023-04-07 (Good Friday -- opposite shape: a day-session TAIL with zero evening
#     bars, structurally identical to an ordinary truncated Friday, not an orphaned sliver)
#   2020-01-01 (corpus-start edge), 2020-02-28 (genuine data gap, different issue class)


def build_fully_corrected_profile(minute: pd.DataFrame) -> pd.DataFrame:
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = np.array(ny_index.date, dtype=object)
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()

    adjusted_date = ny_date.copy()
    for i in np.where(ny_weekday == 6)[0]:  # Sunday
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date

    records = []
    for day, g in m.groupby("trading_date"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1], "n_bars": len(g)})
    return pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    profile = build_fully_corrected_profile(minute)
    print(f"Total corrected daily-profile rows: {len(profile)}")

    remaining_low = profile[profile["n_bars"] < LOW_BAR_THRESHOLD]
    print(f"Remaining low-bar-count (<{LOW_BAR_THRESHOLD}) rows after the fix "
          f"(expected: 2020-01-01 corpus-start edge, 2020-02-28 genuine data gap, "
          f"2021-04-02 + 2023-04-07 Good Friday thin-but-legitimate days -- all disclosed, none merged):")
    print(remaining_low[["date_only", "n_bars"]].to_string(index=False))

    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    closes = profile["close"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(idx_by_date)

    selected, last = [], -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            selected.append(row)
            last = row["row_idx"]
    eff_sample = pd.DataFrame(selected).reset_index(drop=True)
    print(f"\nRaw breakout_down occurrences: {len(raw_sample)}; effective non-overlapping bets (FULLY CORRECTED): {len(eff_sample)}")

    s = eff_sample.dropna(subset=["fwd_ret_5d"])
    res = block_bootstrap_mean(s["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("FULLY CORRECTED CONSTRUCTION RESULT (Sunday + 3 holiday-evening merges applied)")
    print("=" * 78)
    print(f"5-day arm (effective bets): n={len(s)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_S (fully corrected) {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n" + "=" * 78)
    print("THREE-WAY COMPARISON")
    print("=" * 78)
    print(f"{'':<28}{'n':>8}{'mean':>10}{'p':>10}")
    print(f"{'ORIGINAL (published)':<28}{171:>8}{84.96:>10.2f}{0.0044:>10.4f}")
    print(f"{'Sunday-only correction':<28}{141:>8}{66.16:>10.2f}{0.0540:>10.4f}")
    print(f"{'FULLY corrected':<28}{len(s):>8}{res.point_estimate:>10.2f}{res.p_value:>10.4f}")

    print("\n=== Regime breakdown (descriptive) ===")
    s2 = s.copy()
    s2["year"] = pd.to_datetime(s2["date_only"]).dt.year
    for yr in sorted(s2["year"].unique()):
        sy = s2[s2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.2f}, p={res_y.p_value:.4f}")


if __name__ == "__main__":
    main()
