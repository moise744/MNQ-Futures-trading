"""Insider state x D2N/CAA1, per reports/PREREG_INSIDER_STATE_X_D2N_CAA1_V23_46.md."""
import sys, zipfile
sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from scripts.build_ndx_insider_flow_dataset import NDX_TICKERS
rows = []
for y in range(2019, 2025):
    for q in range(1, 5):
        try: z = zipfile.ZipFile(f'data/sec_insider/{y}q{q}_form345.zip')
        except FileNotFoundError: continue
        sub = pd.read_csv(z.open('SUBMISSION.tsv'), sep='\t', encoding='latin-1', usecols=['ACCESSION_NUMBER', 'FILING_DATE', 'ISSUERTRADINGSYMBOL'], dtype=str)
        sub = sub[sub.ISSUERTRADINGSYMBOL.isin(NDX_TICKERS)]
        tr = pd.read_csv(z.open('NONDERIV_TRANS.tsv'), sep='\t', encoding='latin-1', usecols=['ACCESSION_NUMBER', 'TRANS_CODE'], dtype=str)
        rows.append(tr[tr.TRANS_CODE.isin(['P', 'S'])].merge(sub, on='ACCESSION_NUMBER'))
A = pd.concat(rows); A['fd'] = pd.to_datetime(A.FILING_DATE, format='%d-%b-%Y', errors='coerce') + pd.Timedelta(days=1)
A['s'] = (A.TRANS_CODE == 'P').astype(int) - (A.TRANS_CODE == 'S').astype(int)
S = A.dropna(subset=['fd']).groupby('fd').s.sum().sort_index().rolling(20, min_periods=5).sum().dropna()
med = S.shift(1).rolling(250, min_periods=120).median()
def state(day):
    x = S[S.index < day]
    if not len(x): return np.nan
    m = med[med.index < day]
    return float(x.iloc[-1] > m.iloc[-1]) if len(m) and np.isfinite(m.iloc[-1]) else np.nan
D = pd.read_csv('reports/mbo_d2n_trade_log_full_2020_2026.csv', parse_dates=['entry_date']); D = D[D.entry_date.dt.year <= 2024]
D['bull'] = D.entry_date.map(state); D = D.dropna(subset=['bull'])
C = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv', parse_dates=['trade_date']); C = C[C.trade_date.dt.year <= 2024]
C['bull'] = C.trade_date.map(state); C = C.dropna(subset=['bull'])
C['al'] = ((C.direction == 'LONG') & (C.bull == 1)) | ((C.direction == 'SHORT') & (C.bull == 0))
ps = []
a, b = D[D.bull == 1].net_pts, D[D.bull == 0].net_pts; ps.append(stats.ttest_ind(a, b, equal_var=False, alternative='greater').pvalue)
half = lambda s: np.where(s.dt.year <= 2022, 'H1', 'H2')
print(f'T1 D2N: bullish {a.mean():+.1f} (n{len(a)}) vs not {b.mean():+.1f} (n{len(b)}) p {ps[-1]:.3f} | halves',
      {h: (round(g[g.bull == 1].net_pts.mean(), 1), round(g[g.bull == 0].net_pts.mean(), 1)) for h, g in D.groupby(half(D.entry_date))})
a, b = C[C.al].net_pnl_pts, C[~C.al].net_pnl_pts; ps.append(stats.ttest_ind(a, b, equal_var=False, alternative='greater').pvalue)
print(f'T2 CAA1: aligned {a.mean():+.2f} (n{len(a)}) vs misaligned {b.mean():+.2f} (n{len(b)}) p {ps[-1]:.3f} | halves',
      {h: (round(g[g.al].net_pnl_pts.mean(), 2), round(g[~g.al].net_pnl_pts.mean(), 2)) for h, g in C.groupby(half(C.trade_date))})
print('Holm:', np.round(multipletests(ps, method='holm')[1], 3))
print('D2N bullish by year:', {y: (round(g[g.bull == 1].net_pts.mean(), 1), round(g[g.bull == 0].net_pts.mean(), 1)) for y, g in D.groupby(D.entry_date.dt.year)})
