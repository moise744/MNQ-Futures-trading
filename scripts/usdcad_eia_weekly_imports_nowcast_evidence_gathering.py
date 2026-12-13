"""FX Macro Nowcasting Program -- CAD Session 2's own long-named priority
next step, finally unblocked now that the full USD/CAD price history is
compiled (2003-2026): a budget-free Discovery-phase screen of EIA's weekly
"US Imports from Canada of Crude Oil" series against forward USD/CAD
returns.

NOT a pre-registered hypothesis -- RESEARCH_RULES.md Part I Sec 14/Part II Sec
II.12 Discovery-vs-Validation separation. No variant budget consumed.

Publication-lag handling: EIA's Weekly Petroleum Status Report is released
every Wednesday at 10:30am ET, covering data through the Friday of the
prior week (confirmed directly from the file's own "Info" sheet: latest
observation 2026-08-21 [a Friday], file last-updated 2026-08-26 [the
following Wednesday] -- a real, dependable 5-day publication lag, tighter
than this project's own earlier ~12-day estimate, which measured lag
relative to an arbitrary query date rather than the true fixed release
schedule). Each observation's own "publicly known" date is therefore
observation_date + 5 calendar days.

Mechanism (Session 2): higher US imports of Canadian crude -> stronger
Canadian export revenue/terms-of-trade -> CAD-positive -> predicted sign
NEGATIVE (import increase should coincide with USD/CAD falling, i.e. CAD
strengthening against USD).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "usdcad"
EIA_XLS = "data/cad_energy_exports/eia_weekly_us_imports_from_canada_crude_oil.xls"
BLOCK_SIZE = 4
PUBLICATION_LAG_DAYS = 5

DEV_START, DEV_END = "2010-06-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"

HORIZONS_DAYS = [1, 5, 10]


def load_eia() -> pd.DataFrame:
    xl = pd.ExcelFile(EIA_XLS)
    df = pd.read_excel(xl, sheet_name="Data 1", skiprows=2)
    df.columns = ["obs_date", "imports_kbd"]
    df["obs_date"] = pd.to_datetime(df["obs_date"])
    df = df.dropna(subset=["obs_date", "imports_kbd"]).sort_values("obs_date").reset_index(drop=True)
    df["publish_date"] = df["obs_date"] + pd.Timedelta(days=PUBLICATION_LAG_DAYS)
    df["imports_wow_change"] = df["imports_kbd"].diff()
    return df.dropna(subset=["imports_wow_change"]).reset_index(drop=True)


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def forward_return_after_publish(daily: pd.DataFrame, publish_dates: pd.Series, horizon_days: int) -> list:
    """For each publish_date, find the next USD/CAD trading day at or after
    it (the earliest day the market could react), then the close-to-close
    log return over the next `horizon_days` trading days from there."""
    dates = daily["date_only"].tolist()
    closes = daily["close"].to_numpy()
    n = len(daily)
    results = []
    for pd_ in publish_dates:
        pd_ts = pd.Timestamp(pd_).normalize()
        idx = None
        for i, d in enumerate(dates):
            if pd.Timestamp(d).normalize() >= pd_ts:
                idx = i
                break
        if idx is None or idx + horizon_days >= n:
            results.append(np.nan)
            continue
        ret = np.log(closes[idx + horizon_days]) - np.log(closes[idx])
        results.append(ret)
    return results


def run_block(eia_block: pd.DataFrame, daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    xs = eia_block["imports_wow_change"].to_numpy()
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, eia_block["publish_date"], h)
        paired = [(x, y) for x, y in zip(xs, fwd) if not np.isnan(y)]
        if len(paired) < 20:
            print(f"  horizon={h}d: too few paired obs (n={len(paired)}), skipping")
            continue
        xp = [p[0] for p in paired]
        yp = [p[1] for p in paired]
        res = block_bootstrap_correlation(xp, yp, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
        sign_note = "correctly-signed(-)" if res.point_estimate < 0 else "WRONG-signed(+)"
        print(f"  horizon={h}d: n={len(paired)}, r={res.point_estimate:+.4f} [{sign_note}], "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    eia = load_eia()
    print(f"EIA weekly series: {len(eia)} week-over-week obs, "
          f"{eia['obs_date'].min().date()} .. {eia['obs_date'].max().date()}")
    print(f"Publication-lag model: publish_date = obs_date + {PUBLICATION_LAG_DAYS}d "
          f"(EIA's own fixed Wednesday release schedule)")

    dev_eia = eia[(eia["obs_date"] >= DEV_START) & (eia["obs_date"] <= DEV_END)]
    val_eia = eia[(eia["obs_date"] >= VAL_START) & (eia["obs_date"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2022-01-31")
    val_daily = build_daily(VAL_START, "2025-01-31")

    run_block(dev_eia, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_weekly={len(dev_eia)}")
    run_block(val_eia, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_weekly={len(val_eia)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: NEGATIVE (higher Canadian crude imports by the US -> CAD strengthens -> USD/CAD")
    print("falls). A correctly-signed, significant dev-block correlation surviving into validation would be")
    print("the first genuine sign this candidate carries real forward-predictive content for USD/CAD -- still")
    print("short of a formal hypothesis, which would require pre-registration BEFORE this exact result was")
    print("seen (RESEARCH_RULES.md Part II Sec II.12) -- so any result found here can only justify formal registration")
    print("of a FRESH, identically-specified confirmatory test, never direct promotion of this exploratory run.")


if __name__ == "__main__":
    main()
