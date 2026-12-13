"""TTTTTT point-in-time artifact check (v23.45): the original signal keys Form 4 transactions by TRANS_DATE, but a
Form 4 is FILED up to 2 business days later. Rebuild the daily net count (P minus S, same ~40 NDX names) keyed by
FILING_DATE (usable from the NEXT day, since filings arrive until ~22:00 ET) and rerun the ORIGINAL gate
(20-row rolling sum, signal strictly before day t, forward 10-trading-day MNQ return, block-bootstrap correlation).
Sanity first: the trans-date construction must reproduce the original numbers."""
import sys, zipfile
from datetime import date
from pathlib import Path
sys.path.insert(0, '.')
import pandas as pd
from scripts.build_ndx_insider_flow_dataset import NDX_TICKERS
import scripts.phase5_hypothesis_tttttt_ndx_insider_flow as T
rows = []
for y in range(2020, 2025):
    for q in range(1, 5):
        z = zipfile.ZipFile(f'data/sec_insider/{y}q{q}_form345.zip')
        sub = pd.read_csv(z.open('SUBMISSION.tsv'), sep='\t', encoding='latin-1', usecols=['ACCESSION_NUMBER', 'FILING_DATE', 'ISSUERTRADINGSYMBOL'], dtype=str)
        sub = sub[sub.ISSUERTRADINGSYMBOL.isin(NDX_TICKERS)]
        tr = pd.read_csv(z.open('NONDERIV_TRANS.tsv'), sep='\t', encoding='latin-1', usecols=['ACCESSION_NUMBER', 'TRANS_DATE', 'TRANS_CODE'], dtype=str)
        tr = tr[tr.TRANS_CODE.isin(['P', 'S'])].merge(sub, on='ACCESSION_NUMBER')
        rows.append(tr)
A = pd.concat(rows)
A['td'] = pd.to_datetime(A.TRANS_DATE, format='%d-%b-%Y', errors='coerce'); A['fd'] = pd.to_datetime(A.FILING_DATE, format='%d-%b-%Y', errors='coerce')
A = A.dropna(subset=['td', 'fd']); A['s'] = (A.TRANS_CODE == 'P').astype(int) - (A.TRANS_CODE == 'S').astype(int)
lag = (A.fd - A.td).dt.days
print(f'transactions {len(A)} | filing lag days: median {lag.median():.0f}, p90 {lag.quantile(.9):.0f}, >2 days {(lag > 2).mean():.1%}')
def sig(key, shift_days):
    s = A.groupby(key).s.sum(); s.index = s.index + pd.Timedelta(days=shift_days); s = s.sort_index()
    s = s.groupby(level=0).sum()
    return s.rolling(T.ROLLING_WINDOW, min_periods=5).sum().dropna()
orig = T.load_insider_signal()
for lab, S in [('ORIGINAL file (trans-date)', orig), ('rebuilt trans-date', sig('td', 0)), ('FILING-date, usable next day (PIT-correct)', sig('fd', 1))]:
    d, _ = T.run_gate(S, T.DEV_START, T.DEV_END, f'{lab} | DEV 2020-23')
    v, _ = T.run_gate(S, T.VALID_START, T.VALID_END, f'{lab} | VAL 2024')
