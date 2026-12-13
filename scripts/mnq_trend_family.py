"""[v22.449] Non-dip-buying daily family (owner: fresh edges). Pre-registered, H_S exit stack, hold5, MIN_GAP5, cost1.5, dev2020-22/val2023-25, Holm(3):
T1 long when close = 55-day closing high (Donchian breakout); T2 long when 20d realized vol <= trailing-252d 20th pct AND close>200d SMA (calm uptrend);
T3 long when VIX <= trailing-252d 10th pct (complacency), entry next day close."""
import sys; sys.path.insert(0,'.')
from scripts._va_common import *
from scripts.hs_fundamental_broad_overlay import fred
c=pd.Series(cl,index=pd.to_datetime(dates))
sma200=c.rolling(200).mean().to_numpy(); hh=c.rolling(55).max().to_numpy()
r=np.log(c).diff(); rv=r.rolling(20).std(); rvq=rv.rolling(252).quantile(.2).shift(1).to_numpy(); rv=rv.to_numpy()
vix=fred("fred_vixcls.csv","VIXCLS").reindex(c.index).ffill(); vq=vix.rolling(252).quantile(.1).shift(1); vlo=(vix<=vq).to_numpy()
def ev(cond,delay=0):
    out=[];last=-99
    for i in range(252,n-7):
        if cond(i) and i-last>=5:
            last=i; j=i+delay; x=sim(j,1)
            if x: out.append(dict(entry=pd.Timestamp(dates[j]),exit=pd.Timestamp(dates[j+x[1]]),pts=x[0]-COST))
    return pd.DataFrame(out)
E={"T1":ev(lambda i:cl[i]>=hh[i] and not np.isnan(hh[i])),
   "T2":ev(lambda i:rv[i]<=rvq[i] and cl[i]>sma200[i]),
   "T3":ev(lambda i:vlo[i],1)}
ps=[]
for k,d in E.items():
    a=d[d.exit<="2022-12-31"].pts.values; b=d[d.exit>"2022-12-31"].pts.values
    pa=block_bootstrap_mean(a,3).p_value if len(a)>7 else 1; pb=block_bootstrap_mean(b,3).p_value if len(b)>7 else 1
    p=block_bootstrap_mean(d.pts.values,3).p_value; ps.append(p)
    yr=d.groupby(d.entry.dt.year).pts.mean().round(0).to_dict()
    print(k,"n",len(d),"mean %.1f win %.2f | dev n%d %.1f p%.3f | val n%d %.1f p%.3f | pooled p%.3f"%(d.pts.mean(),(d.pts>0).mean(),len(a),a.mean(),pa,len(b),b.mean(),pb,p),yr)
print("holm",holm(ps).round(3))
