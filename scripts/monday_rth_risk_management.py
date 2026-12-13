"""Monday-RTH risk management study (v22.436). Long every Monday RTH open -> RTH close (V1, unmodified entry).
PRE-REGISTERED before results: L1 trailing stop (arm a*A, trail t*A, A = causal 20-day mean RTH daily range;
a,t in {0.25,0.5}, all 4 reported); L2 extreme-vol skip (causal_vol >= 90th pct of 2020-Monday values, frozen);
L3 continuous inverse-vol sizing (mean_vol frozen from 2020 / causal_vol); L4 = L2+L3.
All evaluated 2021-2025 (2020 = calibration only), two blocks 2021-22 / 2023-25. Cost 1pt/contract round trip (MEDIUM).
Adoption rule (fixed): total pts up AND max DD not worse overall, and neither block worse on both."""
import sys; sys.path.insert(0,'.')
from datetime import date, time
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date
COST=1.0
minute = load_continuous_front_month(start=date(2020,1,1), end=date(2025,12,31))
m = build_corrected_trading_date(minute)
daily = m.groupby("trading_date").agg(high=("high","max"), low=("low","min"), close=("close","last")).sort_index()
rth = m[(m["ny_time"]>=time(9,30)) & (m["ny_time"]<time(16,0))]
rthd = {d:g.sort_index() for d,g in rth.groupby("trading_date")}
rr = pd.Series({d:(g.high.max()-g.low.min()) for d,g in rthd.items()}).sort_index()
dc = daily.close.diff()
vol20 = dc.rolling(20).std(ddof=1).shift(1)          # ends previous trading day
A20 = rr.rolling(20).mean().shift(1)
def trade(g, arm=None, trail=None, A=None):
    o=g.open.to_numpy(); h=g.high.to_numpy(); l=g.low.to_numpy(); c=g.close.to_numpy()
    entry=o[0]
    if arm is None: return c[-1]-entry, False
    stop=-np.inf; peak=entry; armed=False
    for i in range(len(g)):
        if armed and l[i] <= stop:
            return min(stop, o[i]) - entry, True      # gap-through: fill at open if below
        peak=max(peak,h[i])
        if not armed and peak-entry >= arm*A: armed=True
        if armed: stop=max(stop, entry, peak-trail*A)
    return c[-1]-entry, False
rows=[]
for d,g in rthd.items():
    if d.weekday()!=0 or len(g)<30 or pd.isna(vol20.get(d)) or pd.isna(A20.get(d)): continue
    r={"date":pd.Timestamp(d),"vol":vol20[d],"A":A20[d],"base":trade(g)[0]}
    for a in (0.25,0.5):
        for t in (0.25,0.5):
            r[f"tr{a}_{t}"]=trade(g,a,t,A20[d])[0]
    rows.append(r)
T=pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
print("Mondays:",len(T),"baseline total (all, incl 2020 needing vol20):",round(T.base.sum(),1))
cal=T[T.date.dt.year==2020]; thr=cal.vol.quantile(0.90); mv=cal.vol.mean()
print(f"frozen skip thr={thr:.1f} mean_vol={mv:.1f} (2020 n={len(cal)})")
E=T[T.date.dt.year>=2021].copy()
E["size"]=mv/E.vol; E["keep"]=E.vol<thr
def summ(pnl, sz, mask, sub):
    x=(pnl-COST)*sz*mask
    s=pd.Series(x.values,index=sub.date.values)
    eq=s.cumsum(); dd=(eq-eq.cummax()).min(); mo=s.groupby(pd.to_datetime(s.index).to_period('M')).sum()
    return dict(n=int((mask*1>0).sum()),total=s.sum(),mean=s[mask.values].mean(),win=(s[mask.values]>0).mean(),dd=dd,worst=s.min(),loseMo=int((mo<0).sum()),nMo=len(mo),worstMo=mo.min())
def table(name,pnl,sz,mask):
    out={}
    for lab,sub in [("ALL",E),("2021-22",E[E.date.dt.year<=2022]),("2023-25",E[E.date.dt.year>=2023])]:
        idx=sub.index; out[lab]=summ(pnl.loc[idx],sz.loc[idx],mask.loc[idx],sub)
    return out
one=pd.Series(1.0,index=E.index); allk=pd.Series(True,index=E.index)
designs={"BASE":(E.base,one,allk),"L2 skip":(E.base,one,E.keep),"L3 size":(E.base,E["size"],allk),"L4 skip+size":(E.base,E["size"],E.keep)}
for a in (0.25,0.5):
    for t in (0.25,0.5): designs[f"L1 trail a{a} t{t}"]=(E[f"tr{a}_{t}"],one,allk)
designs["L1b best-trail? (see table) + L4"]=None
res={}
print(f"\n{'design':22s} {'blk':8s} {'n':>4s} {'total':>8s} {'mean':>7s} {'win%':>5s} {'maxDD':>8s} {'worst':>8s} {'loseMo':>7s} {'worstMo':>8s}")
for k,v in designs.items():
    if v is None: continue
    res[k]=table(k,*v)
    for lab in ("ALL","2021-22","2023-25"):
        s=res[k][lab]; print(f"{k:22s} {lab:8s} {s['n']:4d} {s['total']:8.0f} {s['mean']:7.2f} {100*s['win']:5.1f} {s['dd']:8.0f} {s['worst']:8.0f} {s['loseMo']:3d}/{s['nMo']:<3d} {s['worstMo']:8.0f}")
b=res["BASE"]
print("\nAdoption check vs BASE (total up, DD not worse overall; blocks not worse on both):")
for k,r in res.items():
    if k=="BASE": continue
    ok=r["ALL"]["total"]>b["ALL"]["total"] and r["ALL"]["dd"]>=b["ALL"]["dd"]
    blk=[(r[x]["total"]>=b[x]["total"] and r[x]["dd"]>=b[x]["dd"]) for x in ("2021-22","2023-25")]
    print(f"  {k:22s} overall {'PASS' if ok else 'fail'}  blocks better/equal on both metrics: {blk}")
E.to_pickle("reports/_monday_rth_rm_events.pkl")
