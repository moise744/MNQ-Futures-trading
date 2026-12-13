"""Diligence on V3 (VIX/VIX3M backwardation long, v22.441). Threshold grid, random-day permutation baseline, event list, entry-delay, cost stress. Nothing tuned."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from scripts._va_common import *
from scripts.hs_fundamental_broad_overlay import fred
vix=fred("fred_vixcls.csv","VIXCLS"); vxv=fred("fred_vxvcls.csv","VXVCLS")
d=pd.DatetimeIndex(dates); V=vix.reindex(d).ffill(); X=vxv.reindex(d).ffill(); ratio=(V/X).to_numpy()
def events(th,delay=1,gap=5):
    out=[]; last=-99
    for i in range(141,n-8):
        if ratio[i]>=th and i-last>=gap:
            last=i; r=sim(i+delay,1)
            if r: out.append((pd.Timestamp(dates[i]),pd.Timestamp(dates[i+delay+r[1]]),r[0]-COST,r[1]))
    return pd.DataFrame(out,columns=["sig","exit","pts","hold"])
print("threshold grid (delay 1):")
for th in [0.90,0.95,1.0,1.05,1.10]:
    t=events(th); dv=t[t.exit<="2022-12-31"].pts; vl=t[t.exit>"2022-12-31"].pts
    print(f" th={th:.2f} n={len(t):3d} mean={t.pts.mean():+7.1f} win={100*(t.pts>0).mean():4.1f}% dev={dv.mean():+7.1f}({len(dv)}) val={vl.mean():+7.1f}({len(vl)}) worst={t.pts.min():+.0f}")
print("\nentry delay (th=1.0): ", {dl:round(events(1.0,dl).pts.mean(),1) for dl in (1,2,3)})
# random-day baseline: same sim, every eligible day, n-matched permutation
allp=np.array([r[0]-COST for i in range(141,n-8) if (r:=sim(i+1,1))]); print("\nall-days mean pts:",round(allp.mean(),1),"n",len(allp))
t=events(1.0); obs=t.pts.mean(); rng=np.random.default_rng(0)
perm=[rng.choice(allp,len(t),replace=False).mean() for _ in range(20000)]
print("permutation p (random days, same n) for mean >= obs:",(np.array(perm)>=obs).mean(), " obs",round(obs,1))
print("\nevents:"); print(t.assign(y=t.sig.dt.year).to_string(index=False))
# cost stress
for c in (0,1.5,5,10): print("cost",c,"mean",round((t.pts+COST-c).mean(),1))
