"""Options research helpers (OPT program, 2026-11-05). Real chains: Cboe free delayed quotes (data/options_snapshots/<date>/).
Fees: IBKR US options (tiered, low volume): premium < $0.05 $0.25, $0.05-0.10 $0.50, >= $0.10 $0.65 per contract, $1 minimum per order,
plus about $0.05 per contract regulatory/clearing. NANOS: $0.065 + about $0.05 per contract, no order minimum."""
import json, re
import numpy as np, pandas as pd
from scipy.stats import norm

MULT = {'QQQ': 100, 'SPY': 100, 'XSP': 100, 'NANOS': 1, 'IWM': 100}
SYM = re.compile(r'([A-Z0-9]+?)(\d{6})([CP])(\d{8})$')


def fee(under, premium, n=1):
    """commission + third-party fees for n contracts of one leg (one side)."""
    if under == 'NANOS': return n * (0.065 + 0.05)
    per = 0.25 if premium < 0.05 else 0.50 if premium < 0.10 else 0.65
    return max(1.0, n * per) + n * 0.05


def chain(path, under):
    j = json.load(open(path)); d = j['data']; rows = []
    for o in d['options']:
        m = SYM.search(o['option'])
        if not m or not m.group(1).endswith(under[-3:] if under != 'NANOS' else 'NANOS'): continue
        rows.append(dict(exp=pd.Timestamp('20' + m.group(2)), cp=m.group(3), K=int(m.group(4)) / 1000, bid=o['bid'], ask=o['ask'], iv=o['iv'], delta=o['delta'],
                         gamma=o['gamma'], theta=o['theta'], vega=o['vega'], theo=o['theo'], oi=o['open_interest'], vol=o['volume'], last=o['last_trade_price']))
    return pd.DataFrame(rows), float(d['current_price']), j['timestamp']


def bs(S, K, T, sig, cp, r=0.04):
    if T <= 0 or sig <= 0: return np.maximum(S - K, 0) if cp == 'C' else np.maximum(K - S, 0)
    d1 = (np.log(S / K) + (r + sig * sig / 2) * T) / (sig * np.sqrt(T)); d2 = d1 - sig * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2) if cp == 'C' else K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)


def daily_index(fred_csv, vol_csv):
    """daily closes + the vol index (prior close known), aligned."""
    p = pd.read_csv(fred_csv, parse_dates=[0], na_values='.').dropna(); p.columns = ['date', 'px']; p = p.set_index('date').px
    v = pd.read_csv(vol_csv); v['date'] = pd.to_datetime(v.DATE, format='%m/%d/%Y'); v = v.set_index('date').CLOSE
    df = pd.DataFrame(dict(px=p)).join(v.rename('iv'), how='inner'); return df


def z_paths(df, h):
    """vol-normalised h-day log returns: log(S_{t+h}/S_t) / (iv_t/100 * sqrt(h/252)), overlapping windows."""
    r = np.log(df.px.shift(-h) / df.px); z = r / (df.iv / 100 * np.sqrt(h / 252)); return z.dropna()
