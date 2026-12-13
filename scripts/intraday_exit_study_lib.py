"""Shared exit-rule simulator on per-trade minute paths (long or short via sign). Conservative convention: within one bar the ADVERSE side is tested first
(stop before target/trail-raise), a stop filled at the stop price (no gap-through modelled), trail levels use the running peak through the PRIOR bar only."""
import numpy as np, pandas as pd
def sim(p, d=1, stop=None, trail=None, arm=0.0, be=None, target=None, time_exit=None, half_target=None):
    e=p['entry']; hi=(p['hi']-e)*d if d==1 else (e-p['lo']); lo=(p['lo']-e)*d if d==1 else (e-p['hi']); cl=(p['cl']-e)*d
    if d==-1: hi,lo=(e-p['lo']),(e-p['hi'])   # favourable, adverse in points relative to entry
    n=len(cl); T=p['t']; last=n-1
    if time_exit is not None:
        idx=np.where(T>=time_exit)[0]; last=idx[0] if len(idx) else n-1
    peak=0.0; cur_stop=-stop if stop is not None else -1e9; armed = (arm==0.0 and trail is not None)
    half_done=False; half_pnl=0.0
    for i in range(last+1):
        if lo[i]<=cur_stop: 
            res=min(cur_stop, cl[i-1]) if i>0 else cur_stop   # gap-through: cannot fill better than where the market already closed (previous close proxy for the open)
            return _fin(res,half_done,half_pnl)
        if target is not None and hi[i]>=target: return _fin(target,half_done,half_pnl)
        if half_target is not None and not half_done and hi[i]>=half_target: half_done=True; half_pnl=half_target
        peak=max(peak,hi[i])
        if trail is not None:
            if peak>=arm: armed=True
            if armed: cur_stop=max(cur_stop,peak-trail)
        if be is not None and peak>=be: cur_stop=max(cur_stop,0.0)
    return _fin(cl[last],half_done,half_pnl)
def _fin(res,half_done,half_pnl): return 0.5*half_pnl+0.5*res if half_done else res
def stats(pnl, cost, years):
    x=np.array(pnl)-cost; eq=np.cumsum(x); dd=(eq-np.maximum.accumulate(np.concatenate([[0],eq]))[1:]).min() if len(x) else 0
    return dict(n=len(x),tot=x.sum(),mean=x.mean() if len(x) else 0,win=(x>0).mean() if len(x) else 0,dd=dd,worst=x.min() if len(x) else 0)
