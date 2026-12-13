"""v23.115 per reports/PREREG_EXIT_METHODS_SMALL_ACCOUNT_V23_115.md. Part A: exit grid on frozen ODM1 entries (select on era A, validate on B)."""
import sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

mi = lambda hh, mm: (hh - 9) * 60 + mm - 30
E0 = 5                                                                   # 09:35 open


def entries(S, era):
    days = sorted(S); ms, rng = [], []
    for d in days:
        o, h, l, c = S[d]; ms.append((c[4] / o[0] - 1) * 1e4); rng.append((h.max() - l.min()) / o[0] * 1e4)
    cut = pd.Series(np.abs(ms)).shift(1).rolling(250, min_periods=120).quantile(2 / 3).values
    adr = pd.Series(rng).shift(1).rolling(20, min_periods=20).median().values
    return [dict(day=d, era=era, a=S[d], dir=np.sign(m), adr=r) for d, m, q, r in zip(days, ms, cut, adr)
            if abs(m) > q and not np.isnan(r) and m != 0]


def sim(t, kind, s=None, k=None, clock=389):
    o, h, l, c = t['a']; d = t['dir']; ep = o[E0]
    R = s * t['adr'] / 1e4 * ep if s else None
    sp = ep - d * R if R else None
    tp = ep + d * k * R if k else None
    act, best, half = False, ep, None
    for i in range(E0, clock + 1):
        lo, hi = (l[i], h[i]) if d > 0 else (-h[i], -l[i])                  # mirror shorts into long space
        sgn = lambda p: d * p
        if sp is not None:
            if lo <= sgn(sp):                                             # stop first (conservative)
                fill = sp if sgn(o[i]) > sgn(sp) else o[i]
                x = fill
                return (x, half)
        if tp is not None and hi > sgn(tp):
            if kind == 'E':
                if half is None:
                    half = tp; sp = ep; tp = None                          # half off at +1R, rest to breakeven
            else:
                return (tp, half)
        if kind in ('B1', 'B2'):
            best = c[i] if d * (c[i] - best) > 0 else best
            if not act and d * (c[i] - ep) >= R: act = True
            if act:
                new = best - d * R if kind == 'B1' else ((l[max(E0, i - 14):i + 1].min()) if d > 0 else (h[max(E0, i - 14):i + 1].max()))
                if d * (new - sp) > 0: sp = new
    return (c[clock], half)


VAR = {}
for s in (0.25, 0.5):
    for k in (1, 1.5, 2, 3): VAR[f'A s{s} T{k}R'] = ('A', s, k, 389)
    VAR[f'B1 s{s} trail1R'] = ('B1', s, None, 389); VAR[f'B2 s{s} trail15bar'] = ('B2', s, None, 389)
    VAR[f'C s{s} stop only'] = ('C', s, None, 389); VAR[f'E s{s} half@1R+BE'] = ('E', s, 1, 389)
for nm, ck in (('10:30', mi(10, 29)), ('11:00', mi(10, 59)), ('12:00', mi(11, 59)), ('13:30', mi(13, 29)), ('15:59', 389)):
    VAR[f'D time {nm}'] = ('D', None, None, ck)
BASE = 'D time 15:59'


def run(T):
    out = {}
    for nm, (kind, s, k, ck) in VAR.items():
        r = []
        for t in T:
            ep = t['a'][0][E0]; x, half = sim(t, kind, s, k, ck)
            g = t['dir'] * (x / ep - 1) * 1e4
            if half is not None: g = 0.5 * t['dir'] * (half / ep - 1) * 1e4 + 0.5 * g
            cost = 0.942 if t['era'] == 'A' else 1.5 / ep * 1e4
            r.append(g - cost)
        out[nm] = np.array(r)
    return out


def stats_row(x, days):
    w, L = x[x > 0], x[x <= 0]; eq = np.cumsum(x); dd = (eq - np.maximum.accumulate(eq)).min()
    streak = m = 0
    for v in x:
        m = m + 1 if v <= 0 else 0; streak = max(streak, m)
    mon = pd.Series(x, index=pd.DatetimeIndex(days)).resample('M').sum(); mon = mon[mon != 0]
    return dict(n=len(x), mean=x.mean(), win=(x > 0).mean(), avg_win=w.mean(), avg_loss=L.mean(), PF=w.sum() / -L.sum(),
                maxDD=dd, worst_streak=streak, months_pos=(mon > 0).mean())


