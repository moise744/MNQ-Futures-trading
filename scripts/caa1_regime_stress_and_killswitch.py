"""CAA1 (limit entry) regime/slippage stress test + forward kill-switch calibration (v23.48). Descriptive; no rule changes.
Regimes (all causal, known before the trade): prior-day VIX tercile, 20-day ATR tercile (vs prior 250 days), 20-day trend
(sign of the 20-day MNQ return), entry-minute volume tercile, and clustered signals (another signal within the previous 60 min).
Slippage stress: extra slippage per side needed to drive each regime's mean to zero (breakeven slip = mean / 2).
Kill switch: bootstrap the per-trade REALISTIC distribution (mean +3.04) and a ZERO-edge distribution (mean 0) to set
checkpoint thresholds at n = 40/80/120/200 with a false-stop rate of about 5% per checkpoint under the realistic edge."""
import pickle
import numpy as np, pandas as pd
rng = np.random.default_rng(11)
L = pd.read_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', parse_dates=['trade_date'])
L['ts'] = pd.to_datetime(L.entry_ts, utc=True).dt.tz_convert('America/New_York'); L = L.sort_values('ts').reset_index(drop=True)
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); keys = sorted(D)
cl = pd.Series({pd.Timestamp(k): D[k].close.iloc[-1] for k in keys}); rg = pd.Series({pd.Timestamp(k): D[k].high.max() - D[k].low.min() for k in keys})
atr = rg.rolling(20).mean(); atr_p = atr.rolling(250, min_periods=120).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
tr20 = cl / cl.shift(20) - 1
V = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); V['VIXCLS'] = pd.to_numeric(V.VIXCLS, errors='coerce')
V = V.dropna().set_index('observation_date').VIXCLS
def prior(s, d): x = s[s.index < d]; return x.iloc[-1] if len(x) else np.nan
L['vix'] = [prior(V, d) for d in L.trade_date]; L['atrp'] = [prior(atr_p, d) for d in L.trade_date]; L['tr'] = [prior(tr20, d) for d in L.trade_date]
L['evol'] = [D[t.date()].volume.get(t, np.nan) if t.date() in D else np.nan for t in L.ts]
L['clus'] = L.ts.diff().dt.total_seconds().fillna(1e9) <= 3600
out = []
def P(s=''): out.append(s); print(s)
P('# CAA1 regime and slippage stress test (limit entry, net pt per trade, 2020-2025, 440 trades)')
P('Breakeven extra slippage per side = mean / 2 (a round trip pays slippage twice).\n')
P('| Regime | Bucket | n | Mean net pt | Win | Breakeven extra slip/side |'); P('|---|---|---|---|---|---|')
def rows(name, s):
    for b, g in L.groupby(s, observed=True):
        m = g.net_pnl_pts.mean(); P(f'| {name} | {b} | {len(g)} | {m:+.2f} | {(g.net_pnl_pts > 0).mean():.0%} | {max(m, 0) / 2:.2f} pt |')
rows('VIX (prior day)', pd.cut(L.vix, [0, 17, 23, 100], labels=['<17', '17-23', '>23']))
rows('Volatility (20d ATR pctile)', pd.cut(L.atrp, [-.01, 1 / 3, 2 / 3, 1.01], labels=['low', 'mid', 'high']))
rows('Trend (20d return)', np.where(L.tr > 0, 'up-trend', 'down-trend'))
rows('Trade vs trend', np.where(np.sign(L.tr) == np.where(L.direction == 'LONG', 1, -1), 'with trend', 'against trend'))
rows('Entry-minute volume', pd.qcut(L.evol, 3, labels=['low', 'mid', 'high']))
rows('Clustered (signal < 60 min before)', np.where(L.clus, 'clustered', 'isolated'))
P(f'\nAll trades: mean {L.net_pnl_pts.mean():+.2f}, breakeven extra slip {L.net_pnl_pts.mean() / 2:.2f} pt/side. REALISTIC mean +3.04 -> breakeven extra slip about 1.5 pt/side.')
# kill switch
x = L.net_pnl_pts.to_numpy(); real = x - (x.mean() - 3.04); zero = x - x.mean()
P('\n# Kill-switch calibration (bootstrap of per-trade outcomes, 20,000 paths)')
P('| Checkpoint (trades) | STOP if cumulative mean net below | P(false stop) if the edge is real (+3.0) | P(stop) if the edge is ZERO | P(stop) if the edge is -1.5 |'); P('|---|---|---|---|---|')
cks = [40, 80, 120, 200]; thr = {}
sims_r = rng.choice(real, (20000, max(cks))); sims_z = rng.choice(zero, (20000, max(cks))); sims_n = rng.choice(zero - 1.5, (20000, max(cks)))
alive_r = np.ones(20000, bool); alive_z = np.ones(20000, bool); alive_n = np.ones(20000, bool)
for n in cks:
    mr = sims_r[:, :n].mean(1); t = np.quantile(mr, .05); thr[n] = t
    sr, sz, sn = alive_r & (mr < t), alive_z & (sims_z[:, :n].mean(1) < t), alive_n & (sims_n[:, :n].mean(1) < t)
    P(f'| {n} | {t:+.2f} pt | {sr.mean():.1%} (cumulative {1 - (alive_r & ~sr).mean():.1%}) | {sz.mean():.1%} (cum {1 - (alive_z & ~sz).mean():.1%}) | {sn.mean():.1%} (cum {1 - (alive_n & ~sn).mean():.1%}) |')
    alive_r &= ~sr; alive_z &= ~sz; alive_n &= ~sn
P('\nInterpretation: the kill switch is deliberately lenient early (a +3 pt edge with sd about 39 pt per trade is noisy), so a dead edge is usually caught by 120-200 trades (about 1.5-2.5 years at about 80 trades/yr), not by 40.')
K = next(i for i, o in enumerate(out) if 'Kill-switch calibration' in o)
from scipy import stats as _st
sd = x.std()
for eff in (3.04, 5.68):
    n_req = ((1.645 + 0.842) * sd / eff) ** 2; P(f'Trades needed to confirm a {eff:+.2f} pt edge vs 0 (one-sided alpha .05, power 80%): about {n_req:,.0f} (about {n_req / 80:.1f} years at 80 trades/yr)')
open('reports/CAA1_REGIME_STRESS_TEST.md', 'w', encoding='utf-8').write('\n'.join(out[:K]) + '\n')
open('reports/CAA1_KILL_SWITCH_RULE.md', 'w', encoding='utf-8').write(
    '# CAA1 forward kill-switch rule (fixed 2026-10-02, BEFORE any forward/live trade; v23.48)\n\n'
    'Applies to the CAA1 rule card (`reports/CAA1_FINAL_RULE_CARD.md`), counting every forward (paper or live) CAA1 trade in order, net of actual costs, in MNQ points per contract.\n\n'
    + '\n'.join(out[K:]) +
    '\n\n**Rule:** at each checkpoint, if the cumulative mean net per trade is below the threshold, STOP trading CAA1 (classification -> REJECTED on forward data). '
    'Thresholds are fixed now and never moved. Between checkpoints no decision is made (no optional stopping). Additional hard stop: any single-day loss beyond the worst historical day x 2, pending review.\n')
