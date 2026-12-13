"""Rebuild the MNQ_CAA1 (filtered) trade log under LIMIT-entry execution, exactly as modelled in v22.532 (scripts/caa1_all_angles.py, part C):
limit at the signal-bar close, filled only if the NEXT minute trades through it by >= 1 tick; exit at the close 15 bars after the fill;
cost 1.10 pt (commission/fees 0.85 + exit slippage 0.25). Unfilled signals = no trade. Output: reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv"""
import pickle, numpy as np, pandas as pd
C = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv')
C['ts'] = pd.to_datetime(C.entry_ts, utc=True).dt.tz_convert('America/New_York')
P = {pd.Timestamp(p['ts']): p for p in pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb'))}
rows, nopath, unfilled = [], 0, 0
for r in C.itertuples():
    p = P.get(r.ts)
    if p is None: nopath += 1; continue
    s = 1 if r.direction == 'LONG' else -1; L = p['entry']
    if not (p['lo'][0] <= L - .25 if s > 0 else p['hi'][0] >= L + .25): unfilled += 1; continue
    g = s * (p['cl'][15] - L)
    rows.append(dict(entry_ts=r.entry_ts, trade_date=r.trade_date, direction=r.direction, gross_pnl_pts=g, net_pnl_pts=g - 1.10, net_pnl_usd=(g - 1.10) * 2))
T = pd.DataFrame(rows); T.to_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', index=False)
print(f'signals {len(C)} | no price path {nopath} | unfilled {unfilled} | limit trades {len(T)} (fill rate {len(T) / (len(C) - nopath):.1%})')
