"""Settlement-at-the-open days -> MNQ opening reversal, per reports/PREREG_SOQ_SETTLEMENT_OPEN_V23_33.md (MNQ 2020-2025)."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
NY = 'America/New_York'


def third_fridays(y0, y1, sessions):
    out = []
    for y in range(y0, y1 + 1):
        for m in range(1, 13):
            d = pd.Timestamp(y, m, 15) + pd.offsets.Week(weekday=4) if pd.Timestamp(y, m, 15).weekday() != 4 else pd.Timestamp(y, m, 15)
            d = pd.date_range(pd.Timestamp(y, m, 1), periods=31, freq='D'); fr = [x for x in d if x.month == m and x.weekday() == 4][2]
            out.append(fr if fr in sessions else fr - pd.Timedelta(days=1))
    return out


def vix_expiries(y0, y1, sessions):
    out = []
    for y in range(y0, y1 + 1):
        for m in range(1, 13):
            nm = pd.Timestamp(y, m, 1) + pd.offsets.MonthBegin(1)
            fr = [x for x in pd.date_range(nm, periods=31, freq='D') if x.month == nm.month and x.weekday() == 4][2]
            base = fr if fr in sessions else fr - pd.offsets.BDay(1)
            out.append(base - pd.Timedelta(days=30))
    return out


if __name__ == '__main__':
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    keys = sorted(k for k in D if pd.Timestamp('2020-01-01').date() <= k < pd.Timestamp('2026-01-01').date())
    S = set(pd.Timestamp(k) for k in keys)
    vx = vix_expiries(2020, 2025, S)
    chk = [pd.Timestamp(x) for x in ['2023-01-18', '2023-02-15', '2023-03-22', '2023-04-19', '2023-05-17', '2023-06-21', '2023-07-19', '2023-08-16', '2023-09-20', '2023-10-18', '2023-11-15', '2023-12-20']]
    got = [x for x in vx if x.year == 2023]
    print('VIX 2023 rule vs known:', 'MATCH' if got == chk else f'MISMATCH {[(a.date(), b.date()) for a, b in zip(got, chk) if a != b]}')
    tf = set(third_fridays(2020, 2025, S)); vx = set(v for v in vx if v in S)
    rows = []
    for k in keys:
        g = D[k]; c = g.close; d = pd.Timestamp(k)
        o = g.open.iloc[0]; c934, c1030, c1559 = (c.get(pd.Timestamp(f'{k} {t}', tz=NY)) for t in ('09:34', '10:30', '15:59'))
        if None in (c934, c1030, c1559): continue
        rows.append(dict(day=d, F=c934 - o, Y1=c1030 - c934, Y2=c1559 - c934, tf=int(d in tf), vx=int(d in vx)))
    X = pd.DataFrame(rows); X['half'] = np.where(X.day.dt.year <= 2022, 'H1', 'H2')
    print(f'sessions {len(X)} | 3rd-Fri {X.tf.sum()} | VIX-Wed {X.vx.sum()}')
    ps, labs = [], []
    for ev in ('tf', 'vx'):
        for y in ('Y1', 'Y2'):
            Fs = X.F / X.F.std(); Z = pd.DataFrame({'F': Fs, 'ev': X[ev], 'Fx': Fs * X[ev]})
            m = sm.OLS(X[y], sm.add_constant(Z)).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
            p = m.pvalues.Fx / 2 if m.params.Fx < 0 else 1 - m.pvalues.Fx / 2; ps.append(p); labs.append(f'{ev}-{y}')
            hb = {h: round(sm.OLS(X.loc[g.index, y], sm.add_constant(Z.loc[g.index])).fit().params.Fx, 2) for h, g in X.groupby('half')}
            print(f'{ev} {y}: F*ev {m.params.Fx:+.2f}/SD (one-sided p {p:.3f}) | F {m.params.F:+.2f} | halves {hb}')
    print('Holm:', dict(zip(labs, np.round(multipletests(ps, method='holm')[1], 3))))
    for ev in ('tf', 'vx'):
        E = X[X[ev] == 1]; net = -np.sign(E.F) * E.Y1 - 1.5
        print(f'fade-F trade on {ev} days 09:35->10:30: net {net.mean():+.2f} (n{len(net)}, p {stats.ttest_1samp(net, 0).pvalue:.3f}) | halves',
              {h: round(net[g.index].mean(), 1) for h, g in E.groupby('half')}, '| same trade other days', round((-np.sign(X[X[ev] == 0].F) * X[X[ev] == 0].Y1 - 1.5).mean(), 2))
