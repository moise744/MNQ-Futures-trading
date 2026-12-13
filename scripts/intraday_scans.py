"""v23.137 per reports/PREREG_INTRADAY_SCANS_V23_137.md. Scan A (576-cell session map) and Scan B (81-cell ODM1-T settings)."""
import sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
sys.path.insert(0, 'scripts')
from two_era_rule_library import load


def arrays(S, era):
    days = [d for d in sorted(S) if not (era == 'A' and len(np.unique(S[d][3])) < 50)]
    X = np.stack([S[d] for d in days])                       # sessions x 4 (o,h,l,c) x 390
    return days, X


def cost_bp(X, era, idx):
    return np.full(len(X), 0.942) if era == 'A' else 1.5 / X[:, 0, idx] * 1e4


def scan_a(eras):
    rows = []
    starts = list(range(0, 24 * 15, 15))
    for s in starts:
        for L in (5, 15, 30):
            e = s + L
            if e > 388: continue
            for H in (30, 60, 120, 'close'):
                x = 389 if H == 'close' else min(e + H - 1, 389)
                if H != 'close' and e + H - 1 > 389: continue
                for dirn in ('follow', 'fade'):
                    r = dict(s=f"{9 + (30 + s) // 60:02d}:{(30 + s) % 60:02d}", L=L, H=H, dir=dirn)
                    for era, (days, X) in eras.items():
                        sig = X[:, 3, e - 1] / X[:, 0, s] - 1
                        fwd = (X[:, 3, x] / X[:, 0, e] - 1) * 1e4
                        cut = pd.Series(np.abs(sig)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
                        m = (np.abs(sig) > cut) & (sig != 0)
                        sg = np.sign(sig) * (1 if dirn == 'follow' else -1)
                        net = (sg * fwd - cost_bp(X, era, e))[m]
                        yrs = np.array([d.year for d in days])[m]
                        h1, h2 = (yrs <= 2015, yrs >= 2016) if era == 'A' else (yrs <= 2022, yrs >= 2023)
                        t_ = stats.ttest_1samp(net, 0)
                        r.update({f'{era}_n': len(net), f'{era}_mean': net.mean(), f'{era}_h1': net[h1].mean(), f'{era}_h2': net[h2].mean(),
                                  f'{era}_p1': t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2})
                    rows.append(r)
    R = pd.DataFrame(rows)
    R['A_bh'] = multipletests(R.A_p1, method='fdr_bh')[1]
    R['A_sel'] = (R.A_bh < .05) & (R.A_h1 > 0) & (R.A_h2 > 0)
    sel = R[R.A_sel].copy()
    if len(sel):
        sel['B_holm'] = multipletests(sel.B_p1, method='holm')[1]
        sel['PASS'] = (sel.B_h1 > 0) & (sel.B_h2 > 0) & (sel.B_holm < .05)
    return R, sel


def trail(o, h, l, c, d, e, R, k):
    O, H, L, C = (o, h, l, c) if d > 0 else (-o, -l, -h, -c)
    e0 = O[e]; stop = e0 - k * R; best = e0
    for i in range(e, 390):
        if L[i] <= stop: return min(O[i], stop) - e0
        best = max(best, C[i]); stop = max(stop, best - k * R)
    return C[389] - e0


def scan_b(eras):
    out = []
    for L in (3, 5, 10):
        for q in (0.5, 0.67, 0.8):
            for k in (0.75, 1.0, 1.5):
                for rf in (0.2, 0.25, 0.33):
                    r = dict(L=L, q=q, k=k, rf=rf)
                    for era, (days, X) in eras.items():
                        sig = X[:, 3, L - 1] / X[:, 0, 0] - 1
                        rng = (X[:, 1, :].max(1) - X[:, 2, :].min(1)) / X[:, 0, 0] * 1e4
                        adr = pd.Series(rng).shift(1).rolling(20, min_periods=20).median().values
                        cut = pd.Series(np.abs(sig)).shift(1).rolling(250, min_periods=120).quantile(q).values
                        nets = []
                        for i in np.flatnonzero((np.abs(sig) > cut) & (sig != 0) & ~np.isnan(adr)):
                            ep = X[i, 0, L]; R = rf * adr[i] / 1e4 * ep
                            g = trail(X[i, 0], X[i, 1], X[i, 2], X[i, 3], np.sign(sig[i]), L, R, k)
                            nets.append(g / ep * 1e4 - (0.942 if era == 'A' else 1.5 / ep * 1e4))
                        nets = np.array(nets); r[f'{era}_sh'] = nets.mean() / nets.std(); r[f'{era}_mean'] = nets.mean(); r[f'{era}_n'] = len(nets)
                        r[f'{era}_nets'] = nets
                    out.append(r)
    return out


def main():
    A, B = load(); eras = {'A': arrays(A, 'A'), 'B': arrays(B, 'B')}
    R, sel = scan_a(eras)
    ctrl = R[(R.s == '09:30') & (R.L == 5) & (R.H == 'close') & (R.dir == 'follow')].iloc[0]
    print(f"SCAN A: {len(R)} valid cells | control ODM1 cell A {ctrl.A_mean:+.2f} / B {ctrl.B_mean:+.2f} bp (expect about +9.3 / +8.0)")
    print(f"  era-A selections (BH q .05 + both era-A halves > 0): {len(sel)}")
    pd.set_option('display.width', 250)
    if len(sel):
        print(sel[['s', 'L', 'H', 'dir', 'A_n', 'A_mean', 'A_h1', 'A_h2', 'A_bh', 'B_n', 'B_mean', 'B_h1', 'B_h2', 'B_holm', 'PASS']].round(3).to_string(index=False))
    top = R.sort_values('A_p1').head(10)
    print('  ten strongest era-A cells (for context):'); print(top[['s', 'L', 'H', 'dir', 'A_mean', 'A_h1', 'A_h2', 'A_bh', 'B_mean', 'B_h1', 'B_h2']].round(3).to_string(index=False))
    R.to_csv('reports/scan_a_session_map_v23_137.csv', index=False)
    # ---------------- Scan B ----------------
    G = scan_b(eras)
    base = {e: np.mean([g[f'{e}_sh'] for g in G if False] or [0]) for e in 'AB'}
    odm1_nostop = {'A': 0.1013, 'B': 0.0601}                              # v23.132 V0 per-trade Sharpe
    t1 = next(g for g in G if g['L'] == 5 and g['q'] == 0.67 and g['k'] == 1.0 and g['rf'] == 0.25)
    both = np.mean([(g['A_sh'] > odm1_nostop['A']) and (g['B_sh'] > odm1_nostop['B']) for g in G])
    rankA = 1 + sum(g['A_sh'] > t1['A_sh'] for g in G)
    print(f"\nSCAN B: 81 cells | ODM1-T 1R cell Sharpe A {t1['A_sh']:.3f} / B {t1['B_sh']:.3f} (expect 0.116 / 0.091), era-A rank {rankA}/81")
    print(f"  share of cells beating no-stop ODM1 in BOTH eras: {both:.0%} | median cell A {np.median([g['A_sh'] for g in G]):.3f} / B {np.median([g['B_sh'] for g in G]):.3f}")
    best = max(G, key=lambda g: g['A_sh'])
    print(f"  best era-A cell: L {best['L']} q {best['q']} k {best['k']} rf {best['rf']} | A {best['A_sh']:.3f} -> B {best['B_sh']:.3f} (ODM1-T 1R B {t1['B_sh']:.3f})")
    if best is not t1:
        a, b = best['B_nets'], t1['B_nets']
        rng = np.random.default_rng(137); dd = []
        for _ in range(2000):
            ia = rng.integers(0, len(a), len(a)); ib = rng.integers(0, len(b), len(b))
            dd.append(a[ia].mean() / a[ia].std() - b[ib].mean() / b[ib].std())
        p = np.mean(np.array(dd) <= 0); print(f"  validation: bootstrap p {p:.3f} -> PASS {bool(p < .05)}")
    T = pd.DataFrame([{k: v for k, v in g.items() if not k.endswith('_nets')} for g in G]).sort_values('A_sh', ascending=False)
    print('  top 8 by era-A Sharpe:'); print(T.head(8).round(3).to_string(index=False))
    T.to_csv('reports/scan_b_odm1t_settings_v23_137.csv', index=False)


if __name__ == '__main__':
    main()
