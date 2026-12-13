"""v23.194 per reports/PREREG_ODM1T_MID_TIER_V23_194.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, sim, net_bp


def tiers(S, era):
    days = sorted(S); ms, rng = [], []
    for d in days:
        o, h, l, c = S[d]; ms.append((c[4] / o[0] - 1) * 1e4); rng.append((h.max() - l.min()) / o[0] * 1e4)
    am = pd.Series(np.abs(ms))
    lo = am.shift(1).rolling(250, min_periods=120).quantile(1 / 3).values
    hi = am.shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    adr = pd.Series(rng).shift(1).rolling(20, min_periods=20).median().values
    out = []
    for d, m, a, b, r in zip(days, ms, lo, hi, adr):
        if np.isnan(r) or np.isnan(a) or m == 0: continue
        if era == 'A' and len(np.unique(S[d][3])) < 50: continue
        tier = 'TOP' if abs(m) > b else ('MID' if abs(m) > a else None)
        if tier: out.append(dict(day=d, era=era, a=S[d], dir=np.sign(m), adr=r, tier=tier))
    return out


def mc(df, w, hc):
    x = (df.R.values - hc) * df.tier.map(w).values
    months = [x[idx] for idx in df.groupby(df.day.dt.to_period('M')).indices.values()]
    rng = np.random.default_rng(194); ends = []; dead = 0
    for _ in range(10000):
        e = 200.0; dd = False
        for _m in range(36):
            for r in months[rng.integers(len(months))]:
                e += e * r
                if e <= 50: dd = True; break
            if dd: break
        ends.append(e); dead += dd
    return np.median(ends), np.percentile(ends, 10), np.percentile(ends, 90), dead / 10000


if __name__ == '__main__':
    A, B = load(); rows = []
    for era, S in (('A', A), ('B', B)):
        top = {t['day'] for t in entries(S, era)[0]}
        for t in tiers(S, era):
            if t['tier'] == 'TOP': assert t['day'] in top
            rows.append(dict(era=era, day=t['day'], tier=t['tier'], R=net_bp(t, sim(t)) / (0.25 * t['adr'])))
        assert len(top) == sum(1 for r in rows if r['era'] == era and r['tier'] == 'TOP')
    Z = pd.DataFrame(rows); print('boundary: TOP tier = ODM1-T entries exactly; TOP mean R', Z[Z.tier == 'TOP'].groupby('era').R.mean().round(4).to_dict())
    sub = pd.cut(Z.day.dt.year, [2011, 2015, 2019, 2022, 2026], labels=['2012-15', '2016-19', '2020-22', '2023-25'])
    print('mean R by tier and sub-period:\n', Z.groupby(['tier', sub], observed=True).R.agg(['mean', 'count']).round(3).to_string())
    W0 = {'TOP': 0.05, 'MID': 0.0}; W1 = {'TOP': 0.05, 'MID': 0.025}; ok = {}
    for era, g in Z.groupby('era'):
        g = g.sort_values('day').reset_index(drop=True); yrs = (g.day.max() - g.day.min()).days / 365.25
        print(f"\nera {era}: TOP {(g.tier == 'TOP').sum() / yrs:.0f}/yr, MID {(g.tier == 'MID').sum() / yrs:.0f}/yr, MID mean {g[g.tier == 'MID'].R.mean():+.3f}R "
              f"(Sharpe {g[g.tier == 'MID'].R.mean() / g[g.tier == 'MID'].R.std():.3f}), TOP mean {g[g.tier == 'TOP'].R.mean():+.3f}R")
        for hc in (0.0, 0.06):
            a = mc(g, W0, hc); b = mc(g, W1, hc)
            print(f"  {'backtest ' if hc == 0 else 'realistic'}: W0 ${a[0]:.0f} / ${a[1]:.0f} / ${a[2]:.0f} / ruin {a[3]:.1%} | W1 ${b[0]:.0f} / ${b[1]:.0f} / ${b[2]:.0f} / ruin {b[3]:.1%}")
            if hc == 0: ok[era] = g[g.tier == 'MID'].R.mean() > 0 and b[0] > a[0] and b[3] <= a[3] + 0.01
    print(f"\nselection era A {ok['A']} | validation era B {ok['B']} -> PASS {ok['A'] and ok['B']}")
