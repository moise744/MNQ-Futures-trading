"""Parity + unit coverage for engine/live_hs_hybrid.py -- the live decision engine for H_S under the
calibrated hybrid risk design (RESEARCH_RULES.md v22.423-426, live module v22.431).

Parity: the engine is fed the SAME completed-day rows the research scripts use (one bar at a time) and
must reproduce the research trade list EXACTLY -- entry/exit dates, exit prices, size multipliers,
P&L -- and its frozen constants must equal the values the research scripts derive.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine import live_hs_hybrid as L
from engine.live_hs_hybrid import DailyBar, HSHybridEngine, contracts_for, realized_pnl_usd

# ------------------------------------------------------------------ synthetic unit tests


def _bars(rows):
    d0 = pd.Timestamp("2021-01-04")
    return [DailyBar((d0 + pd.Timedelta(days=i)).date(), *r) for i, r in enumerate(rows)]


def _warm_engine(first_trade_date=None):
    """Engine pre-loaded with WARMUP_IDX+5 flat-ish days so a synthetic signal can fire."""
    eng = HSHybridEngine(extreme_threshold=1e9, mean_vol=10.0, first_trade_date=first_trade_date)
    d = pd.Timestamp("2020-01-01")
    price = 1000.0
    for k in range(L.WARMUP_IDX + 5):
        price += (1 if k % 2 == 0 else -1) * 3.0        # alternating +/-3 -> nonzero causal_vol, tiny ATR
        eng.on_daily_bar(DailyBar((d + pd.Timedelta(days=k)).date(), price - 50.0, price, price + 3.0, price - 3.0))
    return eng, d + pd.Timedelta(days=L.WARMUP_IDX + 5)


def test_constants_are_consistent():
    assert L.WARMUP_IDX == 141
    assert L.MIN_GAP == 5 and L.ATR_PERIOD == 14 and L.ATR_MULTIPLE == 2.0 and L.HOLD_BARS == 5
    assert contracts_for(1.4, 10) == 14 and contracts_for(0.04, 10) == 0


def test_time_exit_after_five_days_no_stop_no_arm():
    eng, nxt = _warm_engine()
    last_close = eng.closes[-1]
    # breakdown day: close below prior day's VAL (prior val = last_close-50) -> close 1 well below
    sig = DailyBar(nxt.date(), last_close - 60.0, last_close - 100.0, last_close - 97.0, last_close - 103.0)
    acts = eng.on_daily_bar(sig)
    enters = [a for a in acts if a.kind == "ENTER"]
    assert len(enters) == 1 and enters[0].price == sig.close
    assert enters[0].stop < sig.close
    entry = sig.close
    out = []
    for k in range(1, 6):   # flat, within +/- 2 of entry (ATR ~ 6 => never arms, never hits stop)
        out += eng.on_daily_bar(DailyBar((nxt + pd.Timedelta(days=k)).date(), entry - 200.0, entry, entry + 1.0, entry - 1.0))
    exits = [a for a in out if a.kind == "EXIT"]
    assert len(exits) == 1 and exits[0].reason == "time" and exits[0].price == entry
    assert eng.positions == []


def test_stop_exit_at_stop_price_and_gap_consumption():
    eng, nxt = _warm_engine()
    lc = eng.closes[-1]
    eng.on_daily_bar(DailyBar(nxt.date(), lc - 60.0, lc - 100.0, lc - 97.0, lc - 103.0))
    stop = eng.positions[0].stop
    acts = eng.on_daily_bar(DailyBar((nxt + pd.Timedelta(days=1)).date(), lc - 500.0, lc - 130.0, lc - 99.0, stop - 5.0))
    ex = [a for a in acts if a.kind == "EXIT"]
    assert len(ex) == 1 and ex[0].reason == "stop" and ex[0].price == stop
    # a second breakdown 2 days after the first signal is inside MIN_GAP -> must NOT enter
    acts2 = eng.on_daily_bar(DailyBar((nxt + pd.Timedelta(days=2)).date(), lc - 500.0, lc - 300.0, lc - 290.0, lc - 310.0))
    assert not [a for a in acts2 if a.kind == "ENTER"]


def test_trailing_stop_ratchets_and_never_loosens():
    eng, nxt = _warm_engine()
    lc = eng.closes[-1]
    entry = lc - 100.0
    eng.on_daily_bar(DailyBar(nxt.date(), lc - 60.0, entry, entry + 3.0, entry - 3.0))
    p = eng.positions[0]
    atr = p.atr
    s0 = p.stop
    # big up day: MFE >= 1 ATR arms; stop -> max(entry, peak - 1 ATR)
    hi = entry + 3.0 * atr
    acts = eng.on_daily_bar(DailyBar((nxt + pd.Timedelta(days=1)).date(), entry - 500.0, entry + 2 * atr, hi, entry + 0.5 * atr))
    upd = [a for a in acts if a.kind == "STOP_UPDATE"]
    assert len(upd) == 1 and abs(upd[0].price - (hi - atr)) < 1e-9 and upd[0].price > s0
    # lower high next day must not lower the stop
    acts = eng.on_daily_bar(DailyBar((nxt + pd.Timedelta(days=2)).date(), entry - 500.0, entry + 2.4 * atr, entry + 2.8 * atr, entry + 2.2 * atr))
    assert not [a for a in acts if a.kind == "STOP_UPDATE"]
    assert eng.positions[0].stop == pytest.approx(hi - atr)


def test_extreme_vol_signal_is_skipped():
    eng, nxt = _warm_engine()
    eng.extreme_threshold = 0.5           # every causal_vol now "extreme"
    lc = eng.closes[-1]
    acts = eng.on_daily_bar(DailyBar(nxt.date(), lc - 60.0, lc - 100.0, lc - 97.0, lc - 103.0))
    assert not [a for a in acts if a.kind == "ENTER"] and eng.positions == []


# ------------------------------------------------------------------ real-data parity


@pytest.fixture(scope="module")
def research():
    from engine.corpus import load_continuous_front_month
    from scripts.hs_calibrated_extreme_skip_hybrid import build_calibrated_hybrid, CALIBRATION_END
    from scripts.hs_combined_design_audit import build_signals
    from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
    from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
    import scripts.phase8_hypothesis_s_atr_stop_comparison as P8
    import scripts.phase8_hypothesis_s_full_correction_retest as FC
    import scripts.hs_trailing_plus_continuous_sizing as TR
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile2 = build_signals(profile)
    eff = eff.reset_index(drop=True)
    trades, thr, _ = build_calibrated_hybrid(eff, profile2)
    return dict(profile=profile, eff=eff, trades=trades, thr=thr, mean_vol=eff["causal_vol"].mean(),
                P8=P8, FC=FC, TR=TR, CAL_END=CALIBRATION_END)


def test_frozen_constants_match_research(research):
    r = research
    assert L.FROZEN_EXTREME_THRESHOLD == pytest.approx(r["thr"], rel=1e-12)
    assert L.FROZEN_MEAN_VOL == pytest.approx(r["mean_vol"], rel=1e-12)
    assert (L.ATR_PERIOD, L.ATR_MULTIPLE, L.POINT_VALUE_USD) == (r["P8"].ATR_PERIOD, r["P8"].ATR_MULTIPLE, r["P8"].POINT_VALUE_USD)
    assert L.MIN_GAP == r["FC"].MIN_GAP
    assert (L.HOLD_BARS, L.ARM_THRESHOLD, L.TRAIL_DIST) == (r["TR"].HOLD_BARS, r["TR"].ARM_THRESHOLD, r["TR"].TRAIL_DIST)


def _run_engine(profile, first_trade_date):
    eng = HSHybridEngine(first_trade_date=first_trade_date)
    entries, closed = {}, []
    for r in profile.itertuples():
        for a in eng.on_daily_bar(DailyBar(r.date_only, float(r.val), float(r.close), float(r.high), float(r.low))):
            if a.kind == "ENTER":
                entries[a.date] = a
            elif a.kind == "EXIT":
                e = entries[a.entry_date]
                closed.append(dict(entry_date=a.entry_date, exit_date=a.date, reason=a.reason,
                                   gross_usd=realized_pnl_usd(e.price, a.price, e.size_mult)))
    return pd.DataFrame(closed), eng


def test_engine_reproduces_research_trade_list_exactly(research):
    got, _ = _run_engine(research["profile"], first_trade_date=date(2021, 1, 1))
    ref = research["trades"].copy()
    ref["entry_date"] = pd.to_datetime(ref["entry_date"]).dt.date
    ref["exit_date"] = pd.to_datetime(ref["exit_date"]).dt.date
    assert len(got) == len(ref) == 114
    got = got.sort_values("entry_date").reset_index(drop=True)
    ref = ref.sort_values("entry_date").reset_index(drop=True)
    assert got["entry_date"].tolist() == ref["entry_date"].tolist()
    assert got["exit_date"].tolist() == ref["exit_date"].tolist()
    assert got["gross_usd"].to_numpy() == pytest.approx(ref["gross_usd"].to_numpy(), abs=1e-6)
    assert got["gross_usd"].sum() == pytest.approx(41574.66, abs=0.01)
    # research `was_stopped` means "exited before the 5th day"; a stop hit ON day 5 is recorded as not-stopped there
    # but is still a stop exit in the engine -> every research-stopped trade must be an engine stop exit.
    assert (got.loc[ref["was_stopped"].to_numpy(), "reason"] == "stop").all()


def test_no_dead_year_variant_matches_research_after_2020(research):
    """Live deployment has no calibration blackout: with first_trade_date=None the engine additionally
    trades 2020-H2 signals but its 2021+ trades must be identical to the research list."""
    got, _ = _run_engine(research["profile"], first_trade_date=None)
    later = got[got["entry_date"] >= date(2021, 1, 1)].sort_values("entry_date").reset_index(drop=True)
    ref = research["trades"].copy()
    ref["entry_date"] = pd.to_datetime(ref["entry_date"]).dt.date
    ref = ref.sort_values("entry_date").reset_index(drop=True)
    assert later["entry_date"].tolist() == ref["entry_date"].tolist()
    assert later["gross_usd"].to_numpy() == pytest.approx(ref["gross_usd"].to_numpy(), abs=1e-6)
    assert (got["entry_date"] < date(2021, 1, 1)).sum() >= 1
