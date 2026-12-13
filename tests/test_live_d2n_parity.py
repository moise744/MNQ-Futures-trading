"""Parity for engine/live_d2n.py: the pure signal function must flag exactly the breakdown days the research pipeline logged (2020 per-year load),
plus unit tests for the rule and the append-only paper ledger."""
import sys
from datetime import date
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.live_d2n import clv, d2n_signal, net_usd
from engine import paper_ledger as PL


def test_rule_units():
    # close below prior VAL and CLV = (105-100)/(115-100)=0.333.. is NOT > 1/3 exactly -> False; a bit higher -> True
    assert not d2n_signal(105.0, 115.0, 100.0, 110.0)
    assert d2n_signal(105.5, 115.0, 100.0, 110.0)
    assert not d2n_signal(110.0, 115.0, 100.0, 110.0)      # not below prior VAL
    assert not d2n_signal(101.0, 115.0, 100.0, 110.0)      # low CLV (clean breakdown) excluded
    assert not d2n_signal(float("nan"), 115.0, 100.0, 110.0)
    assert clv(10.0, 10.0, 10.0) != clv(10.0, 10.0, 10.0)   # NaN when range is zero
    assert abs(net_usd(100.0, 130.0) - (30.0 - 1.5) * 2.0) < 1e-9


def test_paper_ledger_append_only(tmp_path):
    f = str(tmp_path / "paper.csv")
    a = PL.append(f, kind="SIGNAL", strategy="D2N", signal_date="2026-10-01", planned_entry_date="2026-10-02", direction="LONG", contracts=1)
    with pytest.raises(ValueError):
        PL.append(f, kind="SIGNAL", strategy="D2N", signal_date="2026-10-01")
    b = PL.append(f, kind="SETTLE", strategy="D2N", signal_date="2026-10-01", ref_entry=20000.0, ref_exit=20040.0, gross_points=40.0, net_usd=77.0, note="ref=" + str(a))
    rows = PL.read(f)
    assert [int(r["id"]) for r in rows] == [a, b] and rows[0]["kind"] == "SIGNAL" and rows[1]["kind"] == "SETTLE"


def test_signal_matches_research_log_2020():
    log = ROOT / "reports" / "mbo_d2n_trade_log_full_2020_2026.csv"
    if not log.exists():
        pytest.skip("trade log not on disk")
    try:
        from engine.corpus import load_continuous_front_month
        from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
        from scripts.hs_combined_design_audit import build_signals
        from scripts.hs_daytrading_family import rth_days
        minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31))
    except Exception as e:  # data not available in this environment
        pytest.skip("MNQ minute data unavailable: %r" % (e,))
    _, prof = build_signals(build_corrected_ohlc_profile(minute))
    p = prof.dropna(subset=["prior_val", "atr"])
    flagged = {r["date_only"] for _, r in p.iterrows() if d2n_signal(float(r["close"]), float(r["high"]), float(r["low"]), float(r["prior_val"]))}
    d = pd.read_csv(log, parse_dates=["breakdown_date"])
    logged = {x.date() for x in d[d.breakdown_date.dt.year == 2020]["breakdown_date"]}
    # the research pipeline drops a signal whose next trading day is missing/short inside the same year-load; so logged is a subset of flagged
    assert logged <= flagged
    # every flagged-but-unlogged signal must be explained by the research rule 'no full next RTH session available' (holiday / halted or short session)
    days = rth_days(minute)
    all_dates = sorted(prof["date_only"].tolist())
    nxt = dict(zip(all_dates[:-1], all_dates[1:]))
    for dte in flagged - logged:
        n = nxt.get(dte)
        g = days.get(n) if n is not None else None
        assert g is None or len(g) < 30, "unexplained unlogged signal %s" % dte
