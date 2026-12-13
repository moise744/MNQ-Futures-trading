"""FX Macro Nowcasting Program -- a genuinely different UK consumer-
activity data type from the one already tested (Revolut card-spending
value, Session 4/GBP-vs-USD forward-correlation screen, closed as a null):
ONS retail FOOTFALL -- physical foot-traffic counts, not spending value.
Named as a complementary lead in Session 4's own report, never pursued
until now.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed.

DISCLOSED LIMITATION, learned directly from the EUR/GBP relative-strength
pilot's own underpowering (Session/pilot: Germany vs UK): this series only
starts July 2024 (112 weekly observations as of the most recent edition),
too short for a genuine dev/validation split (the EUR/GBP pilot's own
24-month burn-in against similarly-short UK data left only n=11). This
screen therefore uses a SINGLE block across the full available history,
disclosed explicitly as a Discovery-phase characterization, not a formal
dev/validation test -- any result here is preliminary by construction, not
merely by small-sample noise.

Mechanism, named loser (Part II Sec II.6): footfall captures physical
consumer activity distinct from spending VALUE (Revolut) -- a genuine
signal of in-person retail engagement that could diverge from card-spend
value (e.g. online-shift effects, browsing-without-buying). Predicted
sign: POSITIVE (footfall up -> GBP strengthens -> GBP/USD rises).
"""
from __future__ import annotations

import numpy as np
import openpyxl
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "gbpusd"
FOOTFALL_XLSX = "data/gbp_footfall/ons_footfall_2026-08-27.xlsx"
FOOTFALL_SHEET = "1.Weekly by region"
PUBLICATION_LAG_DAYS = 4
BLOCK_SIZE = 4
HORIZONS_DAYS = [1, 5, 10]


def load_footfall() -> pd.DataFrame:
    wb = openpyxl.load_workbook(FOOTFALL_XLSX, data_only=True)
    ws = wb[FOOTFALL_SHEET]
    rows = [r for r in ws.iter_rows(min_row=6, values_only=True) if r[0] is not None]
    df = pd.DataFrame({"week_end": [r[0] for r in rows], "uk_total": [r[1] for r in rows]})
    df["uk_total"] = pd.to_numeric(df["uk_total"], errors="coerce")
    df = df.dropna(subset=["uk_total"]).sort_values("week_end").reset_index(drop=True)
    df["footfall_change"] = df["uk_total"].diff()
    df["publish_date"] = df["week_end"] + pd.Timedelta(days=PUBLICATION_LAG_DAYS)
    return df.dropna(subset=["footfall_change"]).reset_index(drop=True)


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def forward_return_after_publish(daily: pd.DataFrame, publish_dates: pd.Series, horizon_days: int) -> list:
    dates = daily["date_only"].tolist()
    closes = daily["close"].to_numpy()
    n = len(daily)
    results = []
    for pdate in publish_dates:
        pts = pd.Timestamp(pdate).normalize()
        idx = None
        for i, d in enumerate(dates):
            if pd.Timestamp(d).normalize() >= pts:
                idx = i
                break
        if idx is None or idx + horizon_days >= n:
            results.append(np.nan)
            continue
        ret = np.log(closes[idx + horizon_days]) - np.log(closes[idx])
        results.append(ret)
    return results


def main():
    footfall = load_footfall()
    print(f"UK footfall weekly series: {len(footfall)} obs, "
          f"{footfall['week_end'].min().date()} .. {footfall['week_end'].max().date()}")
    print("DISCLOSED: series only starts Jul 2024 -- too short for a dev/validation split (the lesson from")
    print("the EUR/GBP pilot's own underpowering). SINGLE-BLOCK Discovery-phase screen only, not formal.")

    daily = build_daily("2024-06-01", "2026-08-31")
    xs = footfall["footfall_change"].to_numpy()

    print(f"\n{'=' * 78}\nFootfall change vs forward GBP/USD return, single block\n{'=' * 78}")
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, footfall["publish_date"], h)
        paired = [(x, y) for x, y in zip(xs, fwd) if not np.isnan(y)]
        if len(paired) < 15:
            print(f"  horizon={h}d: too few paired obs (n={len(paired)}), skipping")
            continue
        xp = [p[0] for p in paired]
        yp = [p[1] for p in paired]
        res = block_bootstrap_correlation(xp, yp, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
        sign_note = "correctly-signed(+)" if res.point_estimate > 0 else "WRONG-signed(-)"
        print(f"  horizon={h}d: n={len(paired)}, r={res.point_estimate:+.4f} [{sign_note}], "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE. A genuinely different UK data type (physical footfall, not spend value)")
    print("-- but on a short, single-block sample. Preliminary by construction, not a claim either way.")


if __name__ == "__main__":
    main()
