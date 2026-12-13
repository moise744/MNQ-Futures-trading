"""CAA1-filtered entry-delay sensitivity (execution realism): enter k bars after the signal bar's close (at that bar's close), exit 15 bars after the delayed entry, net 1.5pt. DEV/VAL split."""
import sys,pickle; sys.path.insert(0,'scripts'); sys.path.insert(0,'.')
import numpy as np
P=pickle.load(open('reports/_intraday_cache/caa1_paths.pkl','rb')); print('k  block   n   mean net   win')
for k in (0,1,2,3,5):
    for nm,lo,hi in (('DEV',2020,2022),('VAL',2023,2025)):
        x=[]
        for p in P:
            if not lo<=p['date'].year<=hi or len(p['cl'])<15+k: continue
            e=p['entry'] if k==0 else p['cl'][k-1]; x.append((p['cl'][k+14]-e)*p['d']-1.5)
        x=np.array(x); print('%d  %s  %3d  %+7.2f  %.2f'%(k,nm,len(x),x.mean(),(x>0).mean()))
