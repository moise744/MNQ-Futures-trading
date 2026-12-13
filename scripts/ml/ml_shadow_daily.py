"""Forward SHADOW record for the frozen ML-005 ridge model (Databento-only refit, RESEARCH_RULES.md v24.5; replaces the retired
CFD-trained ML-004-LIN). EXPLORATORY.

It never trades. For every completed session from 2026-06-01 (S1) whose opening move is MID or TOP tier, it records
the model's 09:34 decision (take / skip) and the ODM1-T outcome in R, next to the plain ODM1-T rule (TOP days).
Inputs: data/forward_bars/combined.csv (scripts/build_forward_bars.py) and the free CBOE daily files (refreshed
into data/cboe/*_live.csv; only closes dated before each session are used).
Ledger: reports/ml/forward_shadow_ml004.csv (rewritten each run from the bars; 2026 Jan-May is never printed).
`--parity` compares decisions with the research path on shared 2025 days.
"""
import argparse, json, os, pickle, sys, urllib.request, warnings
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd

from odm1t_daily import sessions_from_csv
from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data
from engine.ml.features import ALL, DayContext, features_at

MODEL = 'reports/ml/models/ML-005-LIN'; LEDGER = 'reports/ml/forward_shadow_ml.csv'; S1_START = pd.Timestamp('2026-06-01')
CBOE = {'VIX': 'data/cboe/VIX_History_live.csv', 'VIX3M': 'data/cboe/VIX3M_History_live.csv',
        'VXN': 'data/cboe/VXN_History_live.csv', 'COR3M': 'data/cboe_corr/COR3M_live.csv'}


def refresh_cboe():
    for sym, path in CBOE.items():
        try:
            req = urllib.request.Request(f'https://cdn.cboe.com/api/global/us_indices/daily_prices/{sym}_History.csv', headers={'User-Agent': 'Mozilla/5.0'})
            txt = urllib.request.urlopen(req, timeout=30).read().decode()
            if txt.startswith('DATE'): open(path, 'w').write(txt)
        except Exception as ex:
            print(f'  ({sym} download failed: {type(ex).__name__}; using the saved file)')
        if not os.path.exists(path):
            raise SystemExit(f'missing {path}: connect to the internet once so it can be downloaded')


def decisions(S):
    meta = json.load(open(f'{MODEL}/meta.json')); m = pickle.load(open(f'{MODEL}/model.pkl', 'rb'))
    ctx = DayContext(S); rows = []
    for t in tiers(S, 'B'):
        x = features_at(S, ctx, t['day'], 4, t['dir'])
        p = float(m.predict(x[None, :])[0])
        rows.append(dict(day=t['day'].date(), tier=t['tier'], dir='LONG' if t['dir'] > 0 else 'SHORT', pred=round(p, 4),
                         ml_take=bool(p > meta['threshold']), rule_take=t['tier'] == 'TOP', R=round(net_bp(t, sim(t)) / (0.25 * t['adr']), 4)))
    return pd.DataFrame(rows), meta


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--bars-csv', default='data/forward_bars/combined.csv'); ap.add_argument('--parity', action='store_true')
    ap.add_argument('--no-download', action='store_true'); a = ap.parse_args()
    if not a.no_download: refresh_cboe()
    data.use_live_files(True)
    S = sessions_from_csv(a.bars_csv)
    D, meta = decisions(S)
    if a.parity:
        ref = pd.read_csv(f'{MODEL}/in_sample_days.csv', parse_dates=['day']); ref['day'] = ref.day.dt.date
        j = D.merge(ref, on='day', suffixes=('', '_res'))
        j = j[pd.to_datetime(j.day) >= '2025-07-01']                      # after the forward file's threshold warm-up
        j['match'] = j['ml_take'] == j['take']; j['dpred'] = (j['pred'] - j['pred_res']).abs(); j['mon'] = pd.to_datetime(j.day).dt.to_period('M')
        print(f"parity on {len(j)} shared 2025 days (Jul-Dec): decision match {j['match'].mean():.1%}, tier match {(j.tier == j.tier_res).mean():.1%}, "
              f"median |pred diff| {j['dpred'].median():.4f}")
        print('  by month (the forward file starts 2025-01, so 250-session windows are short until ~2026):')
        print(j.groupby('mon').agg(days=('match', 'size'), match=('match', 'mean'), med_dpred=('dpred', 'median')).round(3).to_string())
        return
    F = D[pd.to_datetime(D.day) >= S1_START]
    F.to_csv(LEDGER, index=False)
    if F.empty:
        print('ML-005 shadow: no forward sessions yet (needs 1-minute bars from 2026-06-01 in data/forward_bars/combined.csv).'); return
    ml, rule = F[F.ml_take], F[F.rule_take]
    print(f"ML-005 shadow (EXPLORATORY, never trades): {len(F)} MID/TOP sessions since {S1_START.date()}")
    print(f"  model took {len(ml)}: mean {ml.R.mean():+.3f}R, total {ml.R.sum():+.2f}R | ODM1-T rule took {len(rule)}: mean {rule.R.mean():+.3f}R, total {rule.R.sum():+.2f}R")
    print(f"  last session {F.day.iloc[-1]}: tier {F.tier.iloc[-1]}, model {'TAKE' if F.ml_take.iloc[-1] else 'skip'}, rule {'TAKE' if F.rule_take.iloc[-1] else 'skip'}")


if __name__ == '__main__':
    main()
