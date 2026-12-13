"""Intraday book with the two new marginal leads (v22.523): D2N, CAA1 filtered, Monday-RTH, NDC2 + EARN + HVM,
1 MNQ contract each ($2/pt), daily/monthly correlation, combined risk, joint monthly block bootstrap. Scenario view:
NDC2/EARN/HVM are MARGINAL and unregistered; in-sample caveats apply."""
import numpy as np, pandas as pd
R='reports/'
d2=pd.read_csv(R+'mbo_d2n_trade_log_full_2020_2026.csv'); d2=d2.assign(d=pd.to_datetime(d2.entry_date)).set_index('d').net_usd
ca=pd.read_csv(R+'mnq_caa1_filtered_trade_log_2020_2025.csv',parse_dates=['trade_date']).set_index('trade_date').net_pnl_usd
mo=pd.concat([pd.read_csv(R+'monday_rth_strategy_trade_log.csv'),pd.read_csv(R+'monday_rth_strategy_2025_holdout_trade_log.csv')]); mo=mo.assign(d=pd.to_datetime(mo.date)).set_index('d').net_pts_MEDIUM*2.0
nd=pd.read_csv(R+'ndc2_trade_log_2020_2026.csv',parse_dates=['nd']).set_index('nd').net_usd
ea=pd.read_csv(R+'earn_trades_2020_2026.csv',parse_dates=['day']).set_index('day').net*2.0
hv=pd.read_csv(R+'hvm_trades_2020_2026.csv',parse_dates=['day']).set_index('day').net*2.0
S={'D2N':d2,'CAA1f':ca,'MonRTH':mo,'NDC2':nd,'EARN':ea,'HVM':hv}
Dd=pd.DataFrame({k:v.groupby(level=0).sum() for k,v in S.items()}).fillna(0); Dd=Dd[(Dd.index>='2021-01-01')&(Dd.index<'2026-01-01')]
print('== per stream 2021-2025, 1 contract: $/yr, trades/yr'); [print(f'  {k:7s} ${S[k][(S[k].index>="2021")&(S[k].index<"2026")].sum()/5:8,.0f}/yr  {((S[k].index>="2021")&(S[k].index<"2026")).sum()/5:5.1f} trades/yr') for k in S]
M=Dd.resample('M').sum(); print('\n== monthly correlation'); print(M.corr().round(2))
print('\n== daily correlation (days where both trade are not required)'); print(Dd.corr().round(2).loc[['EARN','HVM']])
for name,cols in [('OLD 4 (D2N,CAA1f,MonRTH,NDC2)',['D2N','CAA1f','MonRTH','NDC2']),('ALL 6',list(S))]:
    m=M[cols].sum(axis=1); d=Dd[cols].sum(axis=1); cs=d.cumsum()
    print(f'\n== {name}: ${m.sum()/5:,.0f}/yr | monthly mean ${m.mean():,.0f} sd ${m.std():,.0f} SR_m {m.mean()/m.std():.2f} | losing months {(m<0).sum()}/60 | worst month ${m.min():,.0f} | worst day ${d.min():,.0f} | max DD ${(cs-cs.cummax()).min():,.0f}')
    rng=np.random.default_rng(1); v=m.to_numpy(); tot=[];dd=[]
    for _ in range(5000):
        s=np.concatenate([v[i:i+3] for i in rng.integers(0,len(v)-2,4)])[:12]; c=np.cumsum(s); tot.append(s.sum()); dd.append((c-np.maximum.accumulate(np.r_[0,c])[1:]).min())
    print(f'   bootstrap 12m total p5/p50/p95 ${np.percentile(tot,5):,.0f}/${np.percentile(tot,50):,.0f}/${np.percentile(tot,95):,.0f}, P(loss yr) {np.mean(np.array(tot)<0):.1%}, 12m max DD p95 ${np.percentile(dd,5):,.0f}')
