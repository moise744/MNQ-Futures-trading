"""v23.195 per reports/PREREG_AUCTION_OPEN_INTL_V23_195.md: ODM1 / ODM1-T at the DAX and FTSE cash opens (Dukascopy CFD, 2012-2025).
Usage: python scripts/auction_open_intl.py [SYMBOL ...]   (default DEUIDXEUR GBRIDXGBP; USATECHIDXUSD = boundary check vs ODM1 era A)."""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

SPEC = {'DEUIDXEUR': ('Europe/Berlin', '09:00', 510), 'GBRIDXGBP': ('Europe/London', '08:00', 510),
        'USATECHIDXUSD': ('America/New_York', '09:30', 390)}
COST = 1.5


def sessions(sym):
    tz, start, n = SPEC[sym]; X = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{sym}/*.pkl')):
        if '2012-01-01' <= f[-14:-4] < '2026-01-01': X += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert(tz); X = X[~X.index.duplicated()]
    h0, m0 = map(int, start.split(':')); out = {}
    for d, g in X[X.index.dayofweek < 5].groupby(X[X.index.dayofweek < 5].index.date):
        mins = (g.index.hour * 60 + g.index.minute) - (h0 * 60 + m0); g = g[(mins >= 0) & (mins < n)]
        if len(g) < 0.95 * n or g.c.nunique() < 50: continue           # incomplete or frozen-quote session (v23.122)
        idx = (g.index.hour * 60 + g.index.minute) - (h0 * 60 + m0)
        a = g[['o', 'h', 'l', 'c']].set_axis(idx).reindex(range(n))
        c = a.c.ffill().bfill(); a = a.apply(lambda s: s.fillna(c))
        out[pd.Timestamp(d)] = a.values.T.astype(float)
    return out


def trades(S, s0=0):
    days = sorted(S); n = S[days[0]].shape[1]; END = n - 1; E = s0 + 5
    ms = np.array([(S[d][3][s0 + 4] / S[d][0][s0] - 1) * 1e4 for d in days])
    rng = np.array([(S[d][1].max() - S[d][2].min()) / S[d][0][0] * 1e4 for d in days])
    am = pd.Series(np.abs(ms)); lo = am.shift(1).rolling(250, min_periods=120).quantile(1 / 3).values
    hi = am.shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    adr = pd.Series(rng).shift(1).rolling(20, min_periods=20).median().values; rows = []
    for d, m, a, b, r in zip(days, ms, lo, hi, adr):
        if np.isnan(b) or np.isnan(r) or m == 0: continue
        o, h, l, c = S[d]; dr = np.sign(m); ep = o[E]
        O, L, C = (o, l, c) if dr > 0 else (-o, -h, -c)
        hold = (C[END] - O[E]) / ep * 1e4
        R = 0.25 * r / 1e4 * ep; stop = O[E] - R; best = O[E]; x = C[END]
        for i in range(E, END + 1):
            if L[i] <= stop: x = min(O[i], stop); break
            best = max(best, C[i]); stop = max(stop, best - R)
        trail = (x - O[E]) / ep * 1e4
        rows.append(dict(day=d, tier='TOP' if abs(m) > b else ('MID' if abs(m) > a else 'LOW'), H=hold, T=trail,
                         Hr=(C[END] - O[E]) / ep * 1e4 * -1))       # Hr: the fade direction, gross
    return pd.DataFrame(rows)


def per(sub):
    return pd.cut(sub.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['2012-15', '2016-19', '2020-22', '2023-25'])


def main(syms):
    pv, lines = [], []
    rng = np.random.default_rng(195)
    for sym in syms:
        S = sessions(sym); D = trades(S); P = trades(S, 60) if sym != 'USATECHIDXUSD' else None
        print(f"\n{sym}: {len(S)} valid sessions {min(S).date()}..{max(S).date()}, first-session open check {S[min(S)][0][0]:.1f}")
        T = D[D.tier == 'TOP']
        print('  gross mean bp by tier (H / T):', D.groupby('tier')[['H', 'T']].mean().round(2).to_dict('index'))
        for v in ('H', 'T'):
            net = T[v] - COST; sp = net.groupby(per(T), observed=True).mean()
            era_a, era_b = net[T.day.dt.year <= 2019].mean(), net[T.day.dt.year >= 2020].mean()
            p = stats.ttest_1samp(net, 0, alternative='greater').pvalue
            sign = np.sign(rng.random((2000, len(T))) - 0.5); g = T[v].values
            rnd95 = np.percentile((sign * g).mean(1) - COST, 95)
            pv.append(p); lines.append((sym, v, len(T), net.mean(), era_a, era_b, sp, (sp > 0).sum(), rnd95, T[v].mean() - 3.0, p))
        print(f"  fade (H direction reversed) gross {T.Hr.mean():+.2f} bp" + (f" | placebo window +60 min, H net {P[P.tier == 'TOP'].H.mean() - COST:+.2f} bp, T net {P[P.tier == 'TOP'].T.mean() - COST:+.2f}" if P is not None else ''))
    adj = multipletests(pv, method='holm')[1] if len(pv) > 1 else pv
    for (sym, v, n, m, a, b, sp, npos, r95, m3, p), q in zip(lines, adj):
        ok = a > 0 and b > 0 and npos >= 3 and q < .05 and m > r95
        print(f"{sym} {v}: n {n}, net {m:+.2f} bp (era A {a:+.2f} / B {b:+.2f}), sub-periods " + ' / '.join(f'{x:+.1f}' for x in sp.values)
              + f", random 95th {r95:+.2f}, at 3 bp {m3:+.2f}, p {p:.4f} Holm {q:.4f} -> {'PASS' if ok else 'FAIL'}")


if __name__ == '__main__':
    main(sys.argv[1:] or ['DEUIDXEUR', 'GBRIDXGBP'])
