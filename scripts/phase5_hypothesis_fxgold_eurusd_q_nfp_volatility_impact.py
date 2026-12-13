"""FX & XAU/USD track, EUR/USD Phase 5 -- Hypothesis Q: NFP release-day
volatility impact.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_Q_PREREGISTRATION.md`. Closes a
genuine gap (EUR/USD and GBP/USD were never tested for NFP's own
scheduled-event magnitude/impact -- only USD/JPY was, Hypothesis O).
Mirrors USD/JPY-O's own construction exactly, same non-directional
positive-sign convention (no quoting-convention flip needed).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_eurusd_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "eurusd"
BLOCK_SIZE = 5
NFP_CSV = "data/external_macro/nfp_release_dates.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def two_day_abs_reaction(daily: pd.DataFrame, event_dates: pd.Series) -> tuple[list, list]:
    """For each event date, the abs log return from that day's open to the
    close 2 trading days later. Returns (event_group, ordinary_group)."""
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)

    event_set = set(pd.to_datetime(event_dates).dt.normalize())
    event_vals, ordinary_vals = [], []
    for i in range(n - 2):
        d0 = pd.Timestamp(dates[i]).normalize()
        reaction = abs(np.log(closes[i + 2]) - np.log(opens[i]))
        if d0 in event_set:
            event_vals.append(reaction)
        else:
            ordinary_vals.append(reaction)
    return event_vals, ordinary_vals


def run_gate(daily: pd.DataFrame, nfp_dates: pd.Series, label: str):
    event_vals, ordinary_vals = two_day_abs_reaction(daily, nfp_dates)
    res = block_bootstrap_difference(
        event_vals, ordinary_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  NFP days: n={len(event_vals)}, mean |2d reaction|={np.mean(event_vals):.6f}")
    print(f"  Ordinary days: n={len(ordinary_vals)}, mean |2d reaction|={np.mean(ordinary_vals):.6f}")
    print(f"  Difference (NFP - ordinary): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res


def main():
    nfp = pd.read_csv(NFP_CSV)
    nfp["release_date"] = pd.to_datetime(nfp["release_date"])
    print(f"NFP calendar: {len(nfp)} releases, {nfp['release_date'].min().date()} .. "
          f"{nfp['release_date'].max().date()}")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_daily = build_daily(DEV_START, DEV_END)
    dev_nfp = nfp[(nfp["release_date"] >= DEV_START) & (nfp["release_date"] <= DEV_END)]["release_date"]
    dev_res = run_gate(dev_daily, dev_nfp, "Development 2008-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_daily = build_daily(VAL_START, VAL_END)
    val_nfp = nfp[(nfp["release_date"] >= VAL_START) & (nfp["release_date"] <= VAL_END)]["release_date"]
    val_res = run_gate(val_daily, val_nfp, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_EURUSD_Q RESULT: NFP release-day volatility impact")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.6f}, p={dev_res.p_value:.4f}")
    print(f"Val:  diff={val_res.point_estimate:+.6f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_EURUSD_Q {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    dev_event_vals, dev_ordinary_vals = two_day_abs_reaction(dev_daily, dev_nfp)
    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_Q_nfp_volatility_impact",
        description="NFP release day vs ordinary day, |2-day price reaction|, block_bootstrap_difference -- "
                    "mirrors USD/JPY-O exactly, closes a genuine gap (EUR/USD and GBP/USD never tested for "
                    "NFP's own scheduled-event magnitude/impact), raw-edge magnitude test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive", "block_size": BLOCK_SIZE,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=len(dev_event_vals) + len(dev_ordinary_vals),
        sharpe_ratio=None,
        return_series=dev_event_vals + dev_ordinary_vals,
        return_series_horizon="2d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
