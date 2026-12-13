"""v23.134 per reports/PREREG_ODM1T_LEVERS_V23_134.md. Baseline ODM1-T 1R; 10 single-change levers; pass = Sharpe better in both eras
and Holm-corrected paired-bootstrap p < .05 on era B. Shorts are mirrored into long space."""
import sys
import numpy as np, pandas as pd
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
E0, END = 5, 389


def entries(S, era):
    days = sorted(S); ms, rng = [], []
    for d in days:
        o, h, l, c = S[d]; ms.append((c[4] / o[0] - 1) * 1e4); rng.append((h.max() - l.min()) / o[0] * 1e4)
    am = pd.Series(np.abs(ms))
    cut = am.shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    c90 = am.shift(1).rolling(250, min_periods=120).quantile(0.9).values
    adr = pd.Series(rng).shift(1).rolling(20, min_periods=20).median().values
    out = []
    for d, m, q, q9, r in zip(days, ms, cut, c90, adr):
        if not (abs(m) > q) or np.isnan(r) or m == 0: continue
        if era == 'A' and len(np.unique(S[d][3])) < 50: continue
        out.append(dict(day=d, era=era, a=S[d], dir=np.sign(m), adr=r, strong=abs(m) > q9))
    return out, days


def sim(t, init='R', exit_i=END, tight_from=None, step=1, reentry=False):
    o, h, l, c = t['a']; d = t['dir']
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    R = 0.25 * t['adr'] / 1e4 * o[E0]; legs = []
    e0 = O[E0]; stop = min(O[0], e0 - 0.25 * R) if init == 'open' else e0 - R
    best = e0; i = E0; start = E0
    while i <= exit_i:
        if L[i] <= stop:
            fill = min(O[i], stop); legs.append((e0, fill))
            if reentry and len(legs) == 1 and i < 209:
                target = best; j = i + 1
                while j < min(exit_i, 209) and C[j] <= target: j += 1
                if j < min(exit_i, 209):
                    e0 = O[j + 1]; stop = e0 - R; best = e0; i = j + 1; start = j + 1; continue
            return legs
        k = 0.5 if (tight_from is not None and i >= tight_from) else 1.0
        if step == 1 or (i - start + 1) % step == 0:
            best = max(best, C[i]); stop = max(stop, best - k * R)
        i += 1
    legs.append((e0, C[exit_i])); return legs


def net_bp(t, legs):
    ep = t['a'][0][E0]; cu = 0.942 if t['era'] == 'A' else 1.5 / ep * 1e4
    return sum((x - e) / ep * 1e4 for e, x in legs) - cu * len(legs)


def skip_days():
    cpi = set(pd.to_datetime(pd.read_csv('data/external_macro/cpi_release_dates.csv').release_date))
    cpi |= set(pd.to_datetime(pd.read_csv('reports/cpi_nowcast_surprise_days.csv').rel))
    nfp = set(pd.to_datetime(pd.read_csv('data/external_macro/nfp_release_dates.csv').release_date))
    nfp |= set(pd.to_datetime(pd.read_csv('reports/nfp_first_print_sessions.csv').day))
    opex = set()
    for y in range(2012, 2027):
        for m in range(1, 13):
            fr = pd.date_range(f'{y}-{m:02d}-01', periods=31, freq='D'); fr = fr[(fr.month == m) & (fr.weekday == 4)]
            opex.add(fr[2])
    return {pd.Timestamp(x).normalize() for x in cpi | nfp | opex}


def main():
    A, B = load()
    TA, daysA = entries(A, 'A'); TB, daysB = entries(B, 'B')
    SKIP = skip_days()
    LEV = {'L1': dict(init='open'), 'L2': dict(exit_i=89), 'L3': dict(exit_i=209), 'L4': dict(tight_from=90), 'L5': dict(reentry=True), 'L6': dict(step=5)}
    rows = []
    for t in TA + TB:
        R_bp = 0.25 * t['adr']; base = net_bp(t, sim(t))
        r = dict(day=t['day'], era=t['era'], base=base, L7=base / R_bp, L8=base * (2 if t['strong'] else 1), L9=np.nan if t['day'].normalize() in SKIP else base)
        for k, kw in LEV.items(): r[k] = net_bp(t, sim(t, **kw))
        rows.append(r)
    D = pd.DataFrame(rows)
    print(f"trades A {len(TA)} B {len(TB)} | boundary: baseline A {D[D.era == 'A'].base.mean():+.2f} / B {D[D.era == 'B'].base.mean():+.2f} bp (v23.132 V2: +4.55 / +4.59)")
    NQ = {'A': pd.read_csv('reports/nqes1_era_s3_trades.csv', parse_dates=['day']).set_index('day').net,
          'B': pd.read_csv('reports/nqes1_trades.csv', parse_dates=['day']).set_index('day').net}
    sharpe = lambda x: np.nanmean(x) / np.nanstd(x)
    res, P = [], []
    rng = np.random.default_rng(134)
    for lev in ['L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7', 'L8', 'L9', 'L10']:
        out = {'lever': lev}
        for era, days in (('A', daysA), ('B', daysB)):
            g = D[D.era == era]
            if lev == 'L10':
                idx = pd.DatetimeIndex(days); od = g.set_index('day').base.reindex(idx).fillna(0); nq = NQ[era].reindex(idx).fillna(0)
                b, x = od.values, (od + nq).values
            else:
                b, x = g.base.values, g[lev].values
            out[f'{era}_base_sh'] = sharpe(b); out[f'{era}_sh'] = sharpe(x); out[f'{era}_mean'] = np.nanmean(x)
            out[f'{era}_win'] = np.nanmean(x[~np.isnan(x)] > 0); out[f'{era}_worst'] = np.nanmin(x)
            xx = x[~np.isnan(x)]; eq = np.cumsum(xx); out[f'{era}_maxdd'] = (eq - np.maximum.accumulate(eq)).min(); out[f'{era}_n'] = int((~np.isnan(x)).sum() if lev != 'L10' else (x != 0).sum())
            if era == 'B':
                n = len(b); diffs = []
                for _ in range(2000):
                    i = rng.integers(0, n, n); diffs.append(sharpe(x[i]) - sharpe(b[i]))
                P.append(float(np.mean(np.array(diffs) <= 0)))
        out['both_better'] = out['A_sh'] > out['A_base_sh'] and out['B_sh'] > out['B_base_sh']
        res.append(out)
    Rt = pd.DataFrame(res); Rt['p_boot'] = P; Rt['holm'] = multipletests(P, method='holm')[1]; Rt['PASS'] = Rt.both_better & (Rt.holm < .05)
    pd.set_option('display.width', 260)
    cols = ['lever', 'A_n', 'A_mean', 'A_sh', 'A_base_sh', 'B_n', 'B_mean', 'B_sh', 'B_base_sh', 'B_win', 'B_worst', 'B_maxdd', 'both_better', 'p_boot', 'holm', 'PASS']
    print(Rt[cols].round(3).to_string(index=False))
    print('note: L7 is in R units, L10 is per trading session (book), others per trade in bp')
    D.to_csv('reports/odm1t_levers_trades.csv', index=False); Rt.to_csv('reports/odm1t_levers_summary.csv', index=False)


if __name__ == '__main__':
    main()
