"""Month-end balanced-fund rebalancing pressure -> MNQ, per reports/PREREG_MONTHEND_REBALANCING_V23_23.md.
usage: python scripts/monthend_rebalancing_mnq.py            (discovery, MNQ 2020-2025)
Sessions are passed as a DataFrame with day, open, close, c1500, c1559 so the same code can run on S3 later."""
import pickle, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'
Y = pd.read_csv('data/external_macro/fred_dgs10.csv', parse_dates=['observation_date']).rename(columns={'observation_date': 'date', 'DGS10': 'y'})
Y['y'] = pd.to_numeric(Y.y, errors='coerce'); Y = Y.dropna().set_index('date').y


def y_asof(day):                       # yields dated strictly before `day` (conservative PIT)
    s = Y[Y.index < pd.Timestamp(day)]
    return s.iloc[-1]


def run(S, cost, label):
    S = S.sort_values('day').reset_index(drop=True); S['ym'] = S.day.dt.to_period('M')
    months = sorted(S.ym.unique())
    rows = {'end': [], 'mid': []}
    for m in months[1:]:
        g = S[S.ym == m]; prev_close_idx = S.index[S.ym < m][-1]
        if len(g) < 15: continue
        for kind, T in (('end', g.index[-1]), ('mid', g.index[11])):
            def R(through):          # stock minus bond return from prior month-end close to close(through)
                st = S.close[through] / S.close[prev_close_idx] - 1
                dy = y_asof(S.day[through]) - y_asof(S.day[prev_close_idx] + pd.Timedelta(days=1))
                return st - (-8 * dy / 100)
            r4, r1 = R(T - 4), R(T - 1)
            w1 = S.close[T] / S.close[T - 4] - 1
            w2 = (S.c1559[T] - S.c1500[T]) / S.c1500[T] if pd.notna(S.c1500[T]) and pd.notna(S.c1559[T]) else np.nan
            w3 = (S.c1559[T] - S.open[T]) / S.open[T] if pd.notna(S.c1559[T]) else np.nan
            rows[kind].append(dict(day=S.day[T], q=S.day[T].month in (3, 6, 9, 12), r4=r4, r1=r1, w1=w1 * 1e4, w2=w2 * 1e4, w3=w3 * 1e4))
    for kind in ('end', 'mid'):
        X = pd.DataFrame(rows[kind]); X['half'] = np.where(X.day.dt.year <= 2022, 'H1', 'H2') if label == 'MNQ' else np.where(X.day.dt.year <= 2015, 'H1', 'H2')
        print(f'\n== {label} {kind.upper()} (n={len(X)})')
        ps = []
        for w, r in (('w1', 'r4'), ('w2', 'r1'), ('w3', 'r1')):
            Z = X.dropna(subset=[w]); t = stats.spearmanr(Z[r], Z[w]); ps.append(t.pvalue)
            q = Z[Z.q]; tq = stats.spearmanr(q[r], q[w])
            net = -np.sign(Z[r]) * Z[w] - cost
            print(f'  {w.upper()}: rho {t.correlation:+.3f} p {t.pvalue:.3f} | halves', {h: round(stats.spearmanr(g[r], g[w]).correlation, 3) for h, g in Z.groupby('half')},
                  f'| qtr-end rho {tq.correlation:+.3f} (n{len(q)}, p {tq.pvalue:.3f}) | trade net {net.mean():+.2f}bp', {h: round(net[g.index].mean(), 1) for h, g in Z.groupby('half')})
        print('  Holm:', np.round(multipletests(ps, method='holm')[1], 3))
        X.to_csv(f'reports/monthend_rebalancing_{label}_{kind}.csv', index=False)


if __name__ == '__main__':
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    rows = []
    for k in sorted(D):
        if not (pd.Timestamp('2019-12-01').date() <= k < pd.Timestamp('2026-01-01').date()): continue
        g = D[k]
        rows.append(dict(day=pd.Timestamp(k), open=g.open.iloc[0], close=g.close.iloc[-1],
                         c1500=g.close.get(pd.Timestamp(f'{k} 15:00', tz=NY)), c1559=g.close.get(pd.Timestamp(f'{k} 15:59', tz=NY))))
    S = pd.DataFrame(rows)
    mo = np.mean([D[k].open.iloc[0] for k in D if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date()])
    run(S, 1.5 / mo * 1e4, 'MNQ')
