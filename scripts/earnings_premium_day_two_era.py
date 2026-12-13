"""v23.87 per reports/PREREG_EARNINGS_PREMIUM_DAY_TWO_ERA_V23_87.md"""
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
exec(open('scripts/implied_correlation_two_era.py').read().split("C = pd.read_csv")[0])        # S: sessions both eras
NAMES = ['AAPL', 'MSFT', 'AMZN', 'GOOGL', 'META']
F = pd.concat([pd.read_csv(f'data/sec_earnings_8k/{f}.csv') for f in ('megacap5_8k_item202_2011_2019', 'megacap_8k_item202_2020_2026')])
F = F[F.ticker.isin(NAMES)].copy(); F['acc'] = pd.to_datetime(F.acc_et, utc=True).dt.tz_convert(NY)
days = pd.DatetimeIndex(sorted(S.day.unique()))
ev = {}
for r in F.itertuples():
    t = r.acc; d = pd.Timestamp(t.date())
    sess = d if t.hour * 60 + t.minute >= 16 * 60 else days[days < d].max()        # last RTH session closing before acceptance
    if pd.notna(sess) and sess in days: ev.setdefault(sess, set()).add(r.ticker)
print('filings', len(F), '| event sessions', len(ev), '| AMC share', round((F.acc.dt.hour >= 16).mean(), 2))
k = sorted(ev)[5]; print('boundary example', k.date(), ev[k], '<- filings', F[F.acc.dt.date >= k.date()].sort_values('acc').head(2)[['ticker', 'acc_et']].values.tolist())
S['net'] = S.rth - S.cost; S['ev'] = S.day.isin(list(ev)); S['n_names'] = S.day.map(lambda d: len(ev.get(d, ())))
S['sub'] = pd.cut(S.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
E, N = S[S.ev], S[~S.ev]
t = stats.ttest_1samp(E.net, 0); p1 = t.pvalue / 2 if t.statistic > 0 else 1.0
print(f"E1 n {len(E)} net {E.net.mean():+.2f} bp median {E.net.median():+.2f} win {(E.net > 0).mean():.2f} p1 {p1:.3f} | by sub {E.groupby('sub', observed=True).net.agg(['mean', 'count']).round(2).to_dict('index')}")
t2 = stats.ttest_ind(E.rth, N.rth); p2 = t2.pvalue / 2 if t2.statistic > 0 else 1.0
print(f"E2 event minus other {E.rth.mean() - N.rth.mean():+.2f} bp p1 {p2:.3f} | by sub {(E.groupby('sub', observed=True).rth.mean() - N.groupby('sub', observed=True).rth.mean()).round(2).to_dict()}")
print('by number of names reporting:', S[S.ev].groupby('n_names').net.agg(['mean', 'count']).round(2).to_dict('index'))
print('Holm', multipletests([p1, p2], method='holm')[1].round(3))
