"""CAA1-filtered exit-rule family study (owner-directed 2026-09-27). Entry frozen; only exits vary. Blocks DEV 2020-22 / VAL 2023-25. Baseline = registered exit (15-bar time exit + 276pt catastrophic stop).
Same pre-registered adoption rule as the D2N study: beat baseline total net pts in BOTH blocks, max DD not worse in either, >=60% of family grid does so. Cost 1.5pt. Events within 15 bars of the close (10) excluded (disclosed)."""
import sys,pickle; sys.path.insert(0,'scripts'); sys.path.insert(0,'.')
import numpy as np
from intraday_exit_study_lib import sim, stats
P=pickle.load(open('reports/_intraday_cache/caa1_paths.pkl','rb')); COST=1.5
blocks=([p for p in P if p['date'].year<=2022],[p for p in P if p['date'].year>=2023])
T=lambda h:'%03d'%h
def run(**k):
    k=dict(k); k.setdefault('time_exit',T(15))
    return [stats([sim(p,p['d'],**k) for p in b],COST,None) for b in blocks]
base=run(stop=276.04); print('n dev/val',[len(b) for b in blocks])
def row(nm,r):
    ok=all(r[i]['tot']>base[i]['tot'] and r[i]['dd']>=base[i]['dd'] for i in (0,1))
    print('%-40s DEV tot %7.0f mean %5.2f dd %7.0f win %.2f | VAL tot %7.0f mean %5.2f dd %7.0f win %.2f | %s'%(nm,r[0]['tot'],r[0]['mean'],r[0]['dd'],r[0]['win'],r[1]['tot'],r[1]['mean'],r[1]['dd'],r[1]['win'],'BEATS' if ok else '')); return ok
row('BASELINE 15bar+cat stop',base); res={}
fam={'hold length (no stop)':[dict(time_exit=T(h)) for h in (5,10,15,20,30,45,60,90)],
 'fixed stop (15 bar)':[dict(stop=s) for s in (5,8,10,15,20,30,50,100)],
 'immediate trail (30 bar)':[dict(trail=t,time_exit=T(30)) for t in (4,6,8,12,16,24)],
 'arm+trail (30 bar)':[dict(arm=a,trail=t,time_exit=T(30)) for a in (4,8,12,16) for t in (4,8,12)],
 'breakeven (15 bar)':[dict(be=a) for a in (3,5,8,12,16)],
 'profit target (30 bar)':[dict(target=t,time_exit=T(30)) for t in (6,10,15,20,30,50)],
 'half off + rest (30 bar)':[dict(half_target=t,time_exit=T(30)) for t in (6,10,15,20)],
 'half off + trail rest (60 bar)':[dict(half_target=t,arm=t,trail=t,time_exit=T(60)) for t in (6,10,15,20)]}
for f,cells in fam.items():
    print('---',f); oks=[row(str(c),run(**c)) for c in cells]; res[f]=round(float(np.mean(oks)),2)
print('--- share of grid beating baseline:',res)
