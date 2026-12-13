"""Period statistics for EARN and HVM (v22.525): per trade, week, month, quarter, year; streaks; drawdown depth and
duration; 1 MNQ contract ($2/pt), net of 1.5pt. 2020-01..2026-05 (2026 = Jan-May only). Also HVM+EARN combined."""
import numpy as np, pandas as pd
E=pd.read_csv('reports/earn_trades_2020_2026.csv',parse_dates=['day']).set_index('day').net*2
H=pd.read_csv('reports/hvm_trades_2020_2026.csv',parse_dates=['day']).set_index('day').net*2
def streak(x):
    s=np.sign(x.values); best=[0,0]; cur=0; prev=0
    for v in s:
        cur=cur+1 if v==prev and v!=0 else 1; prev=v
        if v>0: best[0]=max(best[0],cur)
        if v<0: best[1]=max(best[1],cur)
    return best
def dd(x):
    cs=x.cumsum(); peak=cs.cummax(); d=cs-peak; i=d.idxmin()
    rec=cs[cs.index>i]; rec=rec[rec>=peak[i]]; dur=(rec.index[0]-peak[:i][peak[:i]==peak[i]].index[0]).days if len(rec) else None
    return d.min(), dur
for name,x in [('EARN',E),('HVM',H),('EARN+HVM',pd.concat([E,H]).groupby(level=0).sum())]:
    x=x.sort_index(); print(f'\n================ {name} (1 MNQ contract, $ net) ================')
    print(f'trades/days {len(x)} | total ${x.sum():,.0f} | avg ${x.mean():,.0f} | median ${x.median():,.0f} | win {(x>0).mean():.0%} | avg win ${x[x>0].mean():,.0f} avg loss ${x[x<0].mean():,.0f} | payoff {x[x>0].mean()/-x[x<0].mean():.2f} | best ${x.max():,.0f} worst ${x.min():,.0f}')
    w,l=streak(x); d,dur=dd(x); print(f'longest win streak {w}, loss streak {l} | max drawdown ${d:,.0f}, recovery {dur} calendar days' + ('' if dur else ' (not yet recovered)'))
    for lab,rule in [('WEEK','W'),('MONTH','M'),('QUARTER','Q'),('YEAR','Y')]:
        p=x.resample(rule).sum(); p=p[x.resample(rule).size()>0]
        print(f'{lab:8s} periods with trades {len(p):4d} | profitable {(p>0).mean():5.0%} | mean ${p.mean():8,.0f} | median ${p.median():8,.0f} | best ${p.max():8,.0f} | worst ${p.min():8,.0f}')
    y=x.resample('Y').agg(['sum','size']); y.index=y.index.year; print('by year $:',' '.join(f'{i}:{r["sum"]:+,.0f}({int(r["size"])})' for i,r in y.iterrows()))
    m=x.resample('M').sum(); m=m[x.resample('M').size()>0]; t=m.groupby([m.index.year,m.index.month]).sum().unstack().fillna(np.nan)
    print('monthly $ table (rows=year, cols=month; blank = no trade):'); print(t.round(0).to_string(na_rep='.'))
