"""OUT-OF-SAMPLE test of the FROZEN V3 rule (VIX/VIX3M >= 1.0 -> long, enter NEXT trading day's close, 2xATR(14) stop, arm/trail 1.0xATR, hold 5, MIN_GAP 5)
on 2026 using Yahoo NQ=F daily bars (MNQ corpus ends 2025-12; NQ and MNQ track the same index). Data-source consistency check vs the MNQ corpus first. Nothing tuned."""
import sys; sys.path.insert(0,'.')
import requests, numpy as np, pandas as pd
from scripts._va_common import prof
from scripts.hs_fundamental_broad_overlay import fred
r=requests.get("https://query1.finance.yahoo.com/v8/finance/chart/NQ=F?period1=1546300800&period2=1790000000&interval=1d",headers={"User-Agent":"Mozilla/5.0"},timeout=60).json()["chart"]["result"][0]
q=r["indicators"]["quote"][0]
Y=pd.DataFrame({"o":q["open"],"h":q["high"],"l":q["low"],"c":q["close"]},index=pd.to_datetime(r["timestamp"],unit="s").tz_localize("UTC").tz_convert("America/New_York").normalize().tz_localize(None)).dropna()
Y=Y[~Y.index.duplicated()]
print("NQ=F daily bars",len(Y),Y.index[0].date(),Y.index[-1].date())
# consistency vs MNQ corpus
M=pd.Series(prof.close.to_numpy(),index=pd.to_datetime(prof.date_only))
j=pd.concat([M.pct_change(),Y.c.pct_change()],axis=1,keys=["mnq","nq"]).dropna(); j=j[j.index>="2024-01-01"]
print("daily-return corr MNQ corpus vs Yahoo NQ=F, 2024-25:",round(j.corr().iloc[0,1],3),"n",len(j))
vix=fred("fred_vixcls.csv","VIXCLS"); vxv=fred("fred_vxvcls.csv","VXVCLS")
ratio=(vix/vxv).reindex(Y.index).ffill()
h,l,c=Y.h.to_numpy(),Y.l.to_numpy(),Y.c.to_numpy(); n=len(Y); idx=Y.index
tr=np.r_[h[0]-l[0],[max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1])) for i in range(1,n)]]
atr=np.full(n,np.nan); atr[13]=tr[:14].mean()
for i in range(14,n): atr[i]=(atr[i-1]*13+tr[i])/14
def sim(i0):
    ec=c[i0]; a=atr[i0]; stop=ec-2*a; peak=ec; armed=False
    for off in range(1,6):
        i=i0+off
        if i>=n: return None
        if l[i]<=stop: return stop-ec,off
        peak=max(peak,h[i])
        if not armed and peak-ec>=a: armed=True
        if armed: stop=max(stop,ec,peak-a)
    i=i0+5
    return (c[i]-ec,5) if i<n else None
def run(start,end):
    out=[]; last=-99
    for i in range(20,n-1):
        if not (start<=idx[i]<=end): continue
        if ratio.iloc[i]>=1.0 and i-last>=5:
            last=i; r=sim(i+1)
            out.append((idx[i].date(),idx[i+1].date(),None if r is None else round(r[0]-1.5,1), None if r is None else r[1]))
    return out
print("\nIN-SAMPLE reproduction with Yahoo bars 2020-2025:")
ev=[e for e in run(pd.Timestamp("2020-01-01"),pd.Timestamp("2025-12-31")) if e[2] is not None]; p=np.array([e[2] for e in ev]); print(" n",len(p),"mean",round(p.mean(),1),"win",round((p>0).mean(),3))
print("\nOUT-OF-SAMPLE 2026-01-01 ->:")
for e in run(pd.Timestamp("2026-01-01"),pd.Timestamp("2026-12-31")): print(" ",e)
print("\nratio max in 2026:",round(ratio[ratio.index>="2026-01-01"].max(),3),"days>=1.0:",int((ratio[ratio.index>="2026-01-01"]>=1.0).sum()))
