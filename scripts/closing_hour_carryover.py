"""Prior-day closing-hour direction -> next morning (v22.529). Pre-registered before any result. MNQ RTH cache.
C1: sign(close 15:59 - close 14:59, prior session) -> trade next session 09:30 open -> 10:29 close (continuation).
C2: same, only when |prior last hour|/ATR20 is in the top tercile (expanding, causal).
Net of 1.5; the fade is the mirror (significantly negative net). Skip >1.5% opening gaps (roll guard).
DEV 2020-22 / VAL 2023-25 / 2026; survival net>0 & p<.05 both blocks, or FADE if net<-1.5-? significant both."""
import pickle, numpy as np, pandas as pd
from scipy import stats
D=pickle.load(open('reports/_intraday_cache/rth_days.pkl','rb')); ds=sorted(D); R=[]; ranges=[]
for a,b in zip(ds[:-1],ds[1:]):
    ga,gb=D[a],D[b]
    ranges.append(ga.high.max()-ga.low.min())
    if len(ga)<390 or len(gb)<390 or len(ranges)<20: continue
    if abs(gb.open.iloc[0]/ga.close.iloc[-1]-1)>.015: continue
    lh=ga.close.iloc[389]-ga.close.iloc[329]
    if lh==0: continue
    R.append(dict(day=pd.Timestamp(b),lh=lh/np.mean(ranges[-20:]),out=np.sign(lh)*(gb.close.iloc[59]-gb.open.iloc[0])))
X=pd.DataFrame(R); X['hi']=X.lh.abs()>X.lh.abs().expanding(250).quantile(2/3).shift(1)
X['blk']=X.day.dt.year.map(lambda y:'DEV' if y<=2022 else ('VAL' if y<=2025 else 'F26'))
for lab,m in [('C1 all',X.lh.abs()>=0),('C2 big last hour',X.hi)]:
    print(lab)
    for bb,g in X[m].groupby('blk'): n=g.out-1.5; f=-g.out-1.5; print(f'   {bb}: n={len(g):4d} cont net={n.mean():+6.2f} (p {stats.ttest_1samp(n,0).pvalue:.3f}) | fade net={f.mean():+6.2f} (p {stats.ttest_1samp(f,0).pvalue:.3f})')
