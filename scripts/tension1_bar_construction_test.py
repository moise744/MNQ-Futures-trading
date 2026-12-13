"""Phase 2 — bounded empirical test of Tension #1 (PHASE1_KNOWLEDGE_MAP.md):
AFML Ch.2 argues time bars have worse statistical properties (higher serial
correlation, less stable variance, less normal returns) than volume/dollar
bars, evidenced on equities and cotton futures -- never checked on MNQ.

This project's OHLCV corpus (2020-2025) and MBO corpus (full 2020 + five
2026 months) overlap only in 2020, so the test is bounded to a regime-
diverse subset of 2020 trading days: a calm week, the COVID-crash week, a
recovery week, and a later-calm week (RESEARCH_RULES.md's own 2020 regime language).
Volume and dollar bars are built from MBO trade tapes, calibrated per day so
each bar type produces roughly the same bar count as that day's actual
OHLCV time bars (an apples-to-apples comparison, not confounded by sample
size) -- reuses `engine.instruments.compute_daily_outright_volume` (front-
month identification) and the new `extract_trade_tape` adapter function.

Diagnostics, per AFML Ch.2's own suggested battery (candidate refinement #4):
lag-1 serial correlation of returns, variance-of-variances (day-level return
variance dispersion across the 20 sampled days), and Jarque-Bera normality.

Writes reports/PHASE2_TENSION1_BAR_CONSTRUCTION.md.
"""
from __future__ import annotations

import json
from pathlib import Path

import databento as db
import numpy as np
import pandas as pd
from scipy import stats

from engine.adapters.databento_pre import extract_trade_tape
from engine.instruments import compute_daily_outright_volume, is_outright_symbol

MBO_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
OHLCV_DIR = Path(__file__).resolve().parent.parent / "data" / "ohlcv-1m"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"

# Regime-diverse 2020 weeks (RESEARCH_RULES.md's own "2020 COVID crash and recovery"
# regime language): calm pre-crash, the crash itself, early recovery, and a
# later calm stretch -- four structurally distinct volatility regimes within
# the one year both corpora share.
SAMPLE_WEEKS = {
    "calm_jan": ["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09", "2020-01-10"],
    "covid_crash_mar": ["2020-03-09", "2020-03-10", "2020-03-11", "2020-03-12", "2020-03-13"],
    "recovery_apr": ["2020-04-13", "2020-04-14", "2020-04-15", "2020-04-16", "2020-04-17"],
    "calm_sep": ["2020-09-14", "2020-09-15", "2020-09-16", "2020-09-17", "2020-09-18"],
}


def mbo_path(d: str) -> Path:
    return MBO_DIR / f"glbx-mdp3-mnq-mbo-{d}.dbn.zst"


def build_threshold_bars(trades: list[tuple[int, int, float, int]], value_fn, target_count: int) -> pd.Series:
    """Generic volume/dollar bar builder: accumulate `value_fn(price, size)`
    per trade until the running total crosses a threshold sized so the day
    produces roughly `target_count` bars, then close the bar on that trade's
    price. Returns a pd.Series of close prices indexed by the closing
    trade's ts_event (ns)."""
    if not trades or target_count < 1:
        return pd.Series(dtype=float)
    total_value = sum(value_fn(p, s) for _, _, p, s in trades)
    threshold = total_value / target_count
    if threshold <= 0:
        return pd.Series(dtype=float)
    closes, idx = [], []
    running = 0.0
    for ts, _iid, price, size in trades:
        running += value_fn(price, size)
        if running >= threshold:
            closes.append(price)
            idx.append(ts)
            running = 0.0
    return pd.Series(closes, index=pd.to_datetime(idx, unit="ns", utc=True))


def load_ohlcv_time_bars(date_str: str, dominant_symbol: str) -> pd.Series:
    """Front-month close prices for one UTC calendar date from the already-
    audited OHLCV corpus (PHASE2_OHLCV_CORPUS_AUDIT.md) -- reused rather
    than re-derived from MBO, since it's already validated."""
    y, m, _d = date_str.split("-")
    p = OHLCV_DIR / f"glbx-mdp3-mnq-ohlcv-1m-{y}-{m}.dbn.zst"
    store = db.DBNStore.from_file(str(p))
    df = store.to_df()
    day = df[(df["symbol"] == dominant_symbol) & (df.index.date.astype(str) == date_str)]
    return day["close"].sort_index()


def log_returns(closes: pd.Series) -> pd.Series:
    return np.log(closes).diff().dropna()


