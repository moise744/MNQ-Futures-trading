"""v23.130 MBO 1-second RTH feature panel builder (owner decision v23.129). One parquet per day in reports/_mbo_cache/sec_panel/.
Front month = the outright symbol (no '-') with the most events that day. RTH 09:30:00-15:59:59 New York.
Per second: last trade price (lp), buy/sell aggressor volume (bv/sv), trade count, large aggressor volume (event >= 10 lots; lbv/lsv),
sweep counts (one aggressor event filling >= 3 distinct prices; swb/sws), near-touch book activity within 4 ticks of the last trade
price: adds and cancels by side (addb/adda/canb/cana, contracts). Usage: python scripts/mbo_second_panel.py YEAR [WORKER NWORKERS]"""
import glob, os, sys, time
import numpy as np, pandas as pd
import databento as db
NY = 'America/New_York'; OUT = 'reports/_mbo_cache/sec_panel'


def one_day(f, out_dir=None):
    D = os.path.basename(f)[18:28]; out = f"{out_dir or OUT}/{D}.parquet"
    if os.path.exists(out): return 'skip'
    t0 = pd.Timestamp(f'{D} 09:30:00', tz=NY).tz_convert('UTC'); t1 = pd.Timestamp(f'{D} 16:00:00', tz=NY).tz_convert('UTC')
    parts = []
    for ch in db.DBNStore.from_file(f).to_df(count=4_000_000):                      # chunked: 2026 days are ~3x larger than 2020
        ch = ch[(ch.ts_event >= t0) & (ch.ts_event < t1)]                                # RTH of the file's calendar date
        if len(ch): parts.append(ch[['ts_event', 'action', 'side', 'price', 'size', 'symbol']].reset_index(drop=True))
    if not parts: return 'no rth'
    df = pd.concat(parts, ignore_index=True)
    df = df[~df.symbol.str.contains('-', na=True)]
    if df.empty: return 'no rth'
    fm = df.symbol.value_counts().idxmax(); df = df[df.symbol == fm].copy()
    df['sec'] = df.ts_event.dt.floor('s')
    idx = pd.date_range(t0, t1 - pd.Timedelta(seconds=1), freq='s')
    tr = df[(df.action == 'T') & df.side.isin(['A', 'B'])]
    ev = tr.groupby(['ts_event', 'side']).agg(vol=('size', 'sum'), nprice=('price', 'nunique'), px=('price', 'last'), sec=('sec', 'first')).reset_index()
    ev['buy'] = ev.side == 'B'                                    # Databento MBO trade side = aggressor side (B = buyer-initiated)
    ev['large'] = ev.vol >= 10; ev['sweep'] = ev.nprice >= 3
    lp = tr.groupby('sec').price.last()
    P = pd.DataFrame(index=idx)
    P['lp'] = lp.reindex(idx).ffill()
    P['n'] = ev.groupby('sec').size().reindex(idx).fillna(0)
    for name, m, how in (('bv', ev.buy, 'vol'), ('sv', ~ev.buy, 'vol'), ('lbv', ev.buy & ev.large, 'vol'), ('lsv', ~ev.buy & ev.large, 'vol'),
                         ('swb', ev.buy & ev.sweep, 'cnt'), ('sws', ~ev.buy & ev.sweep, 'cnt')):
        e = ev[m]; v = e.groupby('sec').vol.sum() if how == 'vol' else e.groupby('sec').size()
        P[name] = v.reindex(idx).fillna(0).values
    bk = df[df.action.isin(['A', 'C'])][['action', 'side', 'price', 'size', 'sec']]
    bk = bk.assign(lp=P.lp.reindex(bk.sec).values)
    bk = bk[(bk.price - bk.lp).abs() <= 1.0]                      # within 4 ticks of the prevailing last trade price
    for a, sd, name in (('A', 'B', 'addb'), ('A', 'A', 'adda'), ('C', 'B', 'canb'), ('C', 'A', 'cana')):
        P[name] = bk[(bk.action == a) & (bk.side == sd)].groupby('sec')['size'].sum().reindex(idx).fillna(0).values
    P.index = P.index.tz_convert(NY); P.index.name = 'sec'
    P = P.astype('float32'); P['sym'] = fm
    P.to_parquet(out)
    return f'ok {fm} sec_with_trades {(P.n > 0).sum()}'


if __name__ == '__main__':
    year = sys.argv[1]; w, nw = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    files = sorted(glob.glob(f'data/mbo/glbx-mdp3-mnq-mbo-{year}-*.dbn.zst'))[w::nw]
    for f in files:
        t0 = time.time(); r = one_day(f); print(os.path.basename(f), r, round(time.time() - t0, 1), 's', flush=True)
