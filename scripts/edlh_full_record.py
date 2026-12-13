"""EDLH1 (frozen rule, reports/FREEZE_EDLH1_V23_71.md) full historical record on MNQ, 1 contract, net 1.5 pt ($3).
2020-2025 = inspected history; Jan-May 2026 = fresh (S2 sign check). Descriptive engineering only; no rule change.
Outputs: reports/edlh_trade_log.csv, reports/EDLH_FULL_RECORD.md, reports/edlh_site_data.json"""
import json, pickle
import numpy as np, pandas as pd
NY = 'America/New_York'; PV = 2.0; COST = 1.5
rng = np.random.default_rng(11)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); keys = sorted(k for k in D if k.year >= 2019)
rows = []
for k in keys:
    g = D[k]
    if len(g) < 380: continue
    a = g.close.get(pd.Timestamp(f'{k} 15:00', tz=NY)); z = g.close.get(pd.Timestamp(f'{k} 15:59', tz=NY))
    if a is None or z is None: continue
    w = g.loc[pd.Timestamp(f'{k} 15:01', tz=NY):pd.Timestamp(f'{k} 15:59', tz=NY)]
    rows.append(dict(day=pd.Timestamp(k), o=g.open.iloc[0], a=a, z=z, hh=w.high.max(), ll=w.low.min()))
S = pd.DataFrame(rows); S['m'] = (S.a / S.o - 1) * 1e4
sc = S.m.abs() / S.m.abs().rolling(20).mean().shift(1); S['ev'] = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9)
T = S[S.ev & (S.day.dt.year >= 2020)].copy(); s = np.sign(T.m)
T['side'] = np.where(s > 0, 'LONG (up day)', 'SHORT (down day)'); T['entry'] = T.a; T['exit'] = T.z
T['gross_pts'] = s * (T.z - T.a); T['net_pts'] = T.gross_pts - COST; T['net_usd'] = T.net_pts * PV
T['mae'] = np.where(s > 0, T.ll - T.a, T.a - T.hh); T['mfe'] = np.where(s > 0, T.hh - T.a, T.a - T.ll)
T['period'] = np.where(T.day.dt.year >= 2026, 'fresh 2026', 'history 2020-25')
T[['day', 'side', 'm', 'entry', 'exit', 'gross_pts', 'net_pts', 'net_usd', 'mae', 'mfe', 'period']].to_csv('reports/edlh_trade_log.csv', index=False)
H = T[T.period == 'history 2020-25']; F = T[T.period == 'fresh 2026']
def streak(x):
    b = c = w = cw = 0
    for v in x:
        c = c + 1 if v > 0 else 0; cw = cw + 1 if v <= 0 else 0; b = max(b, c); w = max(w, cw)
    return b, w
def per(X, freq):
    p = X.groupby(X.day.dt.to_period(freq)).net_usd.sum(); return p
def summary(X):
    u = X.net_usd; wn, ls = u[u > 0], u[u <= 0]; eq = u.cumsum()
    bs, ws = streak(u)
    out = dict(trades=int(len(X)), per_year=round(len(X) / max(1, X.day.dt.year.nunique()), 1), mean_pts=round(X.net_pts.mean(), 2), median_pts=round(X.net_pts.median(), 2),
               win=round((u > 0).mean() * 100, 1), avg_win=round(wn.mean(), 2) if len(wn) else 0, avg_loss=round(ls.mean(), 2) if len(ls) else 0,
               pf=round(wn.sum() / -ls.sum(), 2) if len(ls) and ls.sum() else None, best=round(u.max(), 2), worst=round(u.min(), 2), total=round(u.sum(), 2),
               maxdd=round((eq - eq.cummax()).min(), 2), win_streak=bs, loss_streak=ws, mae_med=round(X.mae.median(), 1), mae_p10=round(X.mae.quantile(.1), 1),
               mfe_med=round(X.mfe.median(), 1), mfe_p90=round(X.mfe.quantile(.9), 1))
    for f, lab in (('D', 'day'), ('W', 'week'), ('M', 'month')):
        p = per(X, f); out[f'{lab}_n'] = int(len(p)); out[f'{lab}_pos'] = round((p > 0).mean() * 100, 1); out[f'{lab}_best'] = round(p.max(), 2); out[f'{lab}_worst'] = round(p.min(), 2)
    return out
