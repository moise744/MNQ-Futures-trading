"""Discovery-phase evidence-gathering: does entering INSIDE a forming 1-minute
candle (before it closes) capture a real, exploitable timing edge over waiting
for the candle to close -- the question the owner asked directly after
re-reading the WSGTA video-transcript catalog ("they are trading inside the
candle while forming... why not us?").

This is NOT a re-test of any specific already-closed hypothesis (Hypothesis O
tested the FFMA/RSI(80/20) SIGNAL at bar-close; this tests EXECUTION TIMING in
a mechanism-agnostic way: for an already-forming bar, does the price already
visible at the bar's temporal midpoint predict the bar's own close direction
and/or the move that follows, in a way that would make early entry pay off net
of the false-start risk that close-confirmation avoids?).

Only 1-minute OHLCV cannot see intrabar sequence (RESEARCH_RULES.md 0.4's documented
limitation) -- this uses the owned MBO trade tape instead, the same 20
regime-diverse 2020 days already used for Tension #1
(`scripts/tension1_bar_construction_test.py`: a calm week, the COVID-crash
week, a recovery week, a later calm week), reusing that exact sample
deliberately rather than picking new days, to avoid introducing a fresh
selection-bias decision into a mechanism-agnostic check.

Design (median-split, not optimized/tuned -- a single non-cherry-picked
threshold, consistent with RESEARCH_RULES.md 0.19's "conceptual choices are variants"
discipline: this is Discovery-phase, exploratory, and would need its own
pre-registration before any variant of this split could be trusted):

For each 1-minute bar with >=6 trades:
  - bar_open  = first trade price
  - bar_close = last trade price
  - mid_price = price of the trade at the bar's temporal midpoint (by trade
    COUNT, the simplest possible split)
  - direction_at_mid   = sign(mid_price - bar_open)
  - direction_at_close = sign(bar_close - bar_open)

Two competing entry strategies, each betting on the direction it can see at
its own decision point:
  - CLOSE strategy: enters at bar_close, in direction_at_close (this is what
    every already-tested close-confirmed hypothesis, incl. Hypothesis O,
    assumes).
  - INTRABAR strategy: enters at mid_price, in direction_at_mid (this is the
    literal "trade inside the candle while forming" claim).

Both are evaluated against the SAME forward-return horizons (1/3/5 minutes
past bar close, from the existing audited 1-minute OHLCV close series) so
the comparison is apples-to-apples. The key honest cost INTRABAR must clear:
bars where direction_at_mid != direction_at_close are false starts -- cases
a close-confirmed trader would never have entered whose direction, but an
intrabar trader already committed to.

Not a pre-registered hypothesis test. No decision rule. Not logged against
the variant budget (RESEARCH_RULES.md 0.20 Discovery phase).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from engine.adapters.databento_pre import extract_trade_tape
from engine.corpus import load_continuous_front_month
from engine.instruments import compute_daily_outright_volume

MBO_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"

SAMPLE_WEEKS = {
    "calm_jan": ["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09", "2020-01-10"],
    "covid_crash_mar": ["2020-03-09", "2020-03-10", "2020-03-11", "2020-03-12", "2020-03-13"],
    "recovery_apr": ["2020-04-13", "2020-04-14", "2020-04-15", "2020-04-16", "2020-04-17"],
    "calm_sep": ["2020-09-14", "2020-09-15", "2020-09-16", "2020-09-17", "2020-09-18"],
}

TICK = 0.25  # MNQ minimum price increment


def mbo_path(d: str) -> Path:
    return MBO_DIR / f"glbx-mdp3-mnq-mbo-{d}.dbn.zst"


def build_minute_bars(trades: list[tuple[int, int, float, int]]) -> dict[pd.Timestamp, list[tuple[int, float]]]:
    """Bucket (ts_event, price) pairs into UTC-floor-minute buckets, trade
    order preserved within each bucket (file order == time order)."""
    buckets: dict[pd.Timestamp, list[tuple[int, float]]] = {}
    for ts, _iid, price, _size in trades:
        minute = pd.Timestamp(ts, unit="ns", tz="UTC").floor("1min")
        buckets.setdefault(minute, []).append((ts, price))
    return buckets


def analyze_day(date_str: str) -> list[dict]:
    p = mbo_path(date_str)
    if not p.exists():
        print(f"  SKIP {date_str} (no MBO file)")
        return []
    daily_vol = compute_daily_outright_volume(str(p))
    if not daily_vol.volumes:
        print(f"  SKIP {date_str} (no outright volume)")
        return []
    dom_iid = max(daily_vol.volumes, key=daily_vol.volumes.get)

    trades = extract_trade_tape(str(p), instrument_ids={dom_iid})
    if len(trades) < 200:
        print(f"  SKIP {date_str} (only {len(trades)} trades)")
        return []

    buckets = build_minute_bars(trades)
    rows = []
    for minute, tick_list in sorted(buckets.items()):
        if len(tick_list) < 6:
            continue
        mid_idx = len(tick_list) // 2
        bar_open = tick_list[0][1]
        bar_close = tick_list[-1][1]
        mid_ts, mid_price = tick_list[mid_idx]
        dir_mid = np.sign(mid_price - bar_open)
        dir_close = np.sign(bar_close - bar_open)
        rows.append({
            "date": date_str,
            "minute": minute,
            "n_trades": len(tick_list),
            "bar_open": bar_open,
            "mid_price": mid_price,
            "bar_close": bar_close,
            "dir_mid": float(dir_mid),
            "dir_close": float(dir_close),
        })
    return rows


def main():
    all_rows = []
    for regime, days in SAMPLE_WEEKS.items():
        for d in days:
            rows = analyze_day(d)
            for r in rows:
                r["regime"] = regime
            all_rows.extend(rows)
            print(f"  {d} [{regime}]: {len(rows)} usable bars")

    df = pd.DataFrame(all_rows)
    print(f"\nTotal usable bars across {len(df['date'].unique())} days: {len(df)}")

    # Forward MNQ closes, from the already-audited continuous 1-minute
    # front-month OHLCV corpus (independent of the MBO-derived bar_close
    # above -- used only for the common forward-evaluation horizons).
    print("\nLoading 1-minute continuous front-month OHLCV for forward-return horizons...")
    from datetime import date as _date
    ohlcv = load_continuous_front_month(start=_date(2020, 1, 1), end=_date(2020, 9, 30), roll_adjust=False)
    close_1m = ohlcv["close"]
    close_1m.index = pd.to_datetime(close_1m.index, utc=True)

    for horizon in [1, 3, 5]:
        fwd_vals = []
        for minute in df["minute"]:
            target = minute + pd.Timedelta(minutes=1 + horizon)
            eligible = close_1m.index[close_1m.index >= target]
            fwd_vals.append(close_1m.loc[eligible[0]] if len(eligible) else np.nan)
        df[f"fwd_close_{horizon}m"] = fwd_vals

    df = df.dropna(subset=[f"fwd_close_{h}m" for h in [1, 3, 5]]).reset_index(drop=True)
    print(f"Bars with valid forward closes: {len(df)}")

    # False-start rate: how often does the midpoint direction disagree with
    # the eventual close direction?
    nonzero = df[(df["dir_mid"] != 0) & (df["dir_close"] != 0)]
    false_start = (nonzero["dir_mid"] != nonzero["dir_close"]).mean()
    print(f"\nFalse-start rate (dir_mid != dir_close, both nonzero): {false_start:.1%} (n={len(nonzero)})")

    results = {"false_start_rate": float(false_start), "n_nonzero": int(len(nonzero)), "horizons": {}}

    lines = [
        "# Evidence-Gathering: Intra-Candle (Pre-Close) Entry Timing — MBO-Based Direct Test\n",
        "**Not a pre-registered hypothesis test.** Directly prompted by the owner's own re-read of the "
        "`video_transcripts/` catalog (WSGTA), which describes entering \"inside the candle while forming\" "
        "rather than waiting for close confirmation — RESEARCH_RULES.md §0.18's explicitly flagged, sanctioned "
        "research question. Uses the project's owned 2020 MBO trade tape (the only data type that can see "
        "intrabar sequence — 1-minute OHLCV cannot, RESEARCH_RULES.md §0.4) across the same 20 regime-diverse 2020 "
        "days already established for Tension #1 (`scripts/tension1_bar_construction_test.py`), reused "
        "deliberately rather than hand-picked fresh, to avoid introducing a new selection decision.\n",
        "## Method\n",
        "For each 1-minute bar (>=6 trades), the trade at the bar's temporal midpoint (by trade count, an "
        "un-tuned median split) gives `mid_price`; `dir_mid = sign(mid_price - open)` is what an intrabar "
        "trader could see and act on *before* the bar closes. `dir_close = sign(close - open)` is what a "
        "close-confirmed trader (every already-tested hypothesis in this project, incl. Hypothesis O) waits "
        "for. Both a CLOSE strategy (enters at bar_close, betting `dir_close`) and an INTRABAR strategy "
        "(enters at mid_price, betting `dir_mid`) are evaluated against the same forward 1/3/5-minute "
        "closes from the audited continuous OHLCV corpus.\n",
        f"**Total usable bars: {len(df)}** across {len(df['date'].unique())} days (4 regimes: calm-Jan, "
        "COVID-crash-March, recovery-April, calm-September 2020).\n",
        f"## False-start rate: {false_start:.1%}\n",
        "This is the direct, honest cost of entering early: the fraction of bars where the direction visible "
        "at the midpoint **disagrees** with the bar's own eventual close direction — a trade the INTRABAR "
        "strategy takes that a CLOSE-confirmed strategy would never take in that (wrong) direction at all.\n",
        "## Forward P&L comparison (points, MNQ)\n",
        "| Horizon | CLOSE mean P&L | INTRABAR mean P&L (all) | INTRABAR mean P&L (no false start) | "
        "CLOSE win rate | INTRABAR win rate (all) |",
        "|---|---|---|---|---|---|",
    ]

    for horizon in [1, 3, 5]:
        fwd = df[f"fwd_close_{horizon}m"]
        close_pnl = df["dir_close"] * (fwd - df["bar_close"])
        intrabar_pnl_all = df["dir_mid"] * (fwd - df["mid_price"])
        agree = df["dir_mid"] == df["dir_close"]
        intrabar_pnl_agree = (df.loc[agree, "dir_mid"] * (fwd.loc[agree] - df.loc[agree, "mid_price"]))

        close_valid = df["dir_close"] != 0
        intrabar_valid = df["dir_mid"] != 0

        c_mean = close_pnl[close_valid].mean()
        i_mean_all = intrabar_pnl_all[intrabar_valid].mean()
        i_mean_agree = intrabar_pnl_agree.mean() if len(intrabar_pnl_agree) else float("nan")
        c_win = (close_pnl[close_valid] > 0).mean()
        i_win_all = (intrabar_pnl_all[intrabar_valid] > 0).mean()

        from scipy import stats as scipy_stats
        t_c, p_c = scipy_stats.ttest_1samp(close_pnl[close_valid], 0)
        t_i, p_i = scipy_stats.ttest_1samp(intrabar_pnl_all[intrabar_valid], 0)

        results["horizons"][horizon] = {
            "close_mean_pnl": float(c_mean), "close_p": float(p_c),
            "intrabar_mean_pnl_all": float(i_mean_all), "intrabar_p_all": float(p_i),
            "intrabar_mean_pnl_agree_only": float(i_mean_agree),
            "close_win_rate": float(c_win), "intrabar_win_rate_all": float(i_win_all),
        }

        lines.append(
            f"| {horizon}m | {c_mean:+.2f} (p={p_c:.3f}) | {i_mean_all:+.2f} (p={p_i:.3f}) | "
            f"{i_mean_agree:+.2f} | {c_win:.1%} | {i_win_all:.1%} |"
        )
        print(f"\nHorizon {horizon}m: CLOSE mean={c_mean:+.2f}pts (p={p_c:.3f}, win={c_win:.1%}) | "
              f"INTRABAR(all) mean={i_mean_all:+.2f}pts (p={p_i:.3f}, win={i_win_all:.1%}) | "
              f"INTRABAR(agree-only) mean={i_mean_agree:+.2f}pts")

    lines += [
        "",
        "## Interpretation\n",
    ]

    # Decide the honest narrative based on actual numbers (written after
    # computing, not before -- Discovery phase, no pre-registered claim).
    h1 = results["horizons"][1]
    edge_over_close = h1["intrabar_mean_pnl_all"] - h1["close_mean_pnl"]
    lines.append(
        f"At the 1-minute horizon, INTRABAR's raw mean P&L including false starts "
        f"({h1['intrabar_mean_pnl_all']:+.2f}pts) vs CLOSE's ({h1['close_mean_pnl']:+.2f}pts): "
        f"a difference of {edge_over_close:+.2f}pts. "
        f"{'INTRABAR captures additional favorable movement the CLOSE strategy misses by waiting.' if edge_over_close > 0 else 'INTRABAR does NOT outperform CLOSE once false starts are included -- the early-entry timing advantage is offset or reversed by the cost of entering bars that go on to reverse before close.'}"
    )
    lines.append(
        f"\nRestricted to bars where the midpoint direction agreed with the eventual close direction "
        f"(no false start), INTRABAR's mean P&L ({h1['intrabar_mean_pnl_agree_only']:+.2f}pts) isolates "
        "the pure timing benefit of entering earlier, with the false-start risk removed by construction "
        "(look-ahead: this subset is only knowable in hindsight, so this number is a ceiling on the timing "
        f"benefit, not a tradeable rule by itself) -- compare to CLOSE's {h1['close_mean_pnl']:+.2f}pts."
    )

    lines += [
        "",
        "## Disposition\n",
        "**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. "
        "If this shows a genuine, false-start-adjusted timing edge, the next step (per RESEARCH_RULES.md §0.7) is "
        "to pre-register a specific, falsifiable INTRABAR entry rule (a real, executable trigger condition -- "
        "not the hindsight median-split used here to characterize the phenomenon) and test it as a formal "
        "Phase 5 hypothesis, reusing this same 20-day regime-diverse sample only as a Discovery input, never "
        "as the Validation-phase test set itself (RESEARCH_RULES.md §0.20 requires a hypothesis to be tested on data "
        "distinct from what motivated it wherever the corpus allows).",
    ]

    report = "\n".join(lines)
    with open(REPORTS_DIR / "INTRACANDLE_ENTRY_EVIDENCE_GATHERING.md", "w", encoding="utf-8") as f:
        f.write(report)

    with open(REPORTS_DIR / "intracandle_entry_evidence_gathering_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("\nWrote reports/INTRACANDLE_ENTRY_EVIDENCE_GATHERING.md and "
          "reports/intracandle_entry_evidence_gathering_results.json")


if __name__ == "__main__":
    main()
