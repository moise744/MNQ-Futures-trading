"""FX Macro Nowcasting Program -- NFCI as a genuinely untouched USD-side
candidate (Session 7's own standing open item). Budget-free Discovery-
phase screen -- NOT a pre-registered hypothesis, no variant budget
consumed (RESEARCH_RULES.md Part I Sec 14/Part II Sec II.12).

Distinct from every prior use of NFCI on this project: the archived
pre-pivot document's own Hypothesis LLLLLLL (v17.469) tested NFCI's
week-over-week change against MNQ's own forward RTH range (a magnitude
target on a different instrument entirely) and found it NOT SUPPORTED
(dev pass, validation fade). Testing NFCI against an FX pair is not a
reopening of that closed MNQ result (RESEARCH_RULES.md Part II Sec 13: "starting
research on a new instrument... is never itself a reopening of anything
closed under a prior one") -- genuinely fresh territory.

Mechanism, with a named loser (RESEARCH_RULES.md Part II Sec II.6): NFCI rising
(financial conditions tightening) signals broad risk-off pressure. Yen-
funded carry trades are structurally the most exposed position to this
regime -- when conditions tighten, carry traders (the "loser," forced/
liquidating) unwind JPY-funded positions, buying back JPY and pushing
USD/JPY down. Predicted sign: NEGATIVE (NFCI up -> USD/JPY down).

Publication lag: verified via search -- NFCI is released every Wednesday
at 8:30am ET, covering data through the prior Friday, a genuine fixed
5-day lag (same schedule pattern as EIA's own weekly release, Session 2).

Disclosed limitation: FRED's own NFCI series is the REVISED series, not a
point-in-time vintage (unlike EUR's own ifo vintage matrix, Session 6) --
the most recent 2-3 weekly readings can be revised after first
publication (confirmed via search), so this test uses information that
may not exactly match what was originally published in real time. A
modest, disclosed no-lookahead caveat, not corrected here.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "usdjpy"
NFCI_CSV = "data/external_macro/fred_nfci.csv"
BLOCK_SIZE = 4
PUBLICATION_LAG_DAYS = 5

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"

HORIZONS_DAYS = [1, 5, 10]


def load_nfci() -> pd.DataFrame:
    df = pd.read_csv(NFCI_CSV)
    df.columns = ["obs_date", "nfci"]
    df["obs_date"] = pd.to_datetime(df["obs_date"])
    df = df.dropna(subset=["obs_date", "nfci"]).sort_values("obs_date").reset_index(drop=True)
    df["publish_date"] = df["obs_date"] + pd.Timedelta(days=PUBLICATION_LAG_DAYS)
    df["nfci_wow_change"] = df["nfci"].diff()
    return df.dropna(subset=["nfci_wow_change"]).reset_index(drop=True)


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


def run_block(nfci_block: pd.DataFrame, daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    xs = nfci_block["nfci_wow_change"].to_numpy()
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, nfci_block["publish_date"], h)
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
    nfci = load_nfci()
    print(f"NFCI weekly series: {len(nfci)} week-over-week obs, "
          f"{nfci['obs_date'].min().date()} .. {nfci['obs_date'].max().date()}")
    print(f"Publication-lag model: publish_date = obs_date + {PUBLICATION_LAG_DAYS}d "
          f"(Chicago Fed's own fixed Wednesday release schedule)")

    dev_nfci = nfci[(nfci["obs_date"] >= DEV_START) & (nfci["obs_date"] <= DEV_END)]
    val_nfci = nfci[(nfci["obs_date"] >= VAL_START) & (nfci["obs_date"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2022-01-31")
    val_daily = build_daily(VAL_START, "2025-01-31")

    run_block(dev_nfci, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_weekly={len(dev_nfci)}")
    run_block(val_nfci, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_weekly={len(val_nfci)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: NEGATIVE (NFCI tightening -> carry-trade unwind -> JPY strengthens -> USD/JPY")
    print("falls). A correctly-signed, significant dev-block correlation surviving into validation would be")
    print("the first genuine sign this candidate carries real forward-predictive content for USD/JPY -- still")
    print("short of a formal hypothesis, which would require pre-registration BEFORE this exact result was")
    print("seen (RESEARCH_RULES.md Part II Sec II.12).")


if __name__ == "__main__":
    main()
