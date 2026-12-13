"""FX Macro Nowcasting Program -- a second relative-strength pilot, testing
whether the EUR/USD result (Germany vs. USA, `eurusd_germany_vs_usa_
relative_strength_evidence_gathering.py`) generalizes to a different pair,
or was specific to that one construction. Japan's own economic trend
(OECD-harmonized business confidence composite) vs. the US's own CFNAI
trend, predicting USD/JPY.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed. Directly relevant because USD/JPY is the ONE pair
on this track with any variant budget remaining (2 of 50, held in reserve
per the owner's own explicit instruction for "a genuinely well-motivated
candidate") -- this screen itself spends nothing; it only establishes
whether the relative-strength framing looks promising enough here to be
worth that reserve, a decision left to the owner, not made here.

DISCLOSED DATA LIMITATION, up front: no bulk CSV/Excel time series was
found for Japan's own primary source (the Cabinet Office's Economy
Watchers Survey -- individual monthly PDFs only, no bulk download,
confirmed via direct page fetch). Substituted with OECD's own harmonized
business-confidence composite for Japan (`OECD/MEI/JPN.BSCICP03.IXNSA.M`
via DBnomics), which is REAL but genuinely STALE -- last observation
2023-12, not current to today. This forces a materially older validation
window than the EUR/USD pilot's own (through 2023 instead of through
2025/2026) -- disclosed as a real limitation, not glossed over.

Mechanism, named loser (Part II Sec II.6): if Japan's own economic trend
outperforms the US's own, JPY-funded positions structurally net short JPY
(the "loser," forced/liquidating) are pressured to cover as the yen's own
relative fundamental case strengthens. Predicted sign: NEGATIVE (Japan
trend outperforming US trend -> JPY strengthens -> USD/JPY falls, since
USD/JPY is quoted as JPY-per-USD).
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "usdjpy"
JAPAN_JSON = "data/jpy_business_confidence/oecd_japan_business_confidence_dbnomics.json"
CFNAI_CSV = "data/external_macro/fred_cfnai.csv"
BLOCK_SIZE = 4
CFNAI_PUBLICATION_LAG_DAYS = 25
MIN_HISTORY = 24

DEV_START, DEV_END = "2008-01-01", "2016-12-31"
VAL_START, VAL_END = "2017-01-01", "2023-12-31"

HORIZONS_DAYS = [1, 5, 10, 20]


def load_japan() -> pd.DataFrame:
    with open(JAPAN_JSON, encoding="utf-8") as f:
        d = json.load(f)
    doc = d["series"]["docs"][0]
    periods = doc["period"]
    values = doc["value"]
    df = pd.DataFrame({"month": pd.to_datetime(periods).to_period("M").to_timestamp(), "japan_bci": values})
    df = df.sort_values("month").reset_index(drop=True)
    df["japan_change"] = df["japan_bci"].diff()
    return df


def load_cfnai() -> pd.DataFrame:
    df = pd.read_csv(CFNAI_CSV)
    df.columns = ["obs_date", "cfnai"]
    df["month"] = pd.to_datetime(df["obs_date"]).dt.to_period("M").dt.to_timestamp()
    df["cfnai_change"] = df["cfnai"].diff()
    return df[["month", "cfnai_change"]]


def build_relative_signal() -> pd.DataFrame:
    japan = load_japan()
    cfnai = load_cfnai()
    merged = pd.merge(japan, cfnai, on="month", how="inner").dropna(subset=["japan_change", "cfnai_change"])
    merged = merged.sort_values("month").reset_index(drop=True)

    japan_z, cfnai_z = [], []
    for i in range(len(merged)):
        if i < MIN_HISTORY:
            japan_z.append(np.nan)
            cfnai_z.append(np.nan)
            continue
        past_japan = merged["japan_change"].iloc[:i]
        past_cfnai = merged["cfnai_change"].iloc[:i]
        japan_z.append((merged["japan_change"].iloc[i] - past_japan.mean()) / past_japan.std())
        cfnai_z.append((merged["cfnai_change"].iloc[i] - past_cfnai.mean()) / past_cfnai.std())
    merged["japan_z"] = japan_z
    merged["cfnai_z"] = cfnai_z
    merged["relative_strength"] = merged["japan_z"] - merged["cfnai_z"]
    merged["publish_date"] = merged["month"] + pd.Timedelta(days=CFNAI_PUBLICATION_LAG_DAYS + 30)
    return merged.dropna(subset=["relative_strength"]).reset_index(drop=True)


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
    xs = sig_block["relative_strength"].to_numpy()
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, sig_block["publish_date"], h)
        paired = [(x, y) for x, y in zip(xs, fwd) if not np.isnan(y)]
        if len(paired) < 15:
            print(f"  horizon={h}d: too few paired obs (n={len(paired)}), skipping")
            continue
        xp = [p[0] for p in paired]
        yp = [p[1] for p in paired]
        res = block_bootstrap_correlation(xp, yp, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
        sign_note = "correctly-signed(-)" if res.point_estimate < 0 else "WRONG-signed(+)"
        print(f"  horizon={h}d: n={len(paired)}, r={res.point_estimate:+.4f} [{sign_note}], "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    sig = build_relative_signal()
    print(f"Japan-vs-USA relative-strength signal: {len(sig)} monthly obs, "
          f"{sig['month'].min().date()} .. {sig['month'].max().date()}")
    print("DISCLOSED: Japan side is OECD's own harmonized composite (DBnomics mirror), STALE through 2023-12 "
          "-- no bulk CSV found for the Cabinet Office's own primary Economy Watchers Survey (PDF-only).")

    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2017-06-30")
    val_daily = build_daily(VAL_START, "2024-06-30")

    run_block(dev, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_monthly={len(dev)}")
    run_block(val, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_monthly={len(val)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: NEGATIVE (Japan's own trend outperforming the US's own trend -> JPY strengthens ->")
    print("USD/JPY falls). Tests whether the EUR/USD relative-strength result generalizes to a second pair,")
    print("or was specific to that one construction. USD/JPY has 2 of 50 variant-budget slots still held in")
    print("reserve -- this screen spends none of it; any decision to spend it is the owner's own to make.")


if __name__ == "__main__":
    main()
