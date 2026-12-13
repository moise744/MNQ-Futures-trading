"""v23.16 -- RESEARCH_RULES.md §5.1 test #2, pre-registered here BEFORE the data was fetched/parsed. Discovery; MNQ 2020-2025 only.
Source (PIT, original publisher): BLS Employment Situation archive, one release per month, release date in the file name
(empsit_MMDDYYYY.htm), published 08:30 ET. Parsed: headline FIRST-PRINT nonfarm payroll change (thousands) as published
that day. (FRED/ALFRED were unreachable; the DOL claims CSV is today's revised database -> NOT PIT, not used.)
Items -> engine.pit.information_state; first_known = release date 08:30 ET.
Information state just before 08:30 on release day: E = mean of the previous 3 FIRST prints (all public by then).
Surprise s = first print - E. (Naive expectation: consensus is not owned PIT; disclosed.)
Declared family:
  N1 (direction, two-sided): Spearman(s, MNQ RTH open->close on release day).
  N2 (magnitude): Spearman(|s|, RTH range / ATR20).
  N3 (event x reaction): pre-open reaction = MNQ 09:29 close - 08:29 close (24h bars) -> does the RTH session continue it?
      outcome = sign(reaction) * (RTH close - RTH open) - 1.5 net.
Ranks are used because 2020 pandemic prints are extreme. n ~ 70 -> pre-flagged UNDERPOWERED. Screens: halves, years."""
import sys, re, html, time, pickle, os
sys.path.insert(0, '.')
import numpy as np, pandas as pd, requests
from scipy import stats
from engine.pit import information_state
NY = 'America/New_York'; H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0) research-contact@example.org'}
CACHE = 'data/prerelease/bls_empsit/first_prints.csv'
if not os.path.exists(CACHE):
    links = open('data/prerelease/bls_empsit/archive_index.txt').read().split()
    rows = []
    for u in links:
        m = re.search(r'empsit_(\d{2})(\d{2})(\d{4})', u); rel = pd.Timestamp(f'{m.group(3)}-{m.group(1)}-{m.group(2)}')
        if not (pd.Timestamp('2019-06-01') <= rel <= pd.Timestamp('2025-12-31')): continue
        for k in range(3):
            try: r = requests.get('https://www.bls.gov' + u, headers=H, timeout=40); break
            except Exception: time.sleep(5)
        t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', r.text)))
        i = t.find('Total nonfarm payroll employment'); s = t[i:i + 260]
        mm = re.search(r'Total nonfarm payroll employment (\w+(?: \w+)?) (?:by )?(?:about )?([\d.,]+) (million|thousand)?', s)
        val = None; note = ''
        if mm:
            num = float(mm.group(2).replace(',', '')); num = num * 1000 if mm.group(3) == 'million' else (num / 1000 if num >= 1000 else num)
            neg = any(w in mm.group(1) for w in ['fell', 'declined', 'decreased', 'down'])
            val = -num if neg else num
        else:
            m2 = re.search(r'\(([+-]?[\d,]+)\)', s)   # e.g. "changed little (+22,000)"
            if m2: val = float(m2.group(1).replace(',', '').replace('+', '')) / 1000; note = 'parenthetical'
        rows.append(dict(release=rel, value_k=val, note=note, sentence=s[:160]))
        time.sleep(0.5)
    pd.DataFrame(rows).sort_values('release').to_csv(CACHE, index=False)
F = pd.read_csv(CACHE, parse_dates=['release'])
print('releases parsed', len(F), '| unparsed', F.value_k.isna().sum())
if F.value_k.isna().any(): print(F[F.value_k.isna()][['release', 'sentence']].to_string()); sys.exit('fix parser before testing')
F['first_known'] = (F.release.dt.strftime('%Y-%m-%d') + ' 08:30').pipe(pd.to_datetime).dt.tz_localize(NY)
items = F.assign(source='NFP_first_print', period=F.release.dt.to_period('M').astype(str), value=F.value_k, status='first_print')[['source', 'period', 'value', 'status', 'first_known']]
from scripts.wsgta_method_backtest import load
d = load(); M = pd.concat([d['old'], d['new']]); M = M[~M.index.duplicated()].sort_index()
Dd = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); ranges = pd.Series({pd.Timestamp(k): v.high.max() - v.low.min() for k, v in Dd.items()}).sort_index()
R = []
for _, f in F.iterrows():
    day = f.release.date()
    if not (pd.Timestamp('2020-01-01').date() <= day < pd.Timestamp('2026-01-01').date()) or day not in Dd: continue
    st = information_state(items, f.first_known - pd.Timedelta(minutes=1)).sort_values('first_known')
    if len(st) < 3: continue
    E = st.value.iloc[-3:].mean(); g = Dd[day]
    pre = M.close.get(pd.Timestamp(f'{day} 08:29', tz=NY)); at = M.close.get(pd.Timestamp(f'{day} 09:29', tz=NY))
    atr = ranges[ranges.index < pd.Timestamp(day)].iloc[-20:].mean()
    R.append(dict(day=pd.Timestamp(day), first=f.value_k, E=E, s=f.value_k - E, rth=g.close.iloc[-1] - g.open.iloc[0],
                  rng=(g.high.max() - g.low.min()) / atr, react=(at - pre) if pre is not None and at is not None else np.nan))
X = pd.DataFrame(R); X['half'] = np.where(X.day.dt.year <= 2022, '2020-22', '2023-25'); X.to_csv('reports/nfp_first_print_sessions.csv', index=False)
print('release days tested', len(X))
for lab, a, b in [('N1 surprise -> RTH return', 's', 'rth'), ('N2 |surprise| -> range/ATR', None, 'rng')]:
    xa = X[a] if a else X.s.abs(); r = stats.spearmanr(xa, X[b])
    print(f'{lab}: rho {r.correlation:+.3f} (p {r.pvalue:.3f}) | halves', {h: round(stats.spearmanr(g[a] if a else g.s.abs(), g[b]).correlation, 3) for h, g in X.groupby('half')})
Y = X.dropna(subset=['react']); Y = Y[Y.react != 0]; net = np.sign(Y.react) * Y.rth - 1.5
print(f'N3 pre-open reaction -> RTH continuation net: n={len(Y)} mean {net.mean():+.2f} p {stats.ttest_1samp(net, 0).pvalue:.3f} | halves',
      {h: round((np.sign(g.react) * g.rth - 1.5).mean(), 2) for h, g in Y.groupby('half')}, '| fade would be', round((-np.sign(Y.react) * Y.rth - 1.5).mean(), 2))
