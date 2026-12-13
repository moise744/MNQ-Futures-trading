"""Historical-data stress of the four-stream MNQ book (H_S hybrid, CAA1 filtered, MDEHV1, D2N), 2021-2025 monthly P&L, 1 contract each.
Joint block bootstrap of MONTHS (block=3, preserves cross-stream correlation and short autocorrelation), 5,000 paths, horizons 12 and 36 months.
Also a 'haircut' variant that removes 30% of each stream's mean (in-sample optimism disclosure). Not a forecast; resampling of a short, partly in-sample history."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
R='reports/'
def monthly(s): return s.groupby(s.index.to_period('M')).sum()
hs=pd.read_csv(R+'hs_calibrated_hybrid_trade_log_2021_2025.csv',parse_dates=['exit_date']).set_index('exit_date').gross_usd
ca=pd.read_csv(R+'mnq_caa1_filtered_trade_log_2020_2025.csv',parse_dates=['trade_date']).set_index('trade_date').net_pnl_usd
md=pd.read_csv(R+'mnq_multiday_highvol_trade_log_2020_2025.csv'); md=md.assign(d=pd.to_datetime(md.exit_date)).set_index('d').net_pnl_usd
d2=pd.read_csv(R+'mbo_d2n_trade_log_full_2020_2026.csv'); print(list(d2.columns))
d2=d2.assign(d=pd.to_datetime(d2.entry_date)).set_index('d').net_usd
S={"H_S":hs,"CAA1f":ca,"MDEHV1":md,"D2N":d2}
idx=pd.period_range('2021-01','2025-12',freq='M')
M=pd.DataFrame({k:monthly(v).reindex(idx).fillna(0.0) for k,v in S.items()})
B=M.sum(axis=1).values; A=M.values
print("history: monthly mean $%.0f sd $%.0f, losing months %d/60" % (B.mean(),B.std(ddof=1),(B<0).sum()))
rng=np.random.default_rng(7); BL=3
def paths(H,haircut,n=5000):
    X=A.copy()
    if haircut: X=X-0.3*X.mean(axis=0)
    tot=X.sum(axis=1); T=len(tot); out=[]
    for _ in range(n):
        seq=[]
        while len(seq)<H:
            s=rng.integers(0,T); seq+= [tot[(s+k)%T] for k in range(BL)]
        out.append(seq[:H])
    return np.array(out)
for hc in (False,True):
    for H in (12,36):
        P=paths(H,hc); eq=P.cumsum(axis=1); dd=(eq-np.maximum.accumulate(np.hstack([np.zeros((len(P),1)),eq]),axis=1)[:,1:]).min(axis=1)
        tot=P.sum(axis=1)
        print("%s H=%2d mo | total $ p5/p25/p50/p75: %6.0f %6.0f %6.0f %6.0f | P(total<0) %.3f | maxDD p50/p95/p99: %6.0f %6.0f %6.0f | losing months %.1f%% | worst month p5 %.0f" % (
            "haircut30%" if hc else "as-history", H, *np.percentile(tot,[5,25,50,75]), (tot<0).mean(), *np.percentile(dd,[50,5,1]), 100*(P<0).mean(), np.percentile(P.min(axis=1),5)))
