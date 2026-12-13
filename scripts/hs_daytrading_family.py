"""H_S mechanism as a DAY-TRADING study (owner-directed 2026-09-23: "enter as usual but exit at end of day...
we are not aiming to scalp... find different ways we can do trading... I want to be day trading").

Everything is RTH-only (09:30-15:59 ET), flat by the RTH close, no overnight exposure.  All entry rules use only
information available at the entry bar's close; prior-day value area (VAL/VAH/POC) is H_S's own daily profile
(CME trading-day volume profile) of the PREVIOUS trading day.

PRE-REGISTERED FAMILY (6 tests, fixed before results; long = mean-reversion after a break below value):
  D1 HS_NEXT_OPEN     : H_S daily signal (unchanged: close<prior VAL, MIN_GAP=5, warm-up) -> long at next RTH open, exit RTH close.
  D2 HS_NEXT_1000     : same signal -> long at 10:00 (close of 09:59 bar), exit RTH close.
  D3 SAMEDAY_VAL_BREAK: day opens >= prior VAL; first 1-min close BELOW prior VAL (a genuine intraday cross) -> long at that
                        close, exit RTH close (needs >=30 min left).
  D4L EIGHTY_LONG     : day OPENS below prior VAL; two consecutive 30-min closes back inside [VAL,VAH] -> long at the 2nd close, exit RTH close.
  D4S EIGHTY_SHORT    : day OPENS above prior VAH; two consecutive 30-min closes back inside [VAL,VAH] -> SHORT at 2nd close, exit RTH close.
  D5 OPEN_BELOW_VAL   : day opens below prior VAL -> long at the open, exit RTH close.
Metrics: per-contract points, net of 1.5-pt round-turn cost.  Adoption rule (fixed in advance): mean gross>0 in BOTH blocks
(dev 2020-22 / val 2023-25) with each block-bootstrap p<0.10, Holm pooled p<0.10 over the 6, AND net-of-cost mean>0 in both blocks.
"""
from __future__ import annotations
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT
from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END

COST_PTS = 1.5
POINT = 2.0


