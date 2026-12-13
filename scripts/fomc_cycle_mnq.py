"""FOMC-cycle even weeks -> MNQ, per reports/PREREG_FOMC_CYCLE_V23_31.md. Discovery MNQ 2020-2025 (RTH cache)."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests


def cycle_weeks(sessions, fomc):
    """sessions: sorted list of Timestamps (trading days). Returns Series week index k (0..7) or NaN, causal by construction
    (FOMC dates are scheduled in advance)."""
    pos = {d: i for i, d in enumerate(sessions)}
    idx = [pos.get(f) for f in fomc]
    idx = [i for i in idx if i is not None]
    k = pd.Series(np.nan, index=sessions)
    for j, i0 in enumerate(idx):
        i_next = idx[j + 1] if j + 1 < len(idx) else len(sessions) + 1
        for i in range(i0 - 1, min(i_next - 1, len(sessions))):       # day -1 .. day before next meeting's day -1
            if i < 0: continue
            day = i - i0                                               # -1, 0, 1, ...
            w = (day + 1) // 5                                         # week k: [5k-1, 5k+3]
            if w <= 7: k.iloc[i] = w
    return k


if __name__ == '__main__':
    F = pd.to_datetime(pd.read_csv('data/external_macro/fomc_meeting_dates.csv').fomc_statement_date)
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    keys = sorted(k for k in D if pd.Timestamp('2019-10-01').date() <= k < pd.Timestamp('2026-01-01').date())
    S = [pd.Timestamp(k) for k in keys]
    k = cycle_weeks(S, list(F))
    # boundary check: statement day is week 0, day -1 week 0, day +4 week 1, day +9 week 2
    i0 = S.index(pd.Timestamp('2023-03-22')); assert k.iloc[i0] == 0 and k.iloc[i0 - 1] == 0 and k.iloc[i0 + 4] == 1 and k.iloc[i0 + 9] == 2
    rows = []
    for i, kk in enumerate(keys):
        if i == 0: continue
        g = D[kk]; prev = D[keys[i - 1]]
        rows.append(dict(day=S[i], k=k.iloc[i], rth=g.close.iloc[-1] - g.open.iloc[0], cc=g.close.iloc[-1] - prev.close.iloc[-1]))
    X = pd.DataFrame(rows); X = X[(X.day >= '2020-01-01')].dropna(subset=['k'])
    X['even'] = X.k % 2 == 0; X['half'] = np.where(X.day.dt.year <= 2022, 'H1', 'H2')
    print('sessions', len(X), '| by week mean RTH pts:', X.groupby('k').rth.mean().round(1).to_dict())
    ps = []
    for lab, Z, col in [('C1 RTH even-odd', X, 'rth'), ('C2 RTH even-odd ex wk0', X[X.k != 0], 'rth'), ('C3 close-close even-odd', X, 'cc')]:
        a, b = Z[Z.even][col], Z[~Z.even][col]
        p = stats.ttest_ind(a, b, equal_var=False, alternative='greater').pvalue; ps.append(p)
        print(f'{lab}: even {a.mean():+.1f} (n{len(a)}) odd {b.mean():+.1f} (n{len(b)}) diff {a.mean() - b.mean():+.1f} one-sided p {p:.3f} | halves',
              {h: round(g[g.even][col].mean() - g[~g.even][col].mean(), 1) for h, g in Z.groupby('half')},
              '| years', {y: round(g[g.even][col].mean() - g[~g.even][col].mean(), 1) for y, g in Z.groupby(Z.day.dt.year)})
    print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
    ev = X[X.even].rth - 1.5
    print(f'trade: long RTH on even-week days net {ev.mean():+.2f} (n{len(ev)}, p {stats.ttest_1samp(ev, 0).pvalue:.3f}) | all days long {(X.rth - 1.5).mean():+.2f}')
