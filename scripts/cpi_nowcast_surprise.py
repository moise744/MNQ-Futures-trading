"""CPI surprise vs Cleveland Fed nowcast -> MNQ, per reports/PREREG_CPI_NOWCAST_SURPRISE_V23_58.md."""
import json, sys
sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
J = json.load(open('data/prerelease/cleveland_nowcast/nowcast_month_2026-10-02.json'))
rows = []
for ch in J:
    ty, tm = map(int, ch['chart']['subcaption'].split('-'))
    cats = [c for c in ch['categories'][0]['category'] if not c.get('vline')]
    def dt(lbl):
        m, d = map(int, lbl.split('/')); y = ty + (1 if m < tm else 0); return pd.Timestamp(y, m, d)
    ser = {s['seriesname']: [(dt(c['label']), float(e['value'])) for c, e in zip(cats, s['data']) if e.get('value') not in (None, '')] for s in ch['dataset']}
    act = ser.get('Actual CPI Inflation', []); actc = ser.get('Actual Core CPI Inflation', [])
    if not act: continue
    rel = act[0][0]; pre = [v for d, v in ser.get('CPI Inflation', []) if d < rel]; prec = [v for d, v in ser.get('Core CPI Inflation', []) if d < rel]
    if not pre: continue
    rows.append(dict(target=f'{ty}-{tm:02d}', rel=rel, actual=act[0][1], now=pre[-1], actual_core=actc[0][1] if actc else np.nan, now_core=prec[-1] if prec else np.nan))
N = pd.DataFrame(rows).sort_values('rel').reset_index(drop=True)
N['s_now'] = N.actual - N.now; N['s_core'] = N.actual_core - N.now_core; N['s_naive'] = N.actual - N.actual.shift(1)
assert (N.rel.dt.weekday < 5).all(), 'release on a weekend: date parsing error'
print('CPI releases parsed', len(N), N.rel.min().date(), N.rel.max().date(), '| mean |s_now| %.3f, |s_naive| %.3f' % (N.s_now.abs().mean(), N.s_naive.abs().mean()))
from scripts.wsgta_method_backtest import load
M = load()['old']; M = M[~M.index.duplicated()].sort_index(); c = M.close
R = []
for x in N.itertuples():
    if not (2020 <= x.rel.year <= 2025): continue
    d = x.rel.date(); g = lambda hm: c.get(pd.Timestamp(f'{d} {hm}', tz=NY))
    a, b, o, z = g('08:29'), g('09:29'), M.open.get(pd.Timestamp(f'{d} 09:30', tz=NY)), g('15:59')
    if None in (a, b, o, z): continue
    R.append(dict(rel=x.rel, s_now=x.s_now, s_core=x.s_core, s_naive=x.s_naive, pre=b - a, rth=z - o))
X = pd.DataFrame(R); X['half'] = np.where(X.rel.dt.year <= 2022, 'H1', 'H2')
print('release days with MNQ data 2020-2025:', len(X))
ps = []
for lab, a, b in (('C1 s_now -> pre-open', 's_now', 'pre'), ('C2 s_now -> RTH', 's_now', 'rth'), ('C3 s_core -> RTH', 's_core', 'rth')):
    Z = X.dropna(subset=[a]); r = stats.spearmanr(Z[a], Z[b]); ps.append(r.pvalue)
    print(f'{lab}: rho {r.correlation:+.3f} p {r.pvalue:.3f} | halves', {h: round(stats.spearmanr(g[a], g[b]).correlation, 3) for h, g in Z.groupby('half')})
rng = np.random.default_rng(3); Z = X.dropna(subset=['s_now', 's_naive']); diffs = []
for _ in range(5000):
    s = Z.sample(len(Z), replace=True, random_state=int(rng.integers(1e9)))
    diffs.append(abs(stats.spearmanr(s.s_now, s.pre).correlation) - abs(stats.spearmanr(s.s_naive, s.pre).correlation))
diffs = np.array(diffs); ps.append((diffs <= 0).mean())
print(f'C4 |rho(now)| - |rho(naive)| vs pre-open: {abs(stats.spearmanr(Z.s_now, Z.pre).correlation) - abs(stats.spearmanr(Z.s_naive, Z.pre).correlation):+.3f} (bootstrap P(<=0) {ps[-1]:.3f}); rho naive {stats.spearmanr(Z.s_naive, Z.pre).correlation:+.3f}')
print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
sg = -1; net = sg * np.sign(X.s_now) * X.rth - 1.5
print(f'trade (short RTH if hot, long if cool): net {net.mean():+.2f} (p {stats.ttest_1samp(net, 0).pvalue:.3f}) | halves', {h: round(net[g.index].mean(), 1) for h, g in X.groupby('half')})
X.to_csv('reports/cpi_nowcast_surprise_days.csv', index=False)
