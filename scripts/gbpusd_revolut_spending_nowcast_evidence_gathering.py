"""FX Macro Nowcasting Program -- GBP Session 4's own named next step: a
budget-free Discovery-phase screen of the ONS "Revolut spending on debit
cards" daily consumer-spending index against forward GBP/USD returns.

NOT a pre-registered hypothesis -- RESEARCH_RULES.md Part I Sec 14/Part II Sec
II.12 Discovery-vs-Validation separation. No variant budget consumed.

Unlike JPY's own release-date-reaction test (Session 3 addendum), this
series is genuinely DAILY (a 7-day rolling average), so the natural
Discovery-phase question is not "does GBP react on release day" but "does
the underlying spending trend itself carry forward-predictive content once
it becomes public" -- avoiding the need for an exhaustive historical
release-date calendar (the blocker identified in Session 4's own "next
steps", not yet solved).

Publication-lag model: the ONS's own "real-time indicators" bulletin that
hosts this dataset is described as a WEEKLY release. The most recent
downloaded edition (27 Aug 2026, Session 4) shows its own last daily
observation (23 Aug 2026) trailing the file's own publish date by ~4 days
-- used here as the standing weekly-bulletin lag. Each week's own daily
readings are therefore treated as becoming public together, 4 days after
that week's own final day (a coarser, disclosed approximation, since only
two dated editions are available -- not a full weekly archive).

Mechanism (Session 4): higher UK card spending -> stronger consumption ->
BoE growth read strengthens -> GBP-positive -> predicted sign NEGATIVE
(spending increase should coincide with GBP/USD RISING, i.e. GBP
strengthening against USD -- note GBP/USD is quoted GBP-per-USD-base
inverted from USD/CAD's own convention, so the predicted sign here is
POSITIVE: spending up -> GBP/USD up).
"""
from __future__ import annotations

import numpy as np
import openpyxl
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample

SYMBOL = "gbpusd"
XLSX_PATH = "data/gbp_consumer_spending/ons_revolut_spending_edition_2026-08-27.xlsx"
SHEET = "1.Spending by Sector NSA"
BLOCK_SIZE = 4
PUBLICATION_LAG_DAYS = 4

DEV_START, DEV_END = "2020-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"

HORIZONS_DAYS = [1, 5, 10]


def load_revolut_daily() -> pd.DataFrame:
    wb = openpyxl.load_workbook(XLSX_PATH, data_only=True)
    ws = wb[SHEET]
    rows = [r for r in ws.iter_rows(min_row=6, values_only=True) if r[0] is not None]
    df = pd.DataFrame(rows, columns=[
        "date_str", "total", "entertainment", "groceries", "health", "restaurants",
        "services", "shopping", "transport", "travel", "utilities",
    ])
    df["date"] = pd.to_datetime(df["date_str"], format="%d %b %Y")
    df["total"] = pd.to_numeric(df["total"], errors="coerce")
    df = df.dropna(subset=["total"]).sort_values("date").reset_index(drop=True)
    return df[["date", "total"]]


def build_weekly(daily_spend: pd.DataFrame) -> pd.DataFrame:
    s = daily_spend.set_index("date")["total"]
    weekly = s.resample("W-SUN").last().dropna()
    weekly_df = weekly.reset_index()
    weekly_df.columns = ["week_end", "total"]
    weekly_df["wow_change"] = weekly_df["total"].diff()
    weekly_df["publish_date"] = weekly_df["week_end"] + pd.Timedelta(days=PUBLICATION_LAG_DAYS)
    return weekly_df.dropna(subset=["wow_change"]).reset_index(drop=True)


def build_daily_fx(start: str, end: str) -> pd.DataFrame:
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


def run_block(weekly_block: pd.DataFrame, daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    xs = weekly_block["wow_change"].to_numpy()
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, weekly_block["publish_date"], h)
        paired = [(x, y) for x, y in zip(xs, fwd) if not np.isnan(y)]
        if len(paired) < 20:
            print(f"  horizon={h}d: too few paired obs (n={len(paired)}), skipping")
            continue
        xp = [p[0] for p in paired]
        yp = [p[1] for p in paired]
        res = block_bootstrap_correlation(xp, yp, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
        sign_note = "correctly-signed(+)" if res.point_estimate > 0 else "WRONG-signed(-)"
        print(f"  horizon={h}d: n={len(paired)}, r={res.point_estimate:+.4f} [{sign_note}], "
              f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    daily_spend = load_revolut_daily()
    print(f"Revolut daily spending: {len(daily_spend)} obs, "
          f"{daily_spend['date'].min().date()} .. {daily_spend['date'].max().date()}")
    weekly = build_weekly(daily_spend)
    print(f"Resampled to {len(weekly)} weekly obs. Publication-lag model: publish_date = week_end + "
          f"{PUBLICATION_LAG_DAYS}d (ONS's own weekly bulletin cadence, approximated from the single most "
          f"recent dated edition -- not a full weekly release archive).")

    dev_weekly = weekly[(weekly["week_end"] >= DEV_START) & (weekly["week_end"] <= DEV_END)]
    val_weekly = weekly[(weekly["week_end"] >= VAL_START) & (weekly["week_end"] <= VAL_END)]

    dev_daily = build_daily_fx(DEV_START, "2022-01-31")
    val_daily = build_daily_fx(VAL_START, "2025-01-31")

    run_block(dev_weekly, dev_daily, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), n_weekly={len(dev_weekly)}")
    run_block(val_weekly, val_daily, f"VALIDATION block ({VAL_START}..{VAL_END}), n_weekly={len(val_weekly)}")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Predicted sign: POSITIVE (higher UK card spending -> GBP strengthens -> GBP/USD rises). A")
    print("correctly-signed, significant dev-block correlation surviving into validation would be the first")
    print("genuine sign this candidate carries real forward-predictive content for GBP/USD -- still short of a")
    print("formal hypothesis, which would require pre-registration BEFORE this exact result was seen (RESEARCH_RULES.md")
    print("Part II Sec II.12) -- any result found here can only justify formal registration of a FRESH,")
    print("identically-specified confirmatory test, never direct promotion of this exploratory run.")


if __name__ == "__main__":
    main()
