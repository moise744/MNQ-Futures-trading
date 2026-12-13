"""CAA1-T path anatomy + pre-registered exit family, per reports/PREREG_CAA1_T_EXITS_V23_49.md."""
import pickle
import numpy as np, pandas as pd
P = pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb'))
C = 1.10
T = []
for p in P:
    s = p['d']; L = p['entry']
    filled = p['lo'][0] <= L - .25 if s > 0 else p['hi'][0] >= L + .25
    if not filled: continue
    fav = s * (np.where(s > 0, p['hi'], p['lo']) - L); adv = s * (np.where(s > 0, p['lo'], p['hi']) - L); cl = s * (p['cl'] - L)
    T.append(dict(date=pd.Timestamp(p['date']), fav=np.asarray(fav, float), adv=np.asarray(adv, float), cl=np.asarray(cl, float)))
print('filled limit trades with paths:', len(T))
yr = np.array([t['date'].year for t in T]); dev = yr <= 2022
out = []
def Pr(s=''): out.append(s); print(s)
# ---------- Part A: anatomy (window = bars 1..15; result = close of bar 15)
W = 15
mae = np.array([t['adv'][1:W + 1].min() for t in T]); mfe = np.array([t['fav'][1:W + 1].max() for t in T])
res = np.array([t['cl'][W] for t in T]) - C; win = res > 0
tmfe = np.array([1 + t['fav'][1:W + 1].argmax() for t in T]); tmae = np.array([1 + t['adv'][1:W + 1].argmin() for t in T])
Pr('# CAA1-T path anatomy (limit entry, 1-15 minutes after fill; points; 2020-2025)')
Pr(f'Trades {len(T)} | win rate {win.mean():.0%} | mean net {res.mean():+.2f}')
Pr(f'MAE  median {np.median(mae):.1f} | p75 {np.percentile(mae, 25):.1f} | p90 {np.percentile(mae, 10):.1f}   (winners median {np.median(mae[win]):.1f}, losers {np.median(mae[~win]):.1f})')
Pr(f'MFE  median {np.median(mfe):.1f} | p75 {np.percentile(mfe, 75):.1f} | p90 {np.percentile(mfe, 90):.1f}   (winners median {np.median(mfe[win]):.1f}, losers {np.median(mfe[~win]):.1f})')
for x in (5, 10, 20):
    Pr(f'Winners that first dipped {x}+ pt against: {(mae[win] <= -x).mean():.0%} | losers that were first {x}+ pt in profit: {(mfe[~win] >= x).mean():.0%}')
Pr(f'Minute of the best point: median {np.median(tmfe):.0f} (share at minutes 13-15: {(tmfe >= 13).mean():.0%}) | minute of the worst point: median {np.median(tmae):.0f}')
Pr(f'Share of the final 15-min result kept vs the best point (winners): median {np.median((res[win] + C) / mfe[win]):.0%}')
m5 = np.array([t['cl'][5] for t in T])
Pr('\nOutcome by open P&L at minute 5 (net at minute 15):')
for lo_, hi_, lab in ((-1e9, -10, '<= -10'), (-10, -3, '-10..-3'), (-3, 3, '-3..+3'), (3, 10, '+3..+10'), (10, 1e9, '>= +10')):
    m = (m5 > lo_) & (m5 <= hi_); Pr(f'  {lab:>8}: n {m.sum():3d} | mean net at 15 {res[m].mean():+6.2f} | win {win[m].mean():.0%} | (exit at 5 instead: {(m5[m] - C).mean():+6.2f})')
ext = np.array([len(t['cl']) > 45 for t in T]); pos15 = res + C > 0
cont = np.array([t['cl'][45] - t['cl'][15] if len(t['cl']) > 45 else np.nan for t in T])
Pr(f'\nTrades positive at minute 15 (n {pos15.sum()}): the extra move from minute 15 to 45 has mean {np.nanmean(cont[pos15]):+.2f} pt (median {np.nanmedian(cont[pos15]):+.2f}) | negative at 15: {np.nanmean(cont[~pos15]):+.2f}')
# ---------- Part B: rules (params from DEV paths only)
MAEp90 = -np.percentile(mae[dev], 10); MAEmed = -np.median(mae[dev]); MFEmed = np.median(mfe[dev])
Pr(f'\n# CAA1-T rules (parameters from 2020-22 paths: MAEp90 {MAEp90:.1f}, MAEmed {MAEmed:.1f}, MFEmed {MFEmed:.1f} pt)')
def run(t, stop=None, be=False, trail=False, ext45=False, cut5=False, hold=W):
    fav, adv, cl = t['fav'], t['adv'], t['cl']; n = len(cl) - 1
    stop_lvl = -stop if stop else -np.inf; peak = 0.0; active = False; end = min(hold, n)
    i = 1
    while True:
        if i > end:
            if ext45 and end == min(W, n) and cl[end] > 0 and n > end:
                end = min(45, n); active = True; trail = True
                stop_lvl = max(stop_lvl, peak - MAEmed); continue
            return cl[end]
        if adv[i] <= stop_lvl: return min(stop_lvl, cl[i - 1])          # worse of stop and previous close
        if cut5 and i == 5 and cl[5] <= -MAEmed: return cl[5]
        peak = max(peak, fav[i])
        if (be or trail) and peak >= MFEmed: active = True
        if active and be: stop_lvl = max(stop_lvl, 0.0)
        if active and trail: stop_lvl = max(stop_lvl, peak - MAEmed)
        i += 1
rules = {'T0 hold 15 (frozen)': {}, 'T1 catastrophe stop': {'stop': MAEp90}, 'T2 breakeven': {'be': True}, 'T3 activated trail': {'trail': True},
         'T4 extend winners to 45': {'ext45': True}, 'T5 cut losers at min 5': {'cut5': True}, 'T6 cut early + extend winners': {'cut5': True, 'ext45': True},
         'T7 hold 30': {'hold': 30}}
months = pd.Series([t['date'] for t in T]).dt.to_period('M')
Pr('\n| Rule | 2020-22 total | 2023-25 total | Mean/trade | Win | Avg win | Avg loss | Max DD 2023-25 | Losing months | Adopt? |')
Pr('|---|---|---|---|---|---|---|---|---|---|')
base = None; R = {}
for name, kw in rules.items():
    r = np.array([run(t, **kw) for t in T]) - C; R[name] = r
    dd = lambda x: (np.cumsum(x) - np.maximum.accumulate(np.cumsum(x))).min()
    d_tot, v_tot, v_dd = r[dev].sum(), r[~dev].sum(), dd(r[~dev])
    lm = (pd.Series(r).groupby(months.values).sum() < 0).sum()
    if base is None: base = (d_tot, v_tot, v_dd)
    adopt = '-' if name.startswith('T0') else ('YES' if (v_tot > base[1] and d_tot >= base[0] and v_dd >= base[2]) else 'no')
    Pr(f'| {name} | {d_tot:+.0f} | {v_tot:+.0f} | {r.mean():+.2f} | {(r > 0).mean():.0%} | {r[r > 0].mean():+.1f} | {r[r <= 0].mean():+.1f} | {v_dd:.0f} | {lm} | {adopt} |')
Pr('\nBy year (mean pt/trade):')
for name, r in R.items(): Pr(f'  {name}: ' + ', '.join(f'{y} {r[yr == y].mean():+.1f}' for y in sorted(set(yr))))
open('reports/CAA1_T_EXITS_RESULTS.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
