"""Two-era intraday rule library, per reports/PREREG_TWO_ERA_RULE_LIBRARY_V23_94.md (24 rules, fixed parameters).
Era A: Dukascopy USATECH CFD RTH 2012-2019. Era B: MNQ RTH 2020-2025. Entry at next bar open after the signal bar."""
import glob, pickle, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

NY = 'America/New_York'
GRID = pd.date_range('2000-01-01 09:30', '2000-01-01 15:59', freq='1min').time


def to_sessions(R, cols):
    out = {}
    for d, g in R.groupby(R.index.date):
        if len(g) < 380:
            continue
        g = g[~g.index.duplicated()]
        g.index = g.index.time
        g = g.reindex(GRID)
        c = g[cols[3]].ffill().bfill()
        o = g[cols[0]].fillna(c); h = g[cols[1]].fillna(c); l = g[cols[2]].fillna(c)
        out[pd.Timestamp(d)] = np.vstack([o.values, h.values, l.values, c.values]).astype(float)
    return out


def load():
    X = []
    for f in sorted(glob.glob('data/dukascopy_index/USATECHIDXUSD/*.pkl')):
        if '2012-01-01' <= f[-14:-4] < '2020-01-01':
            X += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(X, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
    X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
    R = X.between_time('09:30', '15:59'); R = R[R.index.dayofweek < 5]
    A = to_sessions(R, ['o', 'h', 'l', 'c'])
    D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
    B = to_sessions(pd.concat([g for k, g in D.items() if 2020 <= k.year <= 2025]).sort_index(), ['open', 'high', 'low', 'close'])
    return A, B


def run_rules(S, era):
    days = sorted(S)
    T = []                                                    # (rule, day, entry_px, exit_px, dir)
    def add(rule, d, ei, xi, dr, xpx=None):
        a = S[d]
        if ei > 389 or xi > 389 or ei > xi:
            return
        T.append((rule, d, a[0, ei], a[3, xi] if xpx is None else xpx, dr))
    prev = None
    rng_hist, fh_hist = [], []
    hist = []                                                 # (high, low) per day
    # cross-session 5-min returns for the shock SD (rules 18/19)
    r5_all = []
    for d in days:
        a = S[d]; o, h, l, c = a
        if prev is not None:
            pc, ph, pl = S[prev][3, -1], S[prev][1].max(), S[prev][2].min()
        else:
            pc = ph = pl = None
        # --- 1/2/3 ORB
        for rule, n in ((1, 15), (2, 30)):
            hi, lo = h[:n].max(), l[:n].min()
            for i in range(n, 331):
                if c[i] > hi or c[i] < lo:
                    dr = 1 if c[i] > hi else -1
                    add(rule, d, i + 1, 389, dr)
                    if rule == 1:
                        for j in range(i + 1, min(i + 16, 389)):
                            if lo <= c[j] <= hi:
                                add(3, d, j + 1, 389, -dr); break
                    if rule == 2 and len(hist) >= 2:
                        (h1, l1), (h2, l2) = hist[-1], hist[-2]
                        if h1 < h2 and l1 > l2:
                            add(12, d, i + 1, 389, dr)
                    if rule == 2 and len(rng_hist) >= 7 and rng_hist[-1] == min(rng_hist[-7:]):
                        add(13, d, i + 1, 389, dr)
                    break
        # --- 4/5/6 time momentum
        for rule, k in ((4, 29), (5, 149), (6, 329)):
            s = np.sign(c[k] - o[0])
            if s: add(rule, d, k + 1, 389, s)
        # --- 7/8 prior-day levels
        if ph is not None:
            for i in range(5, 331):
                if c[i] > ph or c[i] < pl:
                    dr = 1 if c[i] > ph else -1
                    add(7, d, i + 1, 389, dr)
                    for j in range(i + 1, min(i + 16, 389)):
                        if pl <= c[j] <= ph:
                            add(8, d, j + 1, 389, -dr); break
                    break
            # --- 9/10 gaps
            g = o[0] / pc - 1
            if abs(g) > 0.003:
                add(9, d, 1, 389, np.sign(g))
                dr = -np.sign(g); xpx = None
                for j in range(1, 390):
                    if (dr > 0 and h[j] >= pc * (1 + 0.5e-4)) or (dr < 0 and l[j] <= pc * (1 - 0.5e-4)):
                        xpx = pc; xi = j; break
                if xpx is not None: add(10, d, 1, xi, dr, xpx)
                else: add(10, d, 1, 389, dr)
        # --- 11 midday range breakout
        hi, lo = h[120:240].max(), l[120:240].min()
        for i in range(240, 331):
            if c[i] > hi or c[i] < lo:
                add(11, d, i + 1, 389, 1 if c[i] > hi else -1); break
        # --- 14 trend day
        fh = h[:60].max() - l[:60].min()
        if len(fh_hist) >= 20 and fh > 1.5 * np.mean(fh_hist[-20:]) and fh > 0:
            pos = (c[59] - l[:60].min()) / fh
            if pos >= 0.8: add(14, d, 60, 389, 1)
            elif pos <= 0.2: add(14, d, 60, 389, -1)
        # --- 5-min based rules (15-20)
        idx5 = np.arange(4, 390, 5); c5 = c[idx5]
        r5 = np.r_[np.nan, np.diff(c5) / c5[:-1]]
        # RSI(2), Wilder
        dlt = np.diff(c5); up = np.clip(dlt, 0, None); dn = np.clip(-dlt, 0, None)
        rsi = np.full(len(c5), np.nan); au = ad = None
        for k in range(1, len(c5)):
            if k <= 2:
                if k == 2: au, ad = up[:2].mean(), dn[:2].mean()
                else: continue
            else:
                au = (au * 1 + up[k - 1]) / 2; ad = (ad * 1 + dn[k - 1]) / 2
            rsi[k] = 100 if ad == 0 else 100 - 100 / (1 + au / ad)
        mid = pd.Series(c5).rolling(20).mean().values; sd = pd.Series(c5).rolling(20).std().values
        busy = {r: -1 for r in (15, 16, 17, 18, 19, 20)}
        for k in range(len(c5)):
            m = idx5[k]
            if m < 30 or m > 345: continue
            if m > busy[15] and not np.isnan(rsi[k]) and (rsi[k] < 5 or rsi[k] > 95):
                add(15, d, m + 1, m + 30, 1 if rsi[k] < 5 else -1); busy[15] = m + 30
            if m > busy[16] and not np.isnan(sd[k]) and sd[k] > 0 and abs(c5[k] - mid[k]) > 2 * sd[k]:
                add(16, d, m + 1, m + 30, -np.sign(c5[k] - mid[k])); busy[16] = m + 30
            if k >= 4 and m > busy[20]:
                s4 = np.sign(np.diff(c5[k - 4:k + 1]))
                if abs(s4.sum()) == 4: add(20, d, m + 1, m + 15, -s4[0]); busy[20] = m + 15
        for k in range(1, len(c5)):
            m = idx5[k]
            past = [x for x in r5_all[-60:]]
            if len(past) >= 40 and 30 <= m <= 345:
                sdp = np.std(past)
                if sdp > 0 and abs(r5[k]) > 3 * sdp:
                    if m > busy[18]: add(18, d, m + 1, m + 15, -np.sign(r5[k])); busy[18] = m + 15
                    if m > busy[19]: add(19, d, m + 1, m + 15, np.sign(r5[k])); busy[19] = m + 15
            r5_all.append(r5[k])
        # --- 17 VWAP stretch
        tp = (h + l + c) / 3; vw = np.cumsum(tp) / np.arange(1, 391); dev = c - vw
        sdv = pd.Series(dev).expanding(30).std().values; busy17 = -1
        for i in range(30, 346):
            if i > busy17 and sdv[i] > 0 and abs(dev[i]) > 2 * sdv[i]:
                add(17, d, i + 1, i + 30, -np.sign(dev[i])); busy17 = i + 30
        # --- 21/22 open drop reclaim / pop fade
        for rule, sgn in ((21, 1), (22, -1)):
            hit = False
            for i in range(0, 270):
                if not hit and ((sgn > 0 and l[i] <= o[0] * (1 - 0.0075)) or (sgn < 0 and h[i] >= o[0] * (1 + 0.0075))):
                    hit = True; continue
                if hit and ((sgn > 0 and c[i] > o[0]) or (sgn < 0 and c[i] < o[0])):
                    add(rule, d, i + 1, 389, sgn); break
        # --- 23/24 calendar
        T.append((23, d, o[330], c[389], 1)); T.append((24, d, o[0], c[29], 1))
        hist.append((h.max(), l.min())); rng_hist.append(h.max() - l.min()); fh_hist.append(fh); prev = d
    X = pd.DataFrame(T, columns=['rule', 'day', 'ep', 'xp', 'dir'])
    X['gross'] = X.dir * (X.xp / X.ep - 1) * 1e4
    X['cost'] = 0.942 if era == 'A' else 1.5 / X.ep * 1e4
    X['net'] = X.gross - X.cost
    X['era'] = era
    return X


if __name__ == '__main__':
    A, B = load()
    print(f'sessions: era A {len(A)} ({min(A).date()}..{max(A).date()}), era B {len(B)} ({min(B).date()}..{max(B).date()})')
    X = pd.concat([run_rules(A, 'A'), run_rules(B, 'B')], ignore_index=True)
    X['sub'] = pd.cut(X.day.dt.year, [2011, 2015, 2019, 2022, 2025], labels=['12-15', '16-19', '20-22', '23-25'])
    X.to_csv('reports/two_era_rule_library_trades.csv', index=False)
    rng = np.random.default_rng(94); res = []
    nB = len(B); yrsA, yrsB = 8, 6
    for r, g in X.groupby('rule'):
        subs = g.groupby('sub', observed=True).net.mean()
        t = stats.ttest_1samp(g.net, 0); p1 = t.pvalue / 2 if t.statistic > 0 else 1 - t.pvalue / 2
        plac = np.nan
        if r <= 22:
            sims = [((rng.choice([-1, 1], len(g)) * g.gross) - g.cost).mean() for _ in range(1000)]
            plac = np.percentile(sims, 95)
        gb = g[g.era == 'B']
        daily = gb.groupby('day').net.sum().reindex(sorted(B), fill_value=0)
        usd = (gb.net / 1e4 * gb.ep * 2).mean() if len(gb) else np.nan
        res.append(dict(rule=r, n=len(g), perYrA=len(g[g.era == 'A']) / yrsA, perYrB=len(gb) / yrsB, net=g.net.mean(), p1=p1,
                        **{f's{k}': subs.get(k, np.nan) for k in ['12-15', '16-19', '20-22', '23-25']}, placebo95=plac,
                        usd_trade_B=usd, daily_sharpe_B=daily.mean() / daily.std() if daily.std() > 0 else np.nan))
    R = pd.DataFrame(res); R['holm'] = multipletests(R.p1, method='holm')[1]
    R['all4'] = R[['s12-15', 's16-19', 's20-22', 's23-25']].gt(0).all(axis=1)
    R['beats_placebo'] = np.where(R.rule <= 22, R.net > R.placebo95, True)
    R['PASS'] = R.all4 & (R.holm < .05) & R.beats_placebo
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
    print(R.round(3).to_string(index=False))
    print('\nPASS:', R[R.PASS].rule.tolist())
    R.to_csv('reports/two_era_rule_library_results.csv', index=False)
