import sys; sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import pandas as pd, numpy as np
from scripts.hs_fundamental_broad_overlay import build_flags, asof
tr=pd.read_csv('reports/hs_fundamental_flags_trade_log.csv',parse_dates=['entry_date','exit_date'])
S,_,_=build_flags()
for f in ['VXN_HIGH','VIX_HIGH']:
    tr[f]=[bool(asof(S[f],d)) if not pd.isna(asof(S[f],d)) else False for d in tr.entry_date]
    print(f,'overlap with existing is_high_vol: agree=%.2f corr=%.2f'%((tr[f]==tr.is_high_vol).mean(),np.corrcoef(tr[f],tr.is_high_vol)[0,1]))
    for y,g in tr.groupby(tr.exit_date.dt.year):
        a,b=g[g[f]],g[~g[f]]
        print(' ',y,len(a),len(b),'flagged mean %+.0f unflagged %+.0f'%(a.gross_usd.mean() if len(a) else np.nan,b.gross_usd.mean() if len(b) else np.nan))
