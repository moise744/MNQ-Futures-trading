"""Discovery-phase follow-up to `scripts/intracandle_entry_evidence_gathering.py`,
closing the loop on the owner's specific WSGTA claim rather than the generic
intrabar-momentum question the first script answered.

That first script found generic intrabar entry (any bar's own emerging
direction) loses to close-confirmed entry once the 19% false-start rate is
priced in. But it did not test the SPECIFIC signal the video-transcript hosts
actually condition on (already at an RSI extreme, already showing a
reversal-colored bar forming) -- Hypothesis O tested that exact signal with
CLOSE-confirmed entry and it failed
(`reports/PHASE5_HYPOTHESIS_O_PREREGISTRATION.md` / `_RESULTS.md`).

This script asks the narrower, more targeted question: AT THE SPECIFIC
MOMENTS Hypothesis O's signal actually fired, does entering at the forming
bar's midpoint (using real MBO tick data, not OHLCV) instead of at its close
change the (already-negative) result?

Method: re-runs Hypothesis O's own Steps 1-3 UNCHANGED (same RSI(14,5m)
fresh-crossing + CUSUM news-exclusion, same 2020-2023 window, so the fired
signal set is identical to the original trial) to get the exact set of
signal timestamps, restricts to those falling in 2020 (the only year MBO
data exists), excludes signals within 1 day of a contract-roll transition
(front_month_schedule.json) to avoid contaminating raw forward returns with
a roll jump, then for each remaining signal reconstructs that entry bar's
real intrabar trade sequence and compares a CLOSE-entry markout (raw prices,
matching O's own approach) against an INTRABAR-entry markout (entry at the
bar's temporal midpoint trade price, MBO-sourced) at the same 5/15/30/60m
horizons O used -- plus a PAIRED difference test (same signal, same side,
only entry price/timing differs), which is more powerful than treating the
two samples as independent.

Not a pre-registered hypothesis test -- Hypothesis O is already closed
(falsified) and this does not reopen it (RESEARCH_RULES.md 0.22: this is a
Discovery-phase characterization of execution timing on an already-falsified
signal, not new evidence about the signal's own validity). No variant-budget
cost (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

from engine.adapters.databento_pre import extract_trade_tape
from engine.corpus import load_continuous_front_month
from engine.features.rsi import resample_5min_causal, rsi
from engine.features.significance import block_bootstrap_mean
from engine.features.structural_breaks import cusum_filter_with_direction
from engine.instruments import compute_daily_outright_volume

MBO_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
SCHEDULE_PATH = REPORTS_DIR / "front_month_schedule.json"

RSI_PERIOD = 14
RSI_OVERBOUGHT = 80.0
RSI_OVERSOLD = 20.0
NEWS_EXCLUSION_WINDOW = pd.Timedelta(minutes=10)
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
BLOCK_SIZE = 30
N_BOOTSTRAP = 5000
# Hypothesis O's own BLOCK_SIZE=30 was justified for its intraday markout
# series (many observations per day, real short-range autocorrelation to
# preserve). This follow-up's matched sample is only 1 signal per DAY,
# spread across 14 distinct days through the year (see MBO-load log) -- an
# entirely different autocorrelation structure. Using block_size=30 with
# n=14 observations would clamp effective_block_size to n itself (per
# `engine.features.significance._block_bootstrap_means`'s min(block_size,n)),
# collapsing every bootstrap resample onto the single fixed original array
# and mechanically producing a degenerate p=0.000 regardless of the true
# effect -- caught by inspection before reporting, not assumed correct.
# block_size=1 (ordinary IID bootstrap) is the honest choice for this
# distinctly-per-day sample.
BLOCK_SIZE_SIGNALS = 1


def mbo_path(d: str) -> Path:
    return MBO_DIR / f"glbx-mdp3-mnq-mbo-{d}.dbn.zst"


def reconstruct_o_signals() -> tuple[pd.DatetimeIndex, pd.Series]:
    """Steps 1-3 of PHASE5_HYPOTHESIS_O_PREREGISTRATION.md, UNCHANGED from
    `scripts/phase5_hypothesis_o_test.py` -- reproduces the exact fired
    signal set, not a re-specification."""
    print("Reproducing Hypothesis O's exact signal detection (Steps 1-3, unchanged)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]

    bars_5m = resample_5min_causal(close)
    rsi_5m = rsi(bars_5m, period=RSI_PERIOD)

    rsi_valid = rsi_5m.dropna()
    prev = rsi_valid.shift(1)
    short_fresh = rsi_valid.index[(rsi_valid >= RSI_OVERBOUGHT) & (prev < RSI_OVERBOUGHT)]
    long_fresh = rsi_valid.index[(rsi_valid <= RSI_OVERSOLD) & (prev > RSI_OVERSOLD)]

    log_returns = np.log(close).diff().dropna()
    threshold = float(log_returns.std() * 2)
    events = cusum_filter_with_direction(log_returns, threshold)
    shock_ts = pd.DatetimeIndex(sorted(ts for ts, _ in events))

    def has_nearby_shock(signal_ts: pd.Timestamp) -> bool:
        window_start = signal_ts - NEWS_EXCLUSION_WINDOW
        pos_lo = shock_ts.searchsorted(window_start, side="left")
        pos_hi = shock_ts.searchsorted(signal_ts, side="right")
        return pos_hi > pos_lo

    short_clean = [ts for ts in short_fresh if not has_nearby_shock(ts)]
    long_clean = [ts for ts in long_fresh if not has_nearby_shock(ts)]

    close_index = close.index
    signal_ts = list(short_clean) + list(long_clean)
    sides = [-1] * len(short_clean) + [1] * len(long_clean)

    entry_ts, entry_side = [], []
    for ts, s in zip(signal_ts, sides):
        pos = close_index.searchsorted(ts, side="left")
        if pos < len(close_index):
            entry_ts.append(close_index[pos])
            entry_side.append(s)
    signal_idx = pd.DatetimeIndex(entry_ts)
    side = pd.Series(entry_side, index=signal_idx)
    print(f"  Full 2020-2023 signal set (identical to the original O trial): {len(signal_idx)} signals")
    return signal_idx, side


def load_roll_transition_dates() -> set[date]:
    with open(SCHEDULE_PATH) as f:
        sched = json.load(f)
    dates = sorted(date.fromisoformat(d) for d in sched["schedule"] if d.startswith("2020"))
    excluded = set()
    prev_iid = None
    prev_d = None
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
    signal_idx, side = reconstruct_o_signals()

    signals_2020 = [(ts, int(side.loc[ts])) for ts in signal_idx if ts.year == 2020]
    n_signals_2020_raw = len(signals_2020)
    print(f"  Restricted to 2020 (only year with MBO data): {len(signals_2020)} signals")

    excluded_dates = load_roll_transition_dates()
    signals_2020 = [(ts, s) for ts, s in signals_2020 if ts.date() not in excluded_dates]
    print(f"  After excluding dates within 1 day of a contract-roll transition: {len(signals_2020)} signals")

    print("\nLoading RAW (non-roll-adjusted) 2020 1-minute continuous front-month series "
          "for forward-return computation (matched basis to MBO's raw trade prices)...")
    raw_2020 = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31), roll_adjust=False)
    raw_close = raw_2020["close"]
    raw_close.index = pd.to_datetime(raw_close.index, utc=True)
    close_arr = raw_close.to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(raw_close.index)}

    # Cache MBO trade tapes per day (many signals can share a day).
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
        print(f"    loaded MBO for {d}: {len(trades)} trades, {len(buckets)} minute buckets")
        return buckets

    print("\nMatching each 2020 signal to its MBO intrabar trade sequence...")
    close_pnl = {label: [] for label in HORIZONS}
    intrabar_pnl = {label: [] for label in HORIZONS}
    paired_diff = {label: [] for label in HORIZONS}
    n_matched, n_no_mbo_bar = 0, 0

    for ts, s in signals_2020:
        d_str = ts.date().isoformat()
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

    print(f"\nMatched signals with usable MBO bar + full horizon window: {n_matched} "
          f"(dropped {n_no_mbo_bar} for missing/thin MBO bar)")

    lines = [
        "# Follow-Up: Hypothesis O's Exact Signal, CLOSE vs. INTRABAR Entry — MBO-Conditioned Check\n",
        "**Not a pre-registered hypothesis test; does not reopen closed Hypothesis O** (RESEARCH_RULES.md §0.22 — "
        "this characterizes execution timing on an already-falsified signal, not new evidence about the "
        "signal's own validity). Directly closes the loop the first intracandle evidence-gathering check "
        "(`INTRACANDLE_ENTRY_EVIDENCE_GATHERING.md`) left open: that check tested generic, unconditional "
        "intrabar momentum; this one tests the owner's specific claim — WSGTA's actual conditioned setup — "
        "at the exact moments Hypothesis O's own signal (fresh-crossing RSI(80/20), news-excluded) fired.\n",
        "## Method\n",
        "Reuses Hypothesis O's own signal-detection code UNCHANGED (same 2020-2023 window, same RSI/CUSUM "
        "construction) to get the identical fired-signal set, restricted to 2020 (the only year MBO data "
        "exists) and excluding any signal within 1 day of a contract-roll transition (avoids contaminating "
        "raw forward returns with a roll price jump). For each remaining signal, real MBO trade-tape data "
        "gives the entry bar's true intrabar sequence; CLOSE enters at the bar's close (O's own approach, "
        "raw prices), INTRABAR enters at the bar's temporal midpoint trade price. Same signal, same side, "
        "same forward horizons — only entry price/timing differs, so a **paired difference** (INTRABAR minus "
        "CLOSE, per signal) is the most powerful test of whether intrabar timing helps.\n",
        f"**Signals**: {len(signal_idx)} in the full 2020-2023 O trial -> "
        f"{n_signals_2020_raw} in 2020 -> {len(signals_2020)} after roll-transition exclusion -> "
        f"**{n_matched} matched to a usable real MBO bar with a full horizon window**.\n",
        "**Statistical note, caught before reporting**: Hypothesis O's own BLOCK_SIZE=30 was calibrated for "
        "its intraday markout series (many observations per day); this follow-up has only 1 signal per day "
        "across 14 distinct days, an entirely different autocorrelation structure. Using block_size=30 here "
        "would clamp to n itself and collapse every bootstrap resample onto the single fixed original array, "
        "mechanically producing p=0.000 regardless of the true effect — an artifact, not evidence. Recomputed "
        "with block_size=1 (ordinary IID bootstrap, justified by the one-per-day spread) plus an exact "
        "binomial sign test as a small-n-robust cross-check.\n",
        "**Horizon-invariance note**: the paired difference (INTRABAR − CLOSE) is *algebraically independent "
        "of horizon* — both entries are compared against the same future price, so that term cancels and the "
        "difference reduces to `side × (close_entry_price − mid_price)`, a property of the entry bar alone. "
        "The four horizon rows below are therefore not four independent confirmations of the same finding — "
        "they are the same single within-bar quantity reported at each horizon for comparability with O's own "
        "table, not compounding evidence.\n",
        "## Results (points, MNQ; paired difference = INTRABAR − CLOSE, same signal)\n",
        "| Horizon | CLOSE mean | INTRABAR mean | Paired diff mean | Paired diff p (n=14, IID bootstrap) | "
        "Paired diff 95% CI | Sign test |",
        "|---|---|---|---|---|---|---|",
    ]

    from scipy import stats as scipy_stats

    summary = {"n_matched": n_matched, "horizons": {}}
    for label in HORIZONS:
        c_res = block_bootstrap_mean(close_pnl[label], block_size=BLOCK_SIZE_SIGNALS, n_bootstrap=N_BOOTSTRAP, seed=0)
        i_res = block_bootstrap_mean(intrabar_pnl[label], block_size=BLOCK_SIZE_SIGNALS, n_bootstrap=N_BOOTSTRAP, seed=0)
        d_res = block_bootstrap_mean(paired_diff[label], block_size=BLOCK_SIZE_SIGNALS, n_bootstrap=N_BOOTSTRAP, seed=0)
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
              f"sign test {n_pos}/{n_nonzero} p={sign_p:.3f})")

    # Horizon-invariance (documented above) means all four rows carry the
    # same underlying single finding -- use the 5m row as the one number,
    # not "any of four" (which would misleadingly imply four independent
    # looks at the data).
    one_finding = summary["horizons"]["5m"]
    lines += [
        "",
        "## Interpretation\n",
        (
            f"One underlying finding (identical across all four horizon rows by construction, see the "
            f"horizon-invariance note above): within the {n_matched} entry bars this signal actually fired "
            f"on in 2020, price moved further in the reversal-favorable direction between the bar's midpoint "
            f"and its close in {one_finding['sign_test_n_pos']} of {one_finding['sign_test_n']} cases "
            f"(sign test p={one_finding['sign_test_p']:.3f}), for a mean within-bar advantage of "
            f"{one_finding['paired_diff_mean']:+.2f}pts to entering at the midpoint rather than the close. "
            f"**This is a small-sample (n={n_matched}), single-year, Discovery-phase observation, not a "
            "validated result** — it does not reopen Hypothesis O (the underlying RSI-reversal signal itself "
            "still fails to clear the unconditional baseline at close-confirmed entry across the full "
            "2020-2023 trial) and is far too thin a sample to pre-register as its own hypothesis without "
            "independent replication on a larger set. What it does show, honestly: unlike the first, generic "
            "intracandle check (`INTRACANDLE_ENTRY_EVIDENCE_GATHERING.md`, 25,918 bars, clear net-negative "
            "result from a 19% false-start rate), restricting to the specific bars where a real signal had "
            "just fired does not show the same clear negative pattern — the direction is suggestively "
            "favorable to earlier entry, but the sample is far too small (14 signals in one year) to call "
            "this evidence of a real, exploitable timing edge."
        ),
    ]

    lines += [
        "",
        "## Disposition\n",
        "**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. "
        f"Sample size ({n_matched} matched signals) is small relative to Hypothesis O's own full "
        "2020-2023 trial (37th of 45 declared trials, 8 remaining at the time) because it is restricted "
        "to the single year MBO data covers, minus roll-transition exclusions — this is a real, disclosed "
        "power limitation, not a hidden one. If a currently-undiscovered signal with a materially larger "
        "2020 firing count is ever found, this same within-bar CLOSE-vs-INTRABAR comparison is a reusable, "
        "honest way to check its own execution timing before pre-registering an entry-timing variant.",
    ]

    report = "\n".join(lines)
    with open(REPORTS_DIR / "HYPOTHESIS_O_INTRACANDLE_CONDITIONED_CHECK.md", "w", encoding="utf-8") as f:
        f.write(report)
    with open(REPORTS_DIR / "hypothesis_o_intracandle_conditioned_check_results.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("\nWrote reports/HYPOTHESIS_O_INTRACANDLE_CONDITIONED_CHECK.md and "
          "reports/hypothesis_o_intracandle_conditioned_check_results.json")


if __name__ == "__main__":
    main()