if __name__ == '__main__':
    A, B = load()
    TA, TB = entries(A, 'A'), entries(B, 'B')
    # boundary check: baseline must reproduce ODM1 (+8.75 bp two-era mean)
    RA, RB = run(TA), run(TB)
    print(f"trades A {len(TA)} B {len(TB)} | baseline two-era mean {np.r_[RA[BASE], RB[BASE]].mean():+.2f} bp (ODM1 reported +8.75)")
    rows = []
    for nm in VAR:
        sa, sb = stats_row(RA[nm], [t['day'] for t in TA]), stats_row(RB[nm], [t['day'] for t in TB])
        rows.append(dict(variant=nm, A_mean=sa['mean'], A_win=sa['win'], B_mean=sb['mean'], B_win=sb['win'], B_avgW=sb['avg_win'],
                         B_avgL=sb['avg_loss'], B_PF=sb['PF'], B_maxDD_bp=sb['maxDD'], B_streak=sb['worst_streak'], B_mpos=sb['months_pos']))
    Rt = pd.DataFrame(rows).sort_values('A_mean', ascending=False)
    pd.set_option('display.width', 250); print(Rt.round(2).to_string(index=False))
    top = Rt.variant.iloc[0] if Rt.variant.iloc[0] != BASE else Rt.variant.iloc[1]
    diff = RB[top] - RB[BASE]; t_ = stats.ttest_1samp(diff, 0); p1 = t_.pvalue / 2 if t_.statistic > 0 else 1 - t_.pvalue / 2
    print(f"\nSELECTED on era A: {top} (A {RA[top].mean():+.2f} vs base {RA[BASE].mean():+.2f})")
    print(f"VALIDATION era B: {top} {RB[top].mean():+.2f} vs base {RB[BASE].mean():+.2f}; paired diff {diff.mean():+.2f} bp one-sided p {p1:.3f} -> PASS {bool(p1 < .05 and RB[top].mean() > 0)}")
    yr = pd.DataFrame({'y': [t['day'].year for t in TB], 'top': RB[top], 'base': RB[BASE]}).groupby('y').mean().round(1)
    print('era B by year:', yr.to_dict())
    # path anatomy (in R units with s = 0.5, gross)
    for era, T in (('A', TA), ('B', TB)):
        mfe, mae, tmfe, tprof, give, first = [], [], [], [], [], []
        for t in T:
            o, h, l, c = t['a']; d = t['dir']; ep = o[E0]; R = 0.5 * t['adr'] / 1e4 * ep
            fav = d * ((h if d > 0 else l)[E0:] - ep); adv = d * ((l if d > 0 else h)[E0:] - ep)
            mfe.append(fav.max() / R); mae.append(adv.min() / R); tmfe.append(int(fav.argmax()))
            pr = np.where(d * (c[E0:] - ep) > (0.942 / 1e4 * ep if era == 'A' else 1.5))[0]; tprof.append(pr[0] if len(pr) else np.nan)
            give.append((fav.max() - d * (c[389] - ep)) / R)
            hitS = np.where(adv <= -R)[0]; hit1 = np.where(fav >= R)[0]; hit2 = np.where(fav >= 2 * R)[0]
            fs = hitS[0] if len(hitS) else 999
            first.append(('1R' if len(hit1) and hit1[0] < fs else 'stop' if fs < 999 else 'neither',
                          bool(len(hit2) and hit2[0] < fs)))
        f = pd.Series([x[0] for x in first]).value_counts(normalize=True).round(2).to_dict()
        print(f"\nPATH era {era} (R = 0.5 x ADR20, median R = {np.median([0.5 * t['adr'] for t in T]):.0f} bp): MFE median {np.median(mfe):.2f}R p75 {np.percentile(mfe, 75):.2f}R | "
              f"MAE median {np.median(mae):.2f}R p10 {np.percentile(mae, 10):.2f}R | time-to-MFE median {np.median(tmfe):.0f} min | "
              f"time to first net profit median {np.nanmedian(tprof):.0f} min | giveback median {np.median(give):.2f}R | "
              f"first touched: {f} | +2R before stop {np.mean([x[1] for x in first]):.0%}")
