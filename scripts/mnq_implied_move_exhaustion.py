"""[v22.450] Implied-move exhaustion: at 10:30 ET, morning range (open-10:30) / VIX-implied daily move (prior VIX close/100/sqrt(252)*open). Pre-registered:
E1 top-quintile ratio (causal trailing-252d 80th pct) -> FADE morning direction 10:30->close; E2 bottom-quintile ratio -> FOLLOW morning direction. Points, cost 1.5, dev2020-22/val2023-25, Holm(2)."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_fundamental_broad_overlay import fred
from scripts.hs_fundamental_continuous_partial import holm
m=load_continuous_front_month(start="2020-01-01",end="2025-12-31"); ny=m.index.tz_convert("America/New_York"); m=m.copy(); m.index=ny
m=m[(m.index.time>=pd.Timestamp("09:30").time())&(m.index.time<=pd.Timestamp("15:59").time())]
vix=fred("fred_vixcls.csv","VIXCLS").shift(1)
rows=[]
for d,g in m.groupby(m.index.date):
    if len(g)<380: continue
    am=g.iloc[:60]; o=g.open.iloc[0]; dt=pd.Timestamp(d)
    v=vix.loc[:dt].iloc[-1] if len(vix.loc[:dt]) else np.nan
    rows.append(dict(date=dt,ratio=(am.high.max()-am.low.min())/(v/100/np.sqrt(252)*o),mdir=np.sign(am.close.iloc[-1]-o),fwd=g.close.iloc[-1]-am.close.iloc[-1]))
D=pd.DataFrame(rows).dropna().set_index("date")
q80=D.ratio.rolling(252).quantile(.8).shift(1); q20=D.ratio.rolling(252).quantile(.2).shift(1)
E={"E1":D[D.ratio>=q80].assign(pts=lambda x:-x.mdir*x.fwd-1.5),"E2":D[D.ratio<=q20].assign(pts=lambda x:x.mdir*x.fwd-1.5)}
ps=[]
for k,d in E.items():
    d=d.dropna(); a=d[d.index<="2022-12-31"].pts.values; b=d[d.index>"2022-12-31"].pts.values
    pa=block_bootstrap_mean(a,3).p_value; pb=block_bootstrap_mean(b,3).p_value; p=block_bootstrap_mean(d.pts.values,3).p_value; ps.append(p)
    print(k,"n",len(d),"mean %.1f win %.2f | dev n%d %.1f p%.3f | val n%d %.1f p%.3f | pooled p%.3f"%(d.pts.mean(),(d.pts>0).mean(),len(a),a.mean(),pa,len(b),b.mean(),pb,p),d.groupby(d.index.year).pts.mean().round(1).to_dict())
print("holm",holm(ps).round(3))
# post-hoc mirror (E1 fade loses significantly => FOLLOW): disclosed as exploratory, frozen
f=D[D.ratio>=q80].dropna().assign(pts=lambda x:x.mdir*x.fwd-1.5)
print("E1F follow net mean %.1f win %.2f n %d p %.3f"%(f.pts.mean(),(f.pts>0).mean(),len(f),block_bootstrap_mean(f.pts.values,3).p_value),f.groupby(f.index.year).pts.mean().round(1).to_dict())
for th in (.6,.7,.9):
    qq=D.ratio.rolling(252).quantile(th).shift(1); g=D[D.ratio>=qq].dropna().assign(pts=lambda x:x.mdir*x.fwd-1.5)
    print("q",th,"n",len(g),"mean %.1f"%g.pts.mean(),"dev %.1f val %.1f"%(g[g.index<='2022-12-31'].pts.mean(),g[g.index>'2022-12-31'].pts.mean()))
