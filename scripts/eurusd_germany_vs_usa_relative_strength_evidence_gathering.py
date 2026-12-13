"""FX Macro Nowcasting Program -- the first genuine RELATIVE-STRENGTH test
this program has run, directly addressing the gap named in the Sessions
1-9 synthesis (`reports/FXGOLD_MACRO_NOWCASTING_PROGRAM_SESSION1-9_
SYNTHESIS.md`): every prior test was a standalone single-country-vs-
single-pair construction -- exactly the "good economy, buy the currency"
framing RESEARCH_RULES.md Part I Sec 6/18 warn against. This test instead asks
whether Germany's own economic trend RELATIVE TO the US's own economic
trend predicts EUR/USD, using two already-owned, independently-verified
composite indicators for each side.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed (RESEARCH_RULES.md Part I Sec 14/Part II Sec II.12).

Germany side: ifo Business Climate Index, using the VINTAGE MATRIX's own
diagonal (each reference month's own FIRST-published value) -- genuinely
point-in-time-correct, no lookahead (Session 6).

US side: CFNAI (Chicago Fed National Activity Index), a composite of ~85
US real-economy indicators, conceptually the closest already-owned
analog to ifo's own "composite economic-conditions read vs. norm"
construction, though CFNAI is a REVISED series, not a vintage matrix (a
disclosed asymmetry between the two sides -- ifo is genuinely point-in-
time-correct, CFNAI is not).

Publication-lag / joint-availability model: ifo publishes fast (within
its own reference month, Session 6); CFNAI publishes slower. VERIFIED
directly from 4 dated primary press-reports (not FRED/ALFRED, which were
unreachable when this was checked -- a genuine, disclosed transient
outage): April 2026 data released 2026-05-26 (26d after month-end); May
2026 released 2026-06-25 (25d); June 2026 released 2026-07-23 (23d); July
2026 released 2026-08-24 (24d) -- mean 24.5 days, used here as 25 days
after month-end. Since the JOINT relative-strength signal cannot be fully
formed until BOTH sides are known, CFNAI's own (slower) publish date gates
when the combined signal becomes actionable.

Mechanism, named loser (Part II Sec II.6): if Germany's own business
climate is improving faster than the US's own broader economic-activity
trend, EUR-denominated assets should look relatively more attractive on
a growth-differential basis -- market participants slow to reprice this
RELATIVE shift (rather than either country's own absolute level) are the
structurally slow-to-adjust counterparty. Predicted sign: POSITIVE (ifo
trend outperforming CFNAI trend -> EUR/USD rises).
"""
from __future__ import annotations

import numpy as np
import openpyxl
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "eurusd"
IFO_XLSX = "data/eur_germany_ifo/germany_ifo_vintage.xlsx"
CFNAI_CSV = "data/external_macro/fred_cfnai.csv"
BLOCK_SIZE = 4
CFNAI_PUBLICATION_LAG_DAYS = 25

DEV_START, DEV_END = "2008-01-01", "2018-12-31"
VAL_START, VAL_END = "2019-01-01", "2025-12-31"

HORIZONS_DAYS = [1, 5, 10, 20]


def load_ifo_diagonal() -> pd.DataFrame:
    """Extract each reference month's own FIRST-published (point-in-time-
    correct) Climate value from the vintage matrix's own diagonal."""
    wb = openpyxl.load_workbook(IFO_XLSX, data_only=True)
    ws = wb["Climate"]
    headers = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    records = []
    for r in rows:
        ref_month_str = r[0]
        if ref_month_str is None:
            continue
        first_val = next((v for v in r[1:] if v is not None), None)
        if first_val is None:
            continue
        ref_month = pd.Timestamp(ref_month_str).to_period("M").to_timestamp()
        records.append({"month": ref_month, "ifo": float(first_val)})
    df = pd.DataFrame(records).sort_values("month").reset_index(drop=True)
    df["ifo_change"] = df["ifo"].diff()
    return df


def load_cfnai() -> pd.DataFrame:
    df = pd.read_csv(CFNAI_CSV)
    df.columns = ["obs_date", "cfnai"]
    df["month"] = pd.to_datetime(df["obs_date"]).dt.to_period("M").dt.to_timestamp()
    df["cfnai_change"] = df["cfnai"].diff()
    return df[["month", "cfnai", "cfnai_change"]]


def build_relative_signal() -> pd.DataFrame:
    ifo = load_ifo_diagonal()
    cfnai = load_cfnai()
    merged = pd.merge(ifo, cfnai, on="month", how="inner").dropna(subset=["ifo_change", "cfnai_change"])
    merged = merged.sort_values("month").reset_index(drop=True)

    # Lookahead-safe EXPANDING-window z-score: at each month t, use only stats computed from
    # months < t (never the current or future observation), matching real-time availability.
    # Fixes the earlier full-sample-stats simplification disclosed in this program's own
    # relative-strength pilot report. Requires a minimum history before producing a z-score.
    MIN_HISTORY = 24
    ifo_z, cfnai_z = [], []
    for i in range(len(merged)):
        if i < MIN_HISTORY:
            ifo_z.append(np.nan)
            cfnai_z.append(np.nan)
            continue
        past_ifo = merged["ifo_change"].iloc[:i]
        past_cfnai = merged["cfnai_change"].iloc[:i]
        ifo_z.append((merged["ifo_change"].iloc[i] - past_ifo.mean()) / past_ifo.std())
        cfnai_z.append((merged["cfnai_change"].iloc[i] - past_cfnai.mean()) / past_cfnai.std())
    merged["ifo_z"] = ifo_z
    merged["cfnai_z"] = cfnai_z
    merged["relative_strength"] = merged["ifo_z"] - merged["cfnai_z"]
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
        sign_note = "correctly-signed(+)" if res.point_estimate > 0 else "WRONG-signed(-)"
        print(f"  horizon={h}d: n={len(paired)}, r={res.point_estimate:+.4f} [{sign_note}], "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    sig = build_relative_signal()
    print(f"Germany-vs-USA relative-strength signal: {len(sig)} monthly obs (after {24}-month min-history "
          f"burn-in for the lookahead-safe expanding z-score), "
          f"{sig['month'].min().date()} .. {sig['month'].max().date()}")
    print(f"ifo side: point-in-time-correct (vintage-matrix diagonal). CFNAI side: revised series "
          f"(disclosed asymmetry). Z-scoring: EXPANDING window, real-time-safe. Joint publish-date model: "
          f"month-end + {CFNAI_PUBLICATION_LAG_DAYS + 30}d (CFNAI's own slower schedule, VERIFIED from 4 "
          f"dated primary press-reports at a mean 24.5d, gates the pair).")

    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]

    dev_daily = build_daily(DEV_START, "2019-06-30")
    val_daily = build_daily(VAL_START, "2026-08-31")

    run_block(dev, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_monthly={len(dev)}")
    run_block(val, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_monthly={len(val)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE (Germany's own trend outperforming the US's own trend -> EUR/USD rises).")
    print("This is the FIRST genuinely relative (two-country differential) construction this program has")
    print("run, directly addressing the gap named in the Sessions 1-9 synthesis. A correctly-signed,")
    print("significant dev-block correlation surviving into validation would be the first sign this framing")
    print("carries content the standalone single-country tests (Sessions 3-9, all null) did not capture.")


if __name__ == "__main__":
    main()
