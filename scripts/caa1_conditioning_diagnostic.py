"""CAA1-filtered conditioning diagnostic (owner-directed 2026-09-27): does any CAUSAL, pre-entry feature separate better from worse trades in BOTH blocks?
Pre-registered features (all known at entry): hour bucket (open 09:30-10:00 / mid 10:00-14:00 / late 14:00+), signal number within the day (1st vs later), direction (long/short),
test-side (tested prior HIGH vs prior LOW), vol_ratio tercile, overnight-range-ratio tercile within the filtered set. Outcome = registered exit (15 bar, net 1.5pt).
Rule: a bucket is 'informative' only if its mean differs from the rest in the SAME direction in DEV(2020-22) and VAL(2023-25) with block-bootstrap p<0.10 in each. Holm(#tests) reported."""
import sys,pickle; sys.path.insert(0,'scripts'); sys.path.insert(0,'.')
import numpy as np, pandas as pd
from engine.features.significance import block_bootstrap_difference
exec(open('scripts/caa1_asif_live_parity.py').read().split("print('engine events:'")[0])
P=pickle.load(open('reports/_intraday_cache/caa1_paths.pkl','rb')); from intraday_exit_study_lib import sim
rows=[]
for p in P:
    r=ev.loc[p['ts']]; pnl=sim(p,p['d'],stop=276.04,time_exit='015')-1.5
    et=p['ts'].tz_convert('America/New_York'); rows.append(dict(date=p['date'],ts=p['ts'],d=p['d'],pnl=pnl,hm=et.hour*60+et.minute,vr=r.get('vol_ratio',np.nan),orr=r['r'],day=r['trade_date']))
df=pd.DataFrame(rows).sort_values('ts').reset_index(drop=True); df['nth']=df.groupby('day').cumcount()+1
print('columns of ev:',list(ev.columns)); 
df['hour']=np.where(df.hm<600,'open',np.where(df.hm<840,'mid','late')); df['first']=np.where(df.nth==1,'1st','later'); df['dir']=np.where(df.d>0,'long','short')
if 'test_side' in ev.columns: df['side']=ev.loc[df.ts,'test_side'].values
for c in ('vr','orr'):
    if df[c].notna().sum()>50: df[c+'_t']=pd.qcut(df[c].rank(method='first'),3,labels=['lo','mid','hi'])
print('n',len(df),'mean',df.pnl.mean().round(2))
tests=[]
def cmp(feat):
    for lev in df[feat].dropna().unique():
        out=[]
        for lo,hi in ((2020,2022),(2023,2025)):
            b=df[(df.date.dt.year>=lo)&(df.date.dt.year<=hi)]; a=b[b[feat]==lev].pnl.values; c=b[b[feat]!=lev].pnl.values
            if len(a)<15 or len(c)<15: out.append((len(a),np.nan,np.nan)); continue
            r=block_bootstrap_difference(a,c,block_size_a=5,block_size_b=5,n_bootstrap=2000,seed=0); out.append((len(a),r.point_estimate,r.p_value))
        tests.append((feat,lev,out))
for f in ['hour','first','dir']+(['side'] if 'side' in df else [])+[c for c in ('vr_t','orr_t') if c in df]: cmp(f)
for f,l,o in tests:
    same=(o[0][1]*o[1][1]>0) if not (np.isnan(o[0][1]) or np.isnan(o[1][1])) else False
    flag='INFORMATIVE' if same and o[0][2]<0.10 and o[1][2]<0.10 else ''
    print('%-6s %-6s DEV n=%3d diff %+6.2f p=%.3f | VAL n=%3d diff %+6.2f p=%.3f %s'%(f,l,o[0][0],o[0][1],o[0][2],o[1][0],o[1][1],o[1][2],flag))
