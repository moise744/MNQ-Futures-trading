"""v23.196 per reports/PREREG_LONG_TERM_INVESTING_V23_196.md. Descriptive investing study (not a trading edge)."""
import glob, json
import numpy as np, pandas as pd

N = pd.read_csv('data/sealed_s4/fred_nasdaq100.csv'); N.columns = ['d', 'v']
N['d'] = pd.to_datetime(N.d); N['v'] = pd.to_numeric(N.v, errors='coerce'); N = N.dropna().set_index('d').v
Y = pd.read_csv('data/external_macro/fred_dgs2.csv'); Y.columns = ['d', 'y']; Y['d'] = pd.to_datetime(Y.d)
Y['y'] = pd.to_numeric(Y.y, errors='coerce'); Y = Y.dropna().set_index('d').y
P = N.resample('M').last(); y = Y.resample('M').last().reindex(P.index).ffill()
r = P.pct_change(); cash_m = (y / 100 / 12).shift(1)                       # cash earned during month t at the yield known at t-1
sma = P.rolling(10).mean(); sig_sma = (P > sma).astype(float)
cash12 = (1 + cash_m).rolling(12).apply(np.prod, raw=True) - 1
sig_tsm = (P.pct_change(12) > cash12).astype(float)
print(f"boundary: NDX month-end {P.index[0].date()} {P.iloc[0]:.1f} .. {P.index[-1].date()} {P.iloc[-1]:.1f}; DGS2 2008-12 {y.loc['2008-12'].iloc[0]:.2f}%")


def run(sig, cash):
    pos = sig.shift(1)                                                     # decided at month-end, held next month
    sw = pos.diff().abs().fillna(0)
    return (pos * r + (1 - pos) * cash - 0.001 * sw).dropna(), pos


def stats_(x, cash):
    eq = (1 + x).cumprod(); yrs = len(x) / 12
    ex = x - cash.reindex(x.index)
    return dict(CAGR=eq.iloc[-1] ** (1 / yrs) - 1, vol=x.std() * 12 ** 0.5, maxDD=(eq / eq.cummax() - 1).min(),
                Sharpe=ex.mean() / ex.std() * 12 ** 0.5, worst12=(1 + x).rolling(12).apply(np.prod, raw=True).min() - 1)


start = sig_tsm.dropna().index[12]                                         # common start once TSM12 has a full window
out = {}
for cl, cash in (('cash=2y yield', cash_m.fillna(0)), ('cash=0%', cash_m * 0)):
    print(f"\n=== I1, {cl}, common start {start.date()} ===")
    for nm, sig in (('BH', pd.Series(1.0, index=P.index)), ('SMA10', sig_sma), ('TSM12', sig_tsm)):
        x, pos = run(sig, cash); x = x[x.index > start]
        for lab, lo in (('full', start), ('post-pub', pd.Timestamp('2008-01-31') if nm == 'SMA10' else pd.Timestamp('2013-01-31') if nm == 'TSM12' else start)):
            s = stats_(x[x.index >= lo], cash.fillna(0))
            print(f"  {nm:5s} {lab:8s}: CAGR {s['CAGR']:+.1%}, vol {s['vol']:.1%}, max DD {s['maxDD']:.0%}, Sharpe {s['Sharpe']:.2f}, worst 12m {s['worst12']:+.0%}"
                  + (f", invested {pos[pos.index > start].mean():.0%}" if lab == 'full' else ''))
        if cl == 'cash=2y yield': out[nm] = x

print("\n=== I2 savings plan: $200 start + $20/month, 10 years ===")
for nm in ('BH', 'SMA10'):
    x = out[nm]; res = []
    for i in range(len(x) - 120 + 1):
        w = x.iloc[i:i + 120]; v = 200.0
        for k, ret in enumerate(w.values):
            if k: v += 20
            v *= 1 + ret
        res.append(v)
    res = np.array(res); paid = 200 + 20 * 119
    print(f"  {nm:5s}: {len(res)} start months, paid ${paid:,} -> median ${np.median(res):,.0f}, worst ${res.min():,.0f}, best ${res.max():,.0f}, ended below contributions {np.mean(res < paid):.0%}")

print("\n=== I3 Bitcoin funding (cash-and-carry income, gross) ===")
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('data/btc_funding/*.csv'))]) if glob.glob('data/btc_funding/*.csv') else None
if F is None:
    F = pd.DataFrame(json.load(open(sorted(glob.glob('data/btc_funding/*'))[0])))
tcol = [c for c in F.columns if c.lower() in ('ts', 'time', 'fundingtime')][0]; rcol = [c for c in F.columns if 'rate' in c.lower()][0]
F['t'] = pd.to_datetime(F[tcol], unit='ms', utc=True) if np.issubdtype(F[tcol].dtype, np.number) else pd.to_datetime(F[tcol], utc=True, format='ISO8601')
F['f'] = pd.to_numeric(F[rcol]); F = F.drop_duplicates('t').set_index('t').sort_index()
for yr, g in F.groupby(F.index.year):
    s30 = g.f.rolling('30D').sum()
    print(f"  {yr}: {len(g)} settlements, annualised {g.f.mean() * 3 * 365:+.1%}, negative {np.mean(g.f < 0):.0%}, worst 30-day {s30.min():+.2%}")

# chart data for the report page (BH / SMA10 / TSM12 growth of $200, 2y-yield cash)
eq = {nm: (200 * (1 + out[nm]).cumprod()).round(2) for nm in ('BH', 'SMA10', 'TSM12')}
fund = {str(yr): round(g.f.mean() * 3 * 365 * 100, 1) for yr, g in F.groupby(F.index.year)}
json.dump({'dates': [d.strftime('%Y-%m') for d in eq['BH'].index], **{k: v.tolist() for k, v in eq.items()}, 'funding': fund},
          open('reports/long_term_investing_v23_196.json', 'w'))
