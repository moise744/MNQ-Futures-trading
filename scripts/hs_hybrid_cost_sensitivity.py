"""H_S calibrated hybrid: cost / slippage sensitivity (v22.435). Frozen design, no tuning.
Per-contract round-trip cost c_pts (commission+slippage, points) charged per contract traded:
net = gross_usd - c_pts*2.0*size_mult. Extra stop-gap slippage s_pts applied only to stop exits."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from scripts.hs_calibrated_extreme_skip_hybrid import build_calibrated_hybrid
from scripts.hs_combined_design_audit import build_signals
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
prof = build_corrected_ohlc_profile(minute)
eff, prof2 = build_signals(prof); eff = eff.reset_index(drop=True)
t, thr, _ = build_calibrated_hybrid(eff, prof2)
from engine import live_hs_hybrid as L
from datetime import date
eng=L.HSHybridEngine(first_trade_date=date(2021,1,1)); sm={}
for r in prof.itertuples():
    for a in eng.on_daily_bar(L.DailyBar(r.date_only,float(r.val),float(r.close),float(r.high),float(r.low))):
        if a.kind=='ENTER': sm[a.date]=a.size_mult
t['size_mult']=[sm[pd.Timestamp(d).date()] for d in t.entry_date]
print(len(t), t.gross_usd.sum())
t['exit_date']=pd.to_datetime(t['exit_date'])
stopped = t['was_stopped'].to_numpy() if 'was_stopped' in t else np.zeros(len(t),bool)
print("stopped:", stopped.sum(), " mean size", t.size_mult.mean(), " avg size-weighted contracts/trade")
def stats(net):
    n=pd.Series(net.values,index=t.exit_date.values).sort_index()
    eq=n.cumsum(); dd=(eq-eq.cummax()).min()
    m=n.groupby(pd.to_datetime(n.index).to_period('M')).sum()
    return n.sum(), n.mean(), (n>0).mean(), dd, (m<0).sum(), len(m)
print(f"{'cost_pts':>8} {'stopSlip':>8} {'total$':>10} {'mean$':>8} {'win%':>6} {'maxDD':>9} {'lossMo':>7}")
for c in [0,0.5,1,1.5,2,3,4,6,8]:
    for s in [0,2,5]:
        net = t.gross_usd - c*2.0*t.size_mult - s*2.0*t.size_mult*stopped
        a=stats(net); print(f"{c:8.1f} {s:8.0f} {a[0]:10.0f} {a[1]:8.1f} {100*a[2]:6.1f} {a[3]:9.0f} {a[4]:3d}/{a[5]}")
be = t.gross_usd.sum()/(2.0*t.size_mult.sum()); print("break-even round-trip cost (pts/contract):", round(be,2))
print("stress: stop-gap slippage large, cost 2pt")
for s in [10,25,50,100]:
    net = t.gross_usd - 2*2.0*t.size_mult - s*2.0*t.size_mult*stopped
    a=stats(net); print(f"stopSlip {s:4d}pt total {a[0]:8.0f} maxDD {a[3]:7.0f} lossMo {a[4]}/{a[5]}")
