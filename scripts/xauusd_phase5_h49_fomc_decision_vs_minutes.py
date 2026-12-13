"""XAU/USD Phase 5 -- Hypothesis H49 (FOMC decision-day vs. corresponding
minutes-release-day price-reaction magnitude) test. Implements EXACTLY the
frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H49_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).

Construction reused verbatim (RESEARCH_RULES.md 0.11) from the FX-majors track's
own already-verified USD/JPY Hypothesis S / EUR/USD Hypothesis M / GBP/USD
Hypothesis M family (RESEARCH_RULES.md v17.186-188) -- minutes dates computed as
decision + 21 calendar days, the Fed's own modern 3-week-fixed release
policy, restricted to 2011-onward per that family's own disclosed
pre-2011 schedule incompatibility. This is the track's own final (50th)
declared trial.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import load_all_trials, log_trial

FOMC_CSV = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fomc_meeting_dates.csv"
MINUTES_LAG_DAYS = 21
DEV_START, DEV_END = "2011-01-01", "2018-12-31"
BLOCK_SIZE = 5
ALPHA = 0.05


def build_daily(start: str, end: str) -> pd.DataFrame:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "timestamp"}) \
        if daily.index.name else daily.reset_index()
    if "timestamp" not in daily.columns:
        daily = daily.rename(columns={daily.columns[0]: "timestamp"})
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.normalize()
    daily = daily.dropna(subset=["open", "close"]).sort_values("date_only").reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def two_day_reactions_for_dates(daily: pd.DataFrame, event_dates: set) -> list:
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)
    vals = []
    for i in range(n - 2):
        d0 = pd.Timestamp(dates[i]).normalize()
        if d0 in event_dates:
            vals.append(abs(np.log(closes[i + 2]) - np.log(opens[i])))
    return vals


def main():
    fomc = pd.read_csv(FOMC_CSV)
    fomc["decision_date"] = pd.to_datetime(fomc["fomc_statement_date"]).dt.normalize()
    fomc["minutes_date"] = fomc["decision_date"] + pd.Timedelta(days=MINUTES_LAG_DAYS)
    print(f"FOMC calendar: {len(fomc)} meetings total. Minutes dates = decision + {MINUTES_LAG_DAYS} days.")

    print(f"\nLoading XAU/USD {DEV_START} -> {DEV_END}, resampling to daily...")
    daily = build_daily(DEV_START, DEV_END)
    print(f"  {len(daily):,} daily bars")

    dev_fomc = fomc[(fomc["decision_date"] >= DEV_START) & (fomc["decision_date"] <= DEV_END)]
    decision_dates = set(dev_fomc["decision_date"])
    minutes_dates = set(dev_fomc["minutes_date"])
    print(f"  {len(decision_dates)} qualifying FOMC decision dates (2011-2018 minutes-rule-valid window)")

    decision_vals = two_day_reactions_for_dates(daily, decision_dates)
    minutes_vals = two_day_reactions_for_dates(daily, minutes_dates)
    print(f"  Decision-day |2d reaction|: n={len(decision_vals)}, mean={np.mean(decision_vals):.6f}")
    print(f"  Minutes-day  |2d reaction|: n={len(minutes_vals)}, mean={np.mean(minutes_vals):.6f}")

    print("\n" + "=" * 70)
    print("GATE 1 (SOLE GATE) -- difference(decision |2d reaction|, minutes |2d reaction|) -- two-sided")
    print("=" * 70)
    res = block_bootstrap_difference(
        decision_vals, minutes_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE,
        n_bootstrap=5000, seed=0,
    )
    print(f"  diff={res.point_estimate:+.6f}  CI=[{res.ci_low:+.6f}, {res.ci_high:+.6f}]  p={res.p_value:.4f}")

    significant = res.p_value < ALPHA
    correctly_signed = res.point_estimate > 0
    if not significant:
        decision, reason = "NOT SUPPORTED", f"p={res.p_value:.4f} >= 0.05"
    elif not correctly_signed:
        decision, reason = "NOT SUPPORTED (wrong-signed)", f"p={res.p_value:.4f} < 0.05 but diff is NOT positive"
    else:
        decision, reason = "SUPPORTED", f"p={res.p_value:.4f} < 0.05 and diff is positive (decision > minutes)"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    logged_series = decision_vals + minutes_vals
    trial = log_trial(
        hypothesis_id="XAU_H49_fomc_decision_vs_minutes_magnitude",
        description="FOMC decision day vs corresponding minutes-release day (decision+21 days, the Fed's own "
                    "modern 3-week-fixed release policy), |2-day price reaction|, block_bootstrap_difference "
                    "-- reuses the FX-majors track's own already-verified USD/JPY-S/EUR/USD-M/GBP/USD-M "
                    "construction verbatim (RESEARCH_RULES.md 0.11), the single most internally consistent finding "
                    "this project's FX work has produced, tested fresh on gold per RESEARCH_RULES.md 0.12's "
                    "non-transfer principle -- this track's own final (50th) declared trial",
        parameters={"alpha": ALPHA, "predicted_sign": "positive", "block_size": BLOCK_SIZE,
                     "minutes_lag_days": MINUTES_LAG_DAYS, "dev_block": f"{DEV_START}..{DEV_END}"},
        fold_or_split="development_2011_2018_minutes_rule_era",
        phase="5",
        n_bets=len(logged_series),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="2d",
    )
    print(f"\nTrial logged to reports/xauusd_variant_budget_log.jsonl (trial_id={trial.trial_id})")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    if len(logged_series) >= 3 and np.std(logged_series) > 0:
        dsr = deflated_sharpe_ratio(logged_series, trial_sharpes, n_trials=n_trials)
        print(f"  H49 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
