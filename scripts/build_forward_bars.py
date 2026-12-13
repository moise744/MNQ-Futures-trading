"""Build one continuous 1-minute MNQ bar file for the forward trackers from (1) the owned history (Databento 2025 corpus +
the Jan-May 2026 bars) and (2) any broker/demo exports dropped into data/forward_bars/inbox/ (*.csv or *.txt).

Accepted export formats (detected automatically, one row per 1-minute bar):
  1. Generic CSV with a header: timestamp (or datetime / date+time), open, high, low, close, volume.
  2. TradingView "Export chart data" CSV: time (unix seconds or ISO text), open, high, low, close, Volume.
     TradingView time = the bar's OPEN time.
  3. NinjaTrader historical export (.txt, no header, ';'-separated): yyyyMMdd HHmmss;open;high;low;close;volume.
     NinjaTrader stamps a bar with its CLOSE time, so these are shifted back 1 minute automatically.
Pass --tz for exports without a timezone (default America/New_York; e.g. America/Chicago for CME-time exports, UTC).
Unix-second timestamps are always UTC. Use --stamp end if a generic export stamps bars at their close.
Bars must be the CURRENT front-month MNQ contract (MNQZ26, MNQH27, ...).

Output: data/forward_bars/combined.csv (timestamp in UTC), read by scripts/forward_daily_all.py and the single trackers.
Notes: the owned history is roll-adjusted while broker bars are raw; the trackers use same-day returns, ranges and volume
ratios, so this is acceptable, but after each quarterly roll keep >= 2 days of the new contract before trusting signals.
Never import Yahoo data here (owner rule)."""
import argparse, glob, os, sys
sys.path.insert(0, '.')
import pandas as pd
from datetime import date

COLS = ['open', 'high', 'low', 'close', 'volume']


def read_export(f, tz, stamp):
    """Return a UTC-indexed OHLCV frame of bar OPEN times from one export file, whatever its format."""
    with open(f, 'r', encoding='utf-8-sig') as h: first = h.readline().strip()
    if ';' in first and first[:8].isdigit():                                   # NinjaTrader: yyyyMMdd HHmmss;o;h;l;c;v
        d = pd.read_csv(f, sep=';', header=None, names=['ts'] + COLS)
        ts = pd.to_datetime(d.ts, format='%Y%m%d %H%M%S').dt.tz_localize(tz) - pd.Timedelta(minutes=1)
    else:
        d = pd.read_csv(f); d.columns = [c.strip().lower() for c in d.columns]
        if 'timestamp' in d.columns: raw = d.timestamp
        elif 'datetime' in d.columns: raw = d.datetime
        elif 'time' in d.columns and 'date' in d.columns: raw = d.date.astype(str) + ' ' + d.time.astype(str)
        elif 'time' in d.columns: raw = d.time
        elif 'date' in d.columns: raw = d.date
        else: sys.exit(f'{f}: no time column (expected timestamp, datetime, time, or date+time)')
        if 'volume' not in d.columns and 'vol' in d.columns: d['volume'] = d.vol
        missing = [c for c in COLS if c not in d.columns]
        if missing: sys.exit(f'{f}: missing columns {missing}')
        if pd.api.types.is_numeric_dtype(raw):                                 # unix seconds (TradingView default) = UTC
            ts = pd.to_datetime(raw, unit='s', utc=True)
        else:
            ts = pd.to_datetime(raw, utc=False)
            if ts.dt.tz is None: ts = ts.dt.tz_localize(tz)
        if stamp == 'end': ts = ts - pd.Timedelta(minutes=1)
    d.index = pd.DatetimeIndex(ts).tz_convert('UTC')
    return d[COLS].astype(float)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--tz', default='America/New_York')
    ap.add_argument('--stamp', choices=['open', 'end'], default='open', help='generic CSV only: are bars stamped at their open or close time?')
    ap.add_argument('--inbox', default='data/forward_bars/inbox')
    ap.add_argument('--out', default='data/forward_bars/combined.csv')
    a = ap.parse_args(argv)
    os.makedirs(a.inbox, exist_ok=True)
    from engine.corpus import load_continuous_front_month
    hist = load_continuous_front_month(roll_adjust=True, start=date(2025, 1, 1), end=date(2025, 12, 31))[COLS]
    hist.index = hist.index.tz_convert('UTC')
    parts = [hist]
    p26 = 'reports/_mbo_cache/flow_2026_true_ohlc.parquet'
    if os.path.exists(p26):
        m = pd.read_parquet(p26); m['ts'] = pd.to_datetime(m['minute'], utc=True)
        parts.append(m.assign(volume=m.buy_vol + m.sell_vol).set_index('ts')[COLS])
    files = sorted(glob.glob(os.path.join(a.inbox, '*.csv')) + glob.glob(os.path.join(a.inbox, '*.txt')))
    for f in files:
        E = read_export(f, a.tz, a.stamp); parts.append(E)
        print(f'  {os.path.basename(f)}: {len(E):,} bars, {E.index.min()} .. {E.index.max()} UTC')
    X = pd.concat(parts); X = X[~X.index.duplicated(keep='last')].sort_index()
    X.index.name = 'timestamp'; X.to_csv(a.out)
    print(f'history + {len(files)} broker file(s): {len(X):,} bars, {X.index.min()} .. {X.index.max()} -> {a.out}')
    if files:
        s = X.index.to_series(); s = s[s >= '2026-05-01']
        gaps = s.diff(); big = gaps[gaps > pd.Timedelta(days=4)]
        if len(big): print('WARNING: data gaps longer than 4 days (missing exports?):', [f'{(t - g).date()} -> {t.date()}' for t, g in big.items()])
        else: print('no gaps longer than 4 days since May 2026: OK')
    return a.out


if __name__ == '__main__':
    main()
