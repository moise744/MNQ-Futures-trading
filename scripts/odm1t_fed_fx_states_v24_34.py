"""v24.34 per reports/PREREG_ODM1T_FED_FX_STATES_V24_34.md: ODM1-T x FOMC days / Fed Chair in-trade speeches / overnight fear (gold, JPY)."""
import pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from odm1t_levers import sim, net_bp
from odm1t_mid_tier import tiers
from engine.ml import data
from two_era_rule_library import to_sessions

FX = Path('../FX-Majors-trading').resolve()
S = dict(data.sessions()['B'])
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
S.update(to_sessions(pd.concat([g for k, g in D.items() if k.year == 2026]).sort_index(), ['open', 'high', 'low', 'close']))
rows = [dict(day=pd.Timestamp(t['day']), R=net_bp(t, sim(t)) / (0.25 * t['adr'])) for t in tiers(S, 'B') if t['tier'] == 'TOP']
T = pd.DataFrame(rows); T['y'] = T.day.dt.year
H = T[T.y <= 2025].copy()
assert len(H) == 444 and abs(H.R.mean() - 0.1355) < 5e-4, (len(H), H.R.mean())
print(f'boundary OK: 444 trades 2020-25, mean {H.R.mean():+.4f}R')

# (a) FOMC days, (b) Chair speech in trade window
cb = pd.read_parquet(FX / 'data/items/cb_decisions.parquet'); cb['fk'] = pd.to_datetime(cb.first_known, utc=True)
fomc = {t.tz_convert('America/New_York').date() for t in cb[cb.source == 'FOMC decision'].fk}
sp = pd.concat([pd.read_parquet(FX / f'data/text/fed_speeches/{f}.parquet') for f in ('index', 'index_2021_2023', 'index_2024_2025')])
sp = sp[sp.ok & (sp['rank'] == 'Chair')].copy(); sp['ny'] = pd.to_datetime(sp.first_known, utc=True).dt.tz_convert('America/New_York')
mins = sp.ny.dt.hour * 60 + sp.ny.dt.minute
chair = set(sp[(mins >= 9 * 60 + 35) & (mins <= 15 * 60 + 59)].ny.dt.date)
T['fomc'] = T.day.dt.date.isin(fomc); T['chair'] = T.day.dt.date.isin(chair)

# (c) overnight fear: gold or JPY index 17:00 ET prev -> 09:29 ET, z vs prior 60 overnights
# overnight states exported by ../FX-Majors-trading/scripts/export_overnight_fear_states.py (separate engine package)
O = pd.read_csv(FX / 'reports/phase4/overnight_fear_states_2020_2025.csv', parse_dates=['day']).set_index('day')
O['fear'] = (O.gz >= 1.5) | (O.jz >= 1.5)
T = T.join(O[['fear', 'gz', 'jz']], on='day'); T['fear'] = T.fear.fillna(False).astype(bool)
H = T[T.y <= 2025]; F = T[T.y == 2026]

tests = {'T1 FOMC': ('fomc', 'less'), 'T2 Chair in trade': ('chair', 'less'), 'T3 fear night': ('fear', 'two-sided')}
pv = {k: stats.ttest_ind(H[H[c]].R, H[~H[c]].R, equal_var=False, alternative=a).pvalue for k, (c, a) in tests.items()}
hh = dict(zip(pv, multipletests(list(pv.values()), method='holm')[1]))
for k, (c, a) in tests.items():
    e, o = H[H[c]], H[~H[c]]
    half = {h: round(g[g[c]].R.mean() - g[~g[c]].R.mean(), 3) for h, g in (('2020-22', H[H.y <= 2022]), ('2023-25', H[H.y >= 2023]))}
    sgn = -1 if a == 'less' else np.sign(e.R.mean() - o.R.mean())
    same = all(np.sign(v) == sgn for v in half.values())
    ok = hh[k] < .05 and same
    print(f'{k}: n {len(e)} event R {e.R.mean():+.3f} vs other {o.R.mean():+.3f} | p {pv[k]:.4f} Holm {hh[k]:.4f} | event-minus-other by half {half} -> {"PASS" if ok else "FAIL"}')
    print(f'      skip these days: total R/yr {o.R.sum()/6:.1f} vs all {H.R.sum()/6:.1f}; 2026 descriptive event n {int(F[c].sum())} R {F[F[c]].R.mean() if F[c].any() else float("nan"):+.3f} vs other {F[~F[c]].R.mean():+.3f}')
print(f'overnight-state coverage: {H.fear.notna().sum()} of {len(H)}; fear share {H.fear.mean():.0%}')
