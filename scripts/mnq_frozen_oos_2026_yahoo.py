"""[v22.448: frozen P1 (VRP>=trailing-252d 80th pct, long) and P3 (VIX/VIX3M<=0.85, short) OOS on 2026 Yahoo NQ=F; also V3 again] OUT-OF-SAMPLE test of the FROZEN V3 rule (VIX/VIX3M >= 1.0 -> long, enter NEXT trading day's close, 2xATR(14) stop, arm/trail 1.0xATR, hold 5, MIN_GAP 5)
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

def sim2(i0,side):
    ec=c[i0]; a=atr[i0]; stop=ec-side*2*a; peak=ec; armed=False
    for off in range(1,6):
        i=i0+off
        if i>=n: return None
        if (side==1 and l[i]<=stop) or (side==-1 and h[i]>=stop): return side*(stop-ec),off
        peak=max(peak,h[i]) if side==1 else min(peak,l[i])
        if not armed and side*(peak-ec)>=a: armed=True
        if armed: stop=max(stop,ec,peak-a) if side==1 else min(stop,ec,peak+a)
    i=i0+5
    return (side*(c[i]-ec),5) if i<n else None
vixs=vix.reindex(idx).ffill(); rv=pd.Series(c,index=idx).pct_change().rolling(20).std()*np.sqrt(252)*100
vrp=vixs-rv; q80=vrp.rolling(252).quantile(0.8).shift(1)
sigs={"P1 long VRP>=q80":((vrp>=q80).fillna(False).to_numpy(),1),"P3 short ratio<=0.85":((ratio<=0.85).to_numpy(),-1),"V3 long ratio>=1.0":((ratio>=1.0).to_numpy(),1)}
for name,(m,side) in sigs.items():
    for lab,(a0,a1) in {"IN-SAMPLE Yahoo 2021-25":("2021-01-01","2025-12-31"),"OOS 2026":("2026-01-01","2026-12-31")}.items():
        out=[]; last=-99
        for i in range(260,n-1):
            if not (pd.Timestamp(a0)<=idx[i]<=pd.Timestamp(a1)): continue
            if m[i] and i-last>=5:
                last=i; r=sim2(i+1,side)
                if r: out.append((idx[i+1].date(),round(r[0]-1.5,1)))
        p=np.array([x[1] for x in out]) if out else np.array([np.nan])
        print(f"{name:22s} {lab:26s} n={len(out):3d} mean={np.nanmean(p):+7.1f} win={np.mean(p>0):.2f} sum={np.nansum(p):+8.0f}")
        if lab.startswith("OOS"): print("   ",out)
