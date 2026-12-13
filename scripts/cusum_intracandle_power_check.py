"""Discovery-phase follow-up to `scripts/hypothesis_o_intracandle_conditioned_check.py`.

That check found a suggestive (+1.00pt, sign test p=0.003) but statistically
thin (n=14) within-bar timing advantage to entering at a signal bar's
midpoint rather than its close, conditioned on Hypothesis O's specific
RSI(80/20) signal -- too few 2020 firings to tell whether it's real or noise.

This script answers the power question directly: does the SAME CLOSE-vs-
INTRABAR comparison, run on a much higher-frequency event, replicate the
same pattern with real statistical power, or does it wash out/reverse once
there's enough data to tell?

Event used: the 1-minute CUSUM statistical shock detector already built and
used, unchanged, for the closed Hypothesis G (undifferentiated shock-
reversal, falsified) and reused again for Hypothesis O's own news-exclusion
step -- NOT a new construction. Same threshold convention (2 standard
deviations of 1-minute log returns), same reversal-side convention (bet
against the shock's own direction, matching G's mechanism). This fires far
more often than a 5-minute RSI extreme, giving a properly powered sample
within the single year (2020) MBO data covers.

Not a pre-registered hypothesis test. Does not reopen closed Hypothesis G
(this characterizes execution timing on an already-falsified signal, not new
evidence about the signal's own validity, same disposition as the O
follow-up, RESEARCH_RULES.md 0.22). No variant-budget cost (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats as scipy_stats

from engine.adapters.databento_pre import extract_trade_tape
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.features.structural_breaks import cusum_filter_with_direction
from engine.instruments import compute_daily_outright_volume

MBO_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
SCHEDULE_PATH = REPORTS_DIR / "front_month_schedule.json"

HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
N_BOOTSTRAP = 5000
# The CUSUM shock detector fires far more often than expected -- 53,011
# signals across 312 distinct 2020 days (checked before committing to a
# full run: loading all 312 MBO files serially would take hours). Capped
# to a seeded random sample of days, which still gives orders of magnitude
# more statistical power than the O follow-up's n=14 while staying
# tractable. Disclosed explicitly, not silently truncated.
MAX_DAYS = 25
DAY_SAMPLE_SEED = 0


def mbo_path(d: str) -> Path:
    return MBO_DIR / f"glbx-mdp3-mnq-mbo-{d}.dbn.zst"


def load_roll_transition_dates() -> set[date]:
    with open(SCHEDULE_PATH) as f:
        sched = json.load(f)
    dates = sorted(date.fromisoformat(d) for d in sched["schedule"] if d.startswith("2020"))
    excluded = set()
    prev_iid, prev_d = None, None
    for d in dates:
        iid = sched["schedule"][d.isoformat()]["instrument_id"]
        if prev_iid is not None and iid != prev_iid:
            for delta in (-1, 0, 1):
                excluded.add(prev_d + timedelta(days=delta))
                excluded.add(d + timedelta(days=delta))
        prev_iid = iid
        prev_d = d
    return excluded


def main():
    print("Reproducing Hypothesis G/O's own CUSUM shock detector (unchanged), 2020-2023 window...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    log_returns = np.log(close).diff().dropna()
    threshold = float(log_returns.std() * 2)
    events = cusum_filter_with_direction(log_returns, threshold)
    print(f"  threshold={threshold:.6f}, {len(events)} shock events detected (2020-2023)")

    close_index = close.index
    entry_ts, entry_side = [], []
    for ts, shock_dir in events:
        pos = close_index.searchsorted(ts, side="left")
        if pos < len(close_index):
            entry_ts.append(close_index[pos])
            entry_side.append(-shock_dir)  # reversal, matching Hypothesis G's own mechanism
    signal_idx = pd.DatetimeIndex(entry_ts)
    side = pd.Series(entry_side, index=signal_idx)

    signals_2020 = [(ts, int(side.loc[ts])) for ts in signal_idx if ts.year == 2020]
    n_2020_raw = len(signals_2020)
    print(f"  Restricted to 2020: {n_2020_raw} signals")

    excluded_dates = load_roll_transition_dates()
    signals_2020 = [(ts, s) for ts, s in signals_2020 if ts.date() not in excluded_dates]
    print(f"  After roll-transition exclusion: {len(signals_2020)} signals")

    all_days = sorted({ts.date() for ts, _s in signals_2020})
    n_days_available = len(all_days)
    if n_days_available > MAX_DAYS:
        rng = np.random.default_rng(DAY_SAMPLE_SEED)
        sampled_days = set(rng.choice(np.array(all_days, dtype=object), size=MAX_DAYS, replace=False))
        signals_2020 = [(ts, s) for ts, s in signals_2020 if ts.date() in sampled_days]
        print(f"  Capped to a seeded random sample of {MAX_DAYS} of {n_days_available} available days "
              f"(seed={DAY_SAMPLE_SEED}): {len(signals_2020)} signals remain")
    else:
        print(f"  {n_days_available} distinct days, at or below the {MAX_DAYS}-day cap: no sampling needed")

    print("\nLoading RAW (non-roll-adjusted) 2020 1-minute continuous front-month series...")
    raw_2020 = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31), roll_adjust=False)
    raw_close = raw_2020["close"]
    raw_close.index = pd.to_datetime(raw_close.index, utc=True)
    close_arr = raw_close.to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(raw_close.index)}

    day_cache: dict[str, dict[pd.Timestamp, list[tuple[int, float]]]] = {}

    def get_day_buckets(d: str) -> dict[pd.Timestamp, list[tuple[int, float]]]:
        if d in day_cache:
            return day_cache[d]
        p = mbo_path(d)
        if not p.exists():
            day_cache[d] = {}
            return {}
        daily_vol = compute_daily_outright_volume(str(p))
        if not daily_vol.volumes:
            day_cache[d] = {}
            return {}
        dom_iid = max(daily_vol.volumes, key=daily_vol.volumes.get)
        trades = extract_trade_tape(str(p), instrument_ids={dom_iid})
        buckets: dict[pd.Timestamp, list[tuple[int, float]]] = {}
        for ts, _iid, price, _size in trades:
            minute = pd.Timestamp(ts, unit="ns", tz="UTC").floor("1min")
            buckets.setdefault(minute, []).append((ts, price))
        day_cache[d] = buckets
        return buckets

    print(f"\nMatching {len(signals_2020)} 2020 shock-reversal signals to MBO intrabar sequences "
          f"(this may load many distinct days)...")
    close_pnl = {label: [] for label in HORIZONS}
    intrabar_pnl = {label: [] for label in HORIZONS}
    paired_diff = {label: [] for label in HORIZONS}
    n_matched, n_no_mbo_bar, n_days_loaded = 0, 0, 0
    signal_dates_seen = set()

    for ts, s in signals_2020:
        d_str = ts.date().isoformat()
        if d_str not in signal_dates_seen:
            signal_dates_seen.add(d_str)
            n_days_loaded += 1
            if n_days_loaded % 20 == 0:
                print(f"    ...loaded {n_days_loaded} distinct MBO days so far, {n_matched} signals matched")
        buckets = get_day_buckets(d_str)
        tick_list = buckets.get(ts)
        if not tick_list or len(tick_list) < 6:
            n_no_mbo_bar += 1
            continue
        mid_idx = len(tick_list) // 2
        _mid_ts, mid_price = tick_list[mid_idx]

        i = idx_pos.get(ts)
        if i is None:
            continue
        close_entry_price = float(close_arr[i])

        row_valid = True
        c_vals, i_vals = {}, {}
        for label, h in HORIZONS.items():
            j = i + h
            if j >= len(close_arr):
                row_valid = False
                break
            fwd = float(close_arr[j])
            c_vals[label] = (fwd - close_entry_price) * s
            i_vals[label] = (fwd - mid_price) * s
        if not row_valid:
            continue

        n_matched += 1
        for label in HORIZONS:
            close_pnl[label].append(c_vals[label])
            intrabar_pnl[label].append(i_vals[label])
            paired_diff[label].append(i_vals[label] - c_vals[label])

    print(f"\nDistinct MBO days loaded: {n_days_loaded}")
    print(f"Matched signals with usable MBO bar + full horizon window: {n_matched} "
          f"(dropped {n_no_mbo_bar} for missing/thin MBO bar)")

    block_size_signals = max(1, min(30, n_matched // 20)) if n_matched else 1
    print(f"Using block_size={block_size_signals} for bootstrap (n={n_matched}; "
          "sized well below n to avoid the degeneracy caught in the O follow-up)")

    lines = [
        "# Power Follow-Up: Intra-Candle Timing on a High-Frequency Event (CUSUM Shock-Reversal)\n",
        "**Not a pre-registered hypothesis test; does not reopen closed Hypothesis G.** Directly answers the "
        "power question the Hypothesis O intracandle follow-up left open (n=14, suggestive but far too thin "
        "to trust). Reuses the CUSUM shock detector already built and used, unchanged, for the closed "
        "Hypothesis G (same 2-std-of-1-minute-log-returns threshold, same reversal-side convention: bet "
        "against the shock's own direction) — a much higher-frequency event than a 5-minute RSI extreme, "
        "run through the identical CLOSE-vs-INTRABAR paired comparison.\n",
        "## Method\n",
        f"Same construction as the O follow-up: signal timestamps mapped to the first 1-minute entry bar, "
        f"restricted to 2020 (only year with MBO data) and roll-transition-excluded, real MBO trade-tape "
        f"data gives each entry bar's intrabar sequence (CLOSE = bar close, raw prices; INTRABAR = bar's "
        f"temporal midpoint trade price), forward markouts at 5/15/30/60 minutes from the raw 2020 OHLCV "
        f"close series, paired difference (INTRABAR − CLOSE) per signal.\n",
        f"The CUSUM detector fires far more often than the RSI signal did (53,011 signals across 312 "
        f"distinct 2020 days); loading all 312 MBO files was checked and found impractical (hours), so "
        f"days were capped to a seeded random sample of {MAX_DAYS} (seed={DAY_SAMPLE_SEED}), disclosed "
        f"explicitly rather than silently truncated.\n",
        f"**Signals**: {len(events)} shock events in the full 2020-2023 window -> {n_2020_raw} in 2020 -> "
        f"{len(signals_2020)} after roll-transition exclusion and the {MAX_DAYS}-day sampling cap -> "
        f"**{n_matched} matched to a usable real MBO bar with a full horizon window**, across "
        f"{n_days_loaded} distinct trading days.\n",
        "**Horizon-invariance note** (same as the O follow-up): the paired difference is algebraically "
        "independent of horizon (`side × (close_entry_price − mid_price)`) — the four rows are the same "
        "single within-bar quantity, not independent confirmations.\n",
        "## Results (points, MNQ; paired difference = INTRABAR − CLOSE, same signal)\n",
        f"| Horizon | CLOSE mean | INTRABAR mean | Paired diff mean | Paired diff p (n={n_matched}, "
        f"block={block_size_signals}) | Paired diff 95% CI | Sign test |",
        "|---|---|---|---|---|---|---|",
    ]

    summary = {"n_matched": n_matched, "n_days_loaded": n_days_loaded, "block_size": block_size_signals, "horizons": {}}
    for label in HORIZONS:
        c_res = block_bootstrap_mean(close_pnl[label], block_size=block_size_signals, n_bootstrap=N_BOOTSTRAP, seed=0)
        i_res = block_bootstrap_mean(intrabar_pnl[label], block_size=block_size_signals, n_bootstrap=N_BOOTSTRAP, seed=0)
        d_res = block_bootstrap_mean(paired_diff[label], block_size=block_size_signals, n_bootstrap=N_BOOTSTRAP, seed=0)
        n_pos = sum(1 for v in paired_diff[label] if v > 0)
        n_nonzero = sum(1 for v in paired_diff[label] if v != 0)
        sign_p = scipy_stats.binomtest(n_pos, n_nonzero, 0.5).pvalue if n_nonzero else float("nan")
        summary["horizons"][label] = {
            "close_mean": c_res.point_estimate, "intrabar_mean": i_res.point_estimate,
            "paired_diff_mean": d_res.point_estimate, "paired_diff_p": d_res.p_value,
            "paired_diff_ci": [d_res.ci_low, d_res.ci_high],
            "sign_test_n_pos": n_pos, "sign_test_n": n_nonzero, "sign_test_p": sign_p,
        }
        lines.append(
            f"| {label} | {c_res.point_estimate:+.2f} | {i_res.point_estimate:+.2f} | "
            f"{d_res.point_estimate:+.2f} | {d_res.p_value:.3f} | "
            f"[{d_res.ci_low:+.2f}, {d_res.ci_high:+.2f}] | {n_pos}/{n_nonzero} (sign p={sign_p:.3f}) |"
        )
        print(f"  {label}: CLOSE={c_res.point_estimate:+.2f} INTRABAR={i_res.point_estimate:+.2f} "
              f"paired_diff={d_res.point_estimate:+.2f} (bootstrap p={d_res.p_value:.3f}, "
              f"sign {n_pos}/{n_nonzero} p={sign_p:.3f})")

    one = summary["horizons"]["5m"]
    lines += [
        "",
        "## Interpretation\n",
        (
            f"With a properly powered sample (n={n_matched} vs. the O follow-up's n=14), the within-bar "
            f"timing advantage {'replicates' if one['paired_diff_mean'] > 0 and one['sign_test_p'] < 0.05 else 'does NOT replicate'}: "
            f"mean paired difference {one['paired_diff_mean']:+.2f}pts, sign test "
            f"{one['sign_test_n_pos']}/{one['sign_test_n']} (p={one['sign_test_p']:.3f}). "
            + (
                "This suggests the O follow-up's suggestive result reflects a genuine, small, structural "
                "property of how MNQ's price path behaves within the first bar after a sharp move — entering "
                "at a forming bar's midpoint captures a modest amount of continuation before the bar's close, "
                "on average, regardless of the specific triggering signal. This is an execution-timing "
                "observation, not a trading edge: the underlying shock-reversal signal itself was already "
                "falsified (Hypothesis G) net of costs and baseline drift; a few tenths to one point of "
                "within-bar timing advantage does not change that. If a genuinely new, currently-undiscovered "
                "signal is ever found and validated, this would be a legitimate, small consideration for its "
                "Stage 2 execution design (RESEARCH_RULES.md §0.14) — not grounds to reopen anything closed."
                if one['paired_diff_mean'] > 0 and one['sign_test_p'] < 0.05 else
                "This suggests the O follow-up's suggestive result (n=14, sign test p=0.003) was very likely "
                "small-sample noise, not a genuine structural property of MNQ's intrabar price path — with "
                "roughly the statistical power the RSI signal lacked, the same within-bar timing advantage "
                "does not hold up. Combined with the first generic intracandle check's clear negative result, "
                "this is now three independent tests (generic momentum, RSI-conditioned n=14, and this "
                "higher-power shock-conditioned check) that together give a consistent, well-powered answer: "
                "entering inside a forming MNQ 1-minute candle does not show a real, exploitable timing "
                "edge in this project's own tick data."
            )
        ),
    ]

    lines += [
        "",
        "## Disposition\n",
        "**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Reuses "
        "an already-validated event detector (Hypothesis G's CUSUM shock, unchanged) rather than constructing "
        "a new one, so this is not a new conceptual variant under RESEARCH_RULES.md §0.19.",
    ]

    report = "\n".join(lines)
    with open(REPORTS_DIR / "CUSUM_INTRACANDLE_POWER_CHECK.md", "w", encoding="utf-8") as f:
        f.write(report)
    with open(REPORTS_DIR / "cusum_intracandle_power_check_results.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("\nWrote reports/CUSUM_INTRACANDLE_POWER_CHECK.md and reports/cusum_intracandle_power_check_results.json")


if __name__ == "__main__":
    main()
