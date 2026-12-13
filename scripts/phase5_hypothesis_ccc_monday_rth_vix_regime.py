"""Phase 5 -- Hypothesis CCC: Monday-RTH Effect Conditioned on VIX Regime.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_CCC_PREREGISTRATION.md`.
"""
from __future__ import annotations

from datetime import date, time

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

RTH_START = time(9, 30)
RTH_END = time(16, 0)
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
VIX_THRESHOLD = 20.0
VIX_PATH = "data/external_macro/fred_vixcls.csv"


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation combined)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    m = build_corrected_trading_date(minute)

    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["observation_date"]).dt.date
    vix = vix.sort_values("date_only")
    vix["vix_close"] = pd.to_numeric(vix["VIXCLS"], errors="coerce")
    vix_by_date = vix.dropna(subset=["vix_close"]).set_index("date_only")["vix_close"]

    trading_dates = sorted(m["trading_date"].unique())
    idx_by_date = {d: i for i, d in enumerate(trading_dates)}

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    events = []
    for d, day_bars in sorted(rth_by_date.items()):
        if d.weekday() != 0 or len(day_bars) < 30:
            continue
        i = idx_by_date.get(d)
        if i is None or i < 1:
            continue
        prior_day = trading_dates[i - 1]
        vix_val = vix_by_date.get(prior_day)
        if vix_val is None:
            continue
        rth_open = day_bars["open"].iloc[0]
        rth_close = day_bars["close"].iloc[-1]
        events.append({"date": d, "vix": vix_val, "rth_component": rth_close - rth_open})

    ev = pd.DataFrame(events)
    print(f"Monday events with a valid prior-day VIX: {len(ev)}")

    high = ev[ev["vix"] >= VIX_THRESHOLD]
    low = ev[ev["vix"] < VIX_THRESHOLD]
    print(f"High-VIX (>= {VIX_THRESHOLD}) group: n={len(high)}   Low-VIX (< {VIX_THRESHOLD}) group: n={len(low)}")

    res_high = block_bootstrap_mean(high["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    res_low = block_bootstrap_mean(low["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)

    def decision(res):
        sig = res.p_value < ALPHA
        mat = abs(res.point_estimate) > MATERIALITY_FLOOR
        return sig and mat

    print("\n" + "=" * 78)
    print("HYPOTHESIS CCC RESULT: Monday-RTH effect, conditioned on VIX regime")
    print("=" * 78)
    print(f"High-VIX: n={len(high)}, mean={res_high.point_estimate:+.4f} pts, p={res_high.p_value:.4f}, "
          f"CI=[{res_high.ci_low:+.2f},{res_high.ci_high:+.2f}] -> {'SUPPORTED' if decision(res_high) else 'NOT SUPPORTED'}")
    print(f"Low-VIX:  n={len(low)}, mean={res_low.point_estimate:+.4f} pts, p={res_low.p_value:.4f}, "
          f"CI=[{res_low.ci_low:+.2f},{res_low.ci_high:+.2f}] -> {'SUPPORTED' if decision(res_low) else 'NOT SUPPORTED'}")

    trial = log_trial(
        hypothesis_id="H_CCC_monday_rth_vix_regime",
        description="Monday-RTH effect split by prior-day VIX regime (>=20 elevated vs <20 calm, industry-"
                    "standard threshold, not data-derived) -- multi-timeframe regime-conditioning check",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "vix_threshold": VIX_THRESHOLD},
        fold_or_split="2020-2024 combined (dev+validation)",
        phase="6",
        n_bets=len(high),
        sharpe_ratio=None,
        return_series=high["rth_component"].tolist(),
        return_series_horizon="monday_rth_component_high_vix",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
