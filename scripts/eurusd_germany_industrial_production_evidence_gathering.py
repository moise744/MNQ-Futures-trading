"""FX Macro Nowcasting Program -- the first HARD-DATA (not survey/
sentiment) test this program has run for the EUR area. Every EUR-area
candidate characterized so far (Germany/ifo, France/INSEE, Italy/ISTAT,
Spain, Netherlands) has been a business-CONFIDENCE survey -- opinion data,
not measured economic activity. This tests Germany's own actual Industrial
Production Index (Destatis, via Eurostat's own harmonized `sts_inpr_m`
series) -- a fundamentally different data type, genuinely primary
(Destatis is Germany's own official statistical agency), and, being hard
data rather than a widely-watched sentiment survey, plausibly less
efficiently priced even at its own slower lag.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed.

Publication lag: VERIFIED directly from a dated Destatis press release
(`destatis.de/EN/Press/2026/08/PE26_279_421.html`): "Production in June
2026" published 7 August 2026 -- a genuine 38-day lag from month-end (June
30). Materially SLOWER than every survey-based EUR-area candidate this
program has found (all 0-18 days), but this is real, hard production data
from a primary government agency, not a sentiment proxy -- a genuinely
different mechanism, not a faster/slower version of the same one.

Mechanism, named loser (Part II Sec II.6): German industrial production is
a real, measured signal of manufacturing-sector strength -- a surprise
change (beyond what was already anticipated via faster survey data)
represents genuinely new information about the largest EUR-area economy's
own actual output, not merely sentiment. Participants who over-weight the
already-well-known survey data and under-weight this slower-but-harder
confirmation are the structurally slow-to-adjust counterparty. Predicted
sign: POSITIVE (production rising -> EUR/USD rises).
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "eurusd"
INDPROD_JSON = "data/eur_germany_ifo/eurostat_germany_industrial_production.json"
PUBLICATION_LAG_DAYS = 38
BLOCK_SIZE = 4
MIN_HISTORY = 24

DEV_START, DEV_END = "2008-01-01", "2018-12-31"
VAL_START, VAL_END = "2019-01-01", "2026-06-30"

HORIZONS_DAYS = [1, 5, 10, 20]


def load_indprod() -> pd.DataFrame:
    with open(INDPROD_JSON, encoding="utf-8") as f:
        d = json.load(f)
    dims = d["dimension"]
    time_dim = dims["time"]["category"]
    time_index = time_dim["index"]
    idx_to_code = {v: k for k, v in time_index.items()}
    values = d["value"]
    items = sorted(((int(k), v) for k, v in values.items()), key=lambda x: x[0])
    df = pd.DataFrame({
        "month": pd.to_datetime([idx_to_code[i] for i, _ in items], format="%Y-%m").to_period("M").to_timestamp(),
        "indprod": [v for _, v in items],
    }).sort_values("month").reset_index(drop=True)
    df["indprod_change"] = df["indprod"].pct_change()
    return df[["month", "indprod_change"]]


def expanding_zscore(series: pd.Series, min_history: int) -> list:
    z = []
    for i in range(len(series)):
        if i < min_history:
            z.append(np.nan)
            continue
        past = series.iloc[:i]
        z.append((series.iloc[i] - past.mean()) / past.std())
    return z


def build_signal() -> pd.DataFrame:
    df = load_indprod()
    df["indprod_z"] = expanding_zscore(df["indprod_change"], MIN_HISTORY)
    df["publish_date"] = df["month"] + pd.offsets.MonthEnd(0) + pd.Timedelta(days=PUBLICATION_LAG_DAYS)
    return df.dropna(subset=["indprod_z"]).reset_index(drop=True)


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


def run_block(sig_block: pd.DataFrame, daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    xs = sig_block["indprod_z"].to_numpy()
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, sig_block["publish_date"], h)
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


def main():
    sig = build_signal()
    print(f"Germany industrial production (Eurostat sts_inpr_m): {len(sig)} monthly obs, "
          f"{sig['month'].min().date()} .. {sig['month'].max().date()}")
    print(f"Publication lag: VERIFIED 38 days (Destatis press release, June 2026 data published Aug 7 2026).")
    print("The FIRST hard-data (not survey/sentiment) EUR-area test this program has run.")

    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2019-06-30")
    val_daily = build_daily(VAL_START, "2026-08-31")

    run_block(dev, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_monthly={len(dev)}")
    run_block(val, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_monthly={len(val)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE (production up -> EUR/USD rises). A genuinely different mechanism from")
    print("every prior EUR-area candidate (all business-confidence surveys) -- slower (38d lag) but hard data")
    print("from a primary government agency, not a widely-watched sentiment proxy.")


if __name__ == "__main__":
    main()