def daily_profile_full(minute):
    m = minute.copy()
    ny = m.index.tz_convert("America/New_York")
    ny_date = np.array(ny.date, dtype=object)
    wd = ny.to_series(index=m.index).dt.weekday.to_numpy()
    adj = ny_date.copy()
    for i in np.where(wd == 6)[0]:
        adj[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adj)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adj[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adj
    rows = []
    for day, g in m.groupby("trading_date"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        rows.append({"date_only": day, "poc": poc, "vah": vah, "val": val, "close": g["close"].iloc[-1]})
    return pd.DataFrame(rows).sort_values("date_only").reset_index(drop=True)


def rth_days(minute):
    idx = minute.index.tz_convert("America/New_York")
    t = idx.time
    mask = (t >= pd.Timestamp("09:30").time()) & (t <= pd.Timestamp("15:59").time())
    r = minute.loc[mask].copy(); r.index = idx[mask]
    out = {}
    for d, g in r.groupby(r.index.date):
        if len(g) >= 380:
            out[d] = g
    return out


def holm(ps):
    ps = np.asarray(ps); o = np.argsort(ps); m = len(ps); a = np.empty(m); run = 0.0
    for k, i in enumerate(o):
        run = max(run, (m - k) * ps[i]); a[i] = min(1.0, run)
    return a


def main():
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    prof = daily_profile_full(minute)
    ref = build_corrected_ohlc_profile(minute)
    assert np.allclose(prof["val"].to_numpy(), ref["val"].to_numpy()) and (prof["date_only"].to_numpy() == ref["date_only"].to_numpy()).all(), "profile mismatch"
    eff, _ = build_signals(ref)
    hs_dates = set(eff["date_only"])
    pv = prof.set_index("date_only")
    dates_all = list(prof["date_only"])
    prior = {dates_all[i]: dates_all[i - 1] for i in range(1, len(dates_all))}
    days = rth_days(minute)
    rth_dates = sorted(days)
    nxt = {rth_dates[i]: rth_dates[i + 1] for i in range(len(rth_dates) - 1)}
    ev = {k: [] for k in ["D1", "D2", "D3", "D4L", "D4S", "D5"]}

    def rec(k, d, entry, exit_, sign):
        ev[k].append((d, sign * (exit_ - entry)))

    for d in rth_dates:
        g = days[d]; p = prior.get(d)
        o, c = float(g["open"].iloc[0]), float(g["close"].iloc[-1])
        if p is not None and p in pv.index:
            val, vah = float(pv.loc[p, "val"]), float(pv.loc[p, "vah"])
            if o < val:
                rec("D5", d, o, c, +1)
            # D3: open >= val, first 1-min close below val
            if o >= val:
                cl = g["close"].to_numpy()
                below = np.where(cl < val)[0]
                below = below[below < len(cl) - 30]
                if len(below):
                    rec("D3", d, float(cl[below[0]]), c, +1)
            # D4: 30-min closes
            b30 = g["close"].iloc[29::30]           # closes of 09:30-09:59, 10:00-10:29, ...
            b30 = b30[b30.index.minute % 30 == 29]
            vals = b30.to_numpy(); inside = (vals >= val) & (vals <= vah)
            for j in range(1, len(vals)):
                if inside[j] and inside[j - 1]:
                    if o < val:
                        rec("D4L", d, float(vals[j]), c, +1)
                    elif o > vah:
                        rec("D4S", d, float(vals[j]), c, -1)
                    break
        if d in {x for x in ()}:
            pass
    # H_S signal days -> next RTH session
    for sd in sorted(hs_dates):
        # signal is on trading-day sd (close known after that day's close) -> next RTH session strictly after sd
        cand = [x for x in rth_dates if x > sd]
        if not cand:
            continue
        d = cand[0]; g = days[d]
        rec("D1", d, float(g["open"].iloc[0]), float(g["close"].iloc[-1]), +1)
        rec("D2", d, float(g["close"].iloc[29]), float(g["close"].iloc[-1]), +1)
    dev_end = pd.Timestamp(DEV_END).date()
    names = {"D1": "HS_NEXT_OPEN", "D2": "HS_NEXT_1000", "D3": "SAMEDAY_VAL_BREAK", "D4L": "EIGHTY_LONG", "D4S": "EIGHTY_SHORT", "D5": "OPEN_BELOW_VAL"}
    print(f"{'test':18s} {'blk':4s} {'n':>5s} {'meanPts':>9s} {'win%':>6s} {'p':>6s} {'net$':>8s}")
    out = {}
    pooled_p = []
    for k, lst in ev.items():
        lst = sorted(lst)
        res = {}
        for blk, sel in [("dev", [x for x in lst if x[0] <= dev_end]), ("val", [x for x in lst if x[0] > dev_end]), ("pool", lst)]:
            v = [x[1] for x in sel]
            if len(v) < 8:
                res[blk] = (len(v), np.nan, np.nan, np.nan); continue
            r = block_bootstrap_mean(v, 3)
            res[blk] = (len(v), float(np.mean(v)), float(np.mean(np.array(v) > 0)), r.p_value)
        out[k] = res
        pooled_p.append(res["pool"][3] if not np.isnan(res["pool"][3]) else 1.0)
    adj = holm(pooled_p)
    keep = []
    for (k, res), a in zip(out.items(), adj):
        for blk in ("dev", "val", "pool"):
            n, m, w, p = res[blk]
            print(f"{names[k]:18s} {blk:4s} {n:5d} {m:+9.2f} {100*w:5.1f}% {p:6.3f} {((m-COST_PTS)*POINT if not np.isnan(m) else np.nan):+8.1f}")
        d_, v_ = res["dev"], res["val"]
        ok = (d_[1] > 0 and v_[1] > 0 and d_[3] < .10 and v_[3] < .10 and a < .10 and d_[1] > COST_PTS and v_[1] > COST_PTS)
        print(f"   holm pooled p={a:.3f}" + ("   <-- PASSES" if ok else ""))
        if ok: keep.append(k)
    print(f"\nPassing: {[names[k] for k in keep] or 'NONE'}")
    # year-by-year for every test (report only)
    print("\nYear-by-year mean pts (n):")
    for k, lst in ev.items():
        by = {}
        for d, x in lst:
            by.setdefault(d.year, []).append(x)
        print(f"  {names[k]:18s} " + "  ".join(f"{y}:{np.mean(v):+.1f}({len(v)})" for y, v in sorted(by.items())))
    pd.to_pickle(ev, "reports/_hs_daytrading_events.pkl")


if __name__ == "__main__":
    main()