def main():
    per_day_results = []
    for regime, days in SAMPLE_WEEKS.items():
        for d in days:
            p = mbo_path(d)
            if not p.exists():
                print(f"  SKIP {d} (no MBO file)")
                continue
            daily_vol = compute_daily_outright_volume(str(p))
            if not daily_vol.volumes:
                print(f"  SKIP {d} (no outright volume)")
                continue
            dom_iid = max(daily_vol.volumes, key=daily_vol.volumes.get)
            dom_symbol = daily_vol.raw_symbols[dom_iid]

            time_bars = load_ohlcv_time_bars(d, dom_symbol)
            if len(time_bars) < 20:
                print(f"  SKIP {d} (only {len(time_bars)} OHLCV time bars, too few)")
                continue
            target_n = len(time_bars)

            trades = extract_trade_tape(str(p), instrument_ids={dom_iid})
            if len(trades) < target_n * 2:
                print(f"  SKIP {d} (only {len(trades)} trades, too few to build {target_n} bars)")
                continue

            vol_bars = build_threshold_bars(trades, lambda pr, sz: sz, target_n)
            dol_bars = build_threshold_bars(trades, lambda pr, sz: pr * sz, target_n)

            r_time, r_vol, r_dol = log_returns(time_bars), log_returns(vol_bars), log_returns(dol_bars)
            row = {"date": d, "regime": regime, "symbol": dom_symbol,
                   "n_time": len(time_bars), "n_vol": len(vol_bars), "n_dol": len(dol_bars)}
            for label, r in [("time", r_time), ("vol", r_vol), ("dol", r_dol)]:
                if len(r) >= 10:
                    row[f"{label}_acf1"] = float(r.autocorr(lag=1))
                    row[f"{label}_var"] = float(r.var())
                    jb_stat, jb_p = stats.jarque_bera(r.values)
                    row[f"{label}_jb_stat"] = float(jb_stat)
                    row[f"{label}_jb_p"] = float(jb_p)
                else:
                    row[f"{label}_acf1"] = row[f"{label}_var"] = row[f"{label}_jb_stat"] = row[f"{label}_jb_p"] = None
            per_day_results.append(row)
            print(f"  {d} [{regime}] {dom_symbol}: n_time={row['n_time']} n_vol={row['n_vol']} n_dol={row['n_dol']} "
                  f"acf1(time/vol/dol)={row['time_acf1']:.3f}/{row['vol_acf1']:.3f}/{row['dol_acf1']:.3f}")

    df = pd.DataFrame(per_day_results)
    REPORTS_DIR.mkdir(exist_ok=True)
    df.to_json(REPORTS_DIR / "tension1_bar_construction_results.json", orient="records", indent=2)

    def summarize(col_prefix: str) -> dict:
        return {
            "mean_abs_acf1": float(df[f"{col_prefix}_acf1"].abs().mean()),
            "variance_of_variances": float(df[f"{col_prefix}_var"].var()),
            "mean_jb_stat": float(df[f"{col_prefix}_jb_stat"].mean()),
            "frac_days_reject_normality_5pct": float((df[f"{col_prefix}_jb_p"] < 0.05).mean()),
        }

    summary = {label: summarize(label) for label in ["time", "vol", "dol"]}

    lines = [
        "# Phase 2 — Tension #1 Bounded Empirical Test: Time Bars vs. Volume/Dollar Bars on MNQ\n",
        f"Generated by `scripts/tension1_bar_construction_test.py`. {len(df)} of "
        f"{sum(len(v) for v in SAMPLE_WEEKS.values())} sampled 2020 days produced usable results "
        "(others skipped for insufficient trades/bars — see console log).\n",
        "## Method\n",
        "AFML Ch.2's own suggested validation battery (candidate #4), applied to this project's own "
        "MNQ data for the first time (source-hierarchy rank 1 evidence, per the Tension #1 "
        "disposition in `PHASE1_SYNTHESIS.md` §2). Four regime-diverse 2020 weeks (the only year "
        "both the OHLCV and MBO corpora share): a calm pre-COVID week, the COVID-crash week, an "
        "early-recovery week, and a later calm week. Volume and dollar bars are built from MBO "
        "trade tapes of that day's dominant (front-month) outright, with thresholds calibrated so "
        "each bar type produces the same bar count as that day's actual OHLCV time bars — an "
        "apples-to-apples comparison, not confounded by differing sample sizes.\n",
        "## Per-day results\n",
        df.to_markdown(index=False) if not df.empty else "(no usable days)",
        "",
        "## Summary — mean |lag-1 autocorrelation|, variance-of-variances, mean Jarque-Bera "
        "statistic, and fraction of days rejecting normality at 5%\n",
        "| Bar type | mean\\|ACF(1)\\| | var-of-var | mean JB stat | frac reject normality |",
        "|---|---|---|---|---|",
    ]
    for label, name in [("time", "Time (1-minute, OHLCV)"), ("vol", "Volume"), ("dol", "Dollar")]:
        s = summary[label]
        lines.append(f"| {name} | {s['mean_abs_acf1']:.4f} | {s['variance_of_variances']:.3e} | "
                      f"{s['mean_jb_stat']:.1f} | {s['frac_days_reject_normality_5pct']:.0%} |")

    report = "\n".join(lines)
    with open(REPORTS_DIR / "PHASE2_TENSION1_BAR_CONSTRUCTION.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("\n" + "\n".join(lines[-8:]))
    print(f"\nWrote reports/PHASE2_TENSION1_BAR_CONSTRUCTION.md and "
          f"reports/tension1_bar_construction_results.json")


if __name__ == "__main__":
    main()