res = {'history': summary(H), 'fresh2026': summary(F) if len(F) else None}
allm = pd.period_range('2020-01', '2025-12', freq='M'); mo = per(H, 'M').reindex(allm, fill_value=0.0)
res['history']['cal_months'] = int(len(mo)); res['history']['months_profit'] = int((mo > 0).sum()); res['history']['months_loss'] = int((mo < 0).sum()); res['history']['months_flat'] = int((mo == 0).sum())
res['monthly'] = {str(k): round(v, 2) for k, v in mo.items()}
res['monthly_2026'] = {str(k): round(v, 2) for k, v in per(F, 'M').items()}
res['yearly'] = {int(y): dict(trades=int(len(g)), net=round(g.net_usd.sum(), 2), mean_pts=round(g.net_pts.mean(), 2), win=round((g.net_usd > 0).mean() * 100, 1),
                              maxdd=round((g.net_usd.cumsum() - g.net_usd.cumsum().cummax()).min(), 2)) for y, g in T.groupby(T.day.dt.year)}
res['side'] = {k: dict(trades=int(len(g)), mean_pts=round(g.net_pts.mean(), 2), win=round((g.net_usd > 0).mean() * 100, 1), total=round(g.net_usd.sum(), 2)) for k, g in H.groupby('side')}
res['dow'] = {['Mon', 'Tue', 'Wed', 'Thu', 'Fri'][k]: dict(trades=int(len(g)), mean_pts=round(g.net_pts.mean(), 2)) for k, g in H.groupby(H.day.dt.weekday)}
res['equity'] = [[str(d.date()), round(v, 2)] for d, v in zip(T.day, T.net_usd.cumsum())]
res['trades'] = [[str(r.day.date()), r.side.split(' ')[0], round(r.m, 1), round(r.net_pts, 2), round(r.mae, 1), round(r.mfe, 1), r.period] for r in T.itertuples()]
res['dist'] = np.histogram(H.net_pts.clip(-250, 250), bins=np.arange(-250, 275, 25))[0].tolist()
# scaling Monte Carlo (bootstrap whole weeks of the HISTORY, 52-week years); scenarios: backtest, half edge, zero edge
wk = {k: g.net_pts.values for k, g in H.groupby(H.day.dt.to_period('W'))}
weeks = pd.period_range(H.day.min().to_period('W'), H.day.max().to_period('W'), freq='W'); wl = [wk.get(k, np.array([])) for k in weeks]
mean = H.net_pts.mean(); scen = {'backtest': 0.0, 'half edge': mean / 2, 'zero edge': mean}
res['scaling'] = {}
for nm, shift in scen.items():
    rows = []
    for n in (1, 2, 3, 5, 10, 20):
        slip = 0.25 * np.sqrt(n / (0.02 * 3700)) if n > 1 else 0.0
        yrs = []
        for _ in range(6000):
            pick = rng.integers(0, len(wl), 52); wkly = np.array([((wl[i] - shift - 2 * slip) * PV * n).sum() for i in pick])
            mo_ = wkly.reshape(13, 4).sum(1); eq = np.cumsum(wkly); dd = (eq - np.maximum.accumulate(np.r_[0, eq])[1:]).min()
            yrs.append((wkly.sum(), (mo_ < 0).mean(), dd))
        Y = np.array(yrs); cap = -np.percentile(Y[:, 2], 1) / 0.20
        rows.append(dict(contracts=n, slip=round(slip, 2), median_year=round(float(np.median(Y[:, 0])), 0), p5_year=round(float(np.percentile(Y[:, 0], 5)), 0),
                         p95_year=round(float(np.percentile(Y[:, 0], 95)), 0), p_loss_year=round(float((Y[:, 0] < 0).mean() * 100), 1),
                         p_loss_month=round(float(Y[:, 1].mean() * 100), 1), dd_p99=round(float(np.percentile(Y[:, 2], 1)), 0), capital=round(float(cap), -2),
                         roc=round(float(np.median(Y[:, 0]) / cap * 100), 1) if cap > 0 else None))
    res['scaling'][nm] = rows
json.dump(res, open('reports/edlh_site_data.json', 'w'), indent=1, default=float)
h = res['history']; print(json.dumps({k: h[k] for k in h}, indent=0)); print('yearly', res['yearly']); print('side', res['side']); print('dow', res['dow'])
print('fresh', res['fresh2026'])
for nm, r in res['scaling'].items(): print(nm, [(x['contracts'], x['median_year'], x['p_loss_year'], x['capital'], x['roc']) for x in r])
