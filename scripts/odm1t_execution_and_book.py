"""v23.135 per reports/PREREG_ODM1T_EXECUTION_AND_BOOK_V23_135.md."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load
from odm1t_levers import entries, E0, END


def trail_from(O, H, L, C, e0, R, start, slip=0.0):
    stop = e0 - R; best = e0
    for i in range(start, END + 1):
        if L[i] <= stop: return min(O[i], stop) - slip, True
        best = max(best, C[i]); stop = max(stop, best - R)
    return C[END], False


def space(t):
    o, h, l, c = t['a']; d = t['dir']
    return ((o, h, l, c) if d > 0 else (-o, -l, -h, -c)), 0.25 * t['adr'] / 1e4 * o[E0], o[E0]


def main():
    A, B = load(); TA, daysA = entries(A, 'A'); TB, daysB = entries(B, 'B'); out = []
    for t in TA + TB:
        (O, H, L, C), R, ep = space(t); tick = 0.25 if t['era'] == 'B' else 0.25 / 21000 * ep    # CFD: tick scaled to price
        mk_cost = 1.5 if t['era'] == 'B' else 0.942 / 1e4 * ep; lim_cost = 1.1 if t['era'] == 'B' else 0.69 / 1e4 * ep
        x, _ = trail_from(O, H, L, C, O[E0], R, E0); mk = x - O[E0] - mk_cost
        lim_px = C[E0 - 1] - tick
        if L[E0] <= lim_px - tick:                                # traded through the limit by >= 1 tick inside the 09:35 bar
            # the limit fills during bar E0; the trail starts from the fill; the bar's own low is the first stop check
            x2, _ = trail_from(O, H, L, C, lim_px, R, E0); lim = x2 - lim_px - lim_cost; filled = True
        else:
            lim = 0.0; filled = False
        row = dict(day=t['day'], era=t['era'], ep=ep, mk_bp=mk / ep * 1e4, lim_bp=lim / ep * 1e4, filled=filled)
        if t['era'] == 'B':
            for s in (0.5, 1.0, 2.0):
                xs, stopped = trail_from(O, H, L, C, O[E0], R, E0, slip=s); row[f'slip{s}'] = xs - O[E0] - mk_cost
            row['mk_pt'] = mk
        out.append(row)
    D = pd.DataFrame(out)
    print(f"boundary: market entry A {D[D.era == 'A'].mk_bp.mean():+.2f} / B {D[D.era == 'B'].mk_bp.mean():+.2f} bp (ODM1-T 1R +4.55 / +4.59)")
    rng = np.random.default_rng(135)
    for era in ('A', 'B'):
        g = D[D.era == era]
        print(f"(a) era {era}: fill rate {g.filled.mean():.0%} | per signal: market {g.mk_bp.mean():+.2f} bp vs limit {g.lim_bp.mean():+.2f} bp"
              f" | missed signals under market entry {g[~g.filled].mk_bp.mean():+.2f} bp (n {(~g.filled).sum()})")
    gb = D[D.era == 'B']; dd = gb.lim_bp.values - gb.mk_bp.values
    p = np.mean([dd[rng.integers(0, len(dd), len(dd))].mean() <= 0 for _ in range(2000)])
    better = all(D[D.era == e].lim_bp.mean() > D[D.era == e].mk_bp.mean() for e in ('A', 'B'))
    print(f"    limit - market era B {dd.mean():+.2f} bp, bootstrap p {p:.3f} -> PASS {bool(better and p < .05)}")
    print(f"(b) stop slippage stress era B (pts per trade): base {gb.mk_pt.mean():+.2f}, +0.5 {gb['slip0.5'].mean():+.2f}, +1.0 {gb['slip1.0'].mean():+.2f}, +2.0 {gb['slip2.0'].mean():+.2f}")
    # (c) four-strategy book, era B, daily $ per one micro each
    idx = pd.bdate_range('2020-01-02', '2025-12-31')
    odm = (gb.set_index('day').mk_pt * 2).groupby(level=0).sum()
    nq = pd.read_csv('reports/nqes1_trades.csv', parse_dates=['day']).set_index('day').usd
    ca = pd.read_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', parse_dates=['trade_date']).groupby('trade_date').net_pnl_usd.sum()
    oe = pd.read_csv('reports/oer1_trades_2020_2025.csv', parse_dates=['day']); print('OER1 mean pts per night (check vs +7.59 net):', round(oe.pts.mean(), 2))
    oe = (oe.set_index('day').pts * 2).groupby(level=0).sum()
    S = pd.DataFrame({'ODM1-T': odm, 'NQES1': nq, 'CAA1': ca, 'OER1': oe}).reindex(idx).fillna(0)
    print('daily correlations:\n', S.corr().round(2).to_string())
    def rep(x, name):
        m = x.resample('M').sum(); eq = x.cumsum()
        print(f"  {name:22s} $/weekday {x.mean():6.2f} | daily Sharpe {x.mean() / x.std():.3f} | +months {(m > 0).mean():.0%} | worst month {m.min():8.0f} | max DD {(eq - eq.cummax()).min():8.0f} | per year {[int(v) for v in x.resample('Y').sum()]}")
    print('(c) book, one micro each:'); [rep(S[c], c) for c in S.columns]; rep(S.sum(1), 'BOOK equal size')
    w = 1 / S.std(); w = w / w['ODM1-T']; print('    equal-risk weights (ODM1-T = 1):', w.round(2).to_dict())
    rep((S * w).sum(1), 'BOOK equal risk')


if __name__ == '__main__':
    main()
