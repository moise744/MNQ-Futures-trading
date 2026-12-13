"""Per-trade forward minute paths (up to 90 bars, same trading day only) for every CAA1-filtered event 2020-2025 (2026 excluded: reconstructed data). Saves reports/_intraday_cache/caa1_paths.pkl"""
import sys,pickle; sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
from pathlib import Path
import numpy as np, pandas as pd
exec(open('scripts/caa1_asif_live_parity.py').read().split("print('engine events:'")[0])   # builds rth, ev (filtered events) exactly as the parity-checked pipeline
pos={ts:i for i,ts in enumerate(rth.index)}; H=rth.high.values; L=rth.low.values; C=rth.close.values; D=rth.trade_date.values; out=[]
for ts,r in ev.iterrows():
    i=pos[ts]; j=i+1
    while j<len(rth) and D[j]==D[i] and j<=i+90: j+=1
    if j-i-1<15: continue
    out.append(dict(date=pd.Timestamp(r.trade_date),ts=ts,d=int(r.test_dir),entry=float(C[i]),hi=H[i+1:j],lo=L[i+1:j],cl=C[i+1:j],t=np.array(['%03d'%(k+1) for k in range(j-i-1)])))
Path('reports/_intraday_cache').mkdir(exist_ok=True); pickle.dump(out,open('reports/_intraday_cache/caa1_paths.pkl','wb')); print(len(out),'of',len(ev))
