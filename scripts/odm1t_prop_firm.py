"""Owner question 2026-10-18: can ODM1-T pass and pay at a prop firm? Descriptive engineering on inspected MNQ 2020-2025 ODM1-T trades
(frozen rule; reports/odm1t_calendar.json). Rules = Earn2Trade GAU50/TCP50 as read 2026-10-02 (reports/EARN2TRADE_FEASIBILITY.md):
target $3,000, EOD trailing drawdown $2,000 (checked with each trade's worst point), daily loss limit $1,100, 30% consistency, $170/month;
funded: 80% split above a $2,000 buffer, $139 activation, floor assumed to stop trailing at the start (as in v23.84), weekly withdrawal.
Worst point of a trade day = -1R x micros (conservative: any trade may touch its stop distance before working).
Bootstrap of whole real weeks (all weekdays, ODM1-T trades on 28% of them), 4,000 paths per cell. Edge: as backtested, and with
the realistic haircut (-0.06R per trade, about half the backtest edge)."""
import json
import numpy as np, pandas as pd
T = pd.DataFrame([d for d in json.load(open('reports/odm1t_calendar.json'))]); T['date'] = pd.to_datetime(T.date)
T = T[(T.date >= '2020-01-01') & (T.date <= '2025-12-31')].reset_index(drop=True)
T['u'] = T.u.fillna(0.0); T['Rusd'] = (2 * T.r).fillna(0.0)                         # per 1 micro
wk = T.date.dt.to_period('W'); weeks = [np.where(wk == w)[0] for w in wk.unique()]
TGT, DDL, DLL, FEE, ACT = 3000, 2000, 1100, 170, 139
rng = np.random.default_rng(84)


def run(micros, haircut, n=4000, maxdays=750, horizon=250):
    pnl = micros * (T.u.values - haircut * T.Rusd.values); worst = -micros * T.Rusd.values
    worst = np.where(T.Rusd.values > 0, np.minimum(worst, pnl), 0.0)
    res = []
    for _ in range(n):
        bal = hw = best = 0.0; d = 0; st = 'open'
        while d < maxdays and st == 'open':
            for i in weeks[rng.integers(len(weeks))]:
                d += 1
                if worst[i] <= -DLL or bal + worst[i] <= hw - DDL: st = 'fail'; break
                bal += pnl[i]; hw = max(hw, bal); best = max(best, pnl[i])
                if bal >= TGT and best < 0.3 * bal: st = 'pass'; break
        fees = int(np.ceil(d / 21)) * FEE; pay = 0.0; blown = False
        if st == 'pass':                                                             # funded year
            fb = 0.0; fhw = 0.0; fd = 0; first = True
            while fd < horizon and not blown:
                for i in weeks[rng.integers(len(weeks))]:
                    fd += 1
                    floor = min(fhw - DDL, 0.0)
                    if worst[i] <= -DLL or fb + worst[i] <= floor: blown = True; break
                    fb += pnl[i]; fhw = max(fhw, fb)
                if not blown and fb > DDL:                                           # weekly withdrawal above the buffer
                    w = 0.8 * (fb - DDL); pay += w - (ACT if first else 0); first = False; fb = DDL; fhw = max(fhw, fb)
        res.append((st, d, fees, pay, blown))
    o = pd.DataFrame(res, columns=['st', 'days', 'fees', 'pay', 'blown'])
    p = (o.st == 'pass').mean()
    return dict(micros=micros, p_pass=f"{p:.0%}", p_fail=f"{(o.st == 'fail').mean():.0%}", months_to_pass=round(o[o.st == 'pass'].days.median() / 21, 1) if p else None,
                fees_per_attempt=round(o.fees.mean()), funded_payout_1y=round(o[o.st == 'pass'].pay.mean()) if p else 0,
                funded_blown_1y=f"{o[o.st == 'pass'].blown.mean():.0%}" if p else '-', EV_per_attempt=round((o.pay - o.fees).mean()))


print(f"ODM1-T trades {int((T.Rusd > 0).sum())} on {len(T)} weekdays | per micro: mean ${T.u[T.Rusd > 0].mean():.2f}/trade, median risk (1R) ${T.Rusd[T.Rusd > 0].median():.0f}")
for lab, hc in (('BACKTEST edge', 0.0), ('REALISTIC edge (about half)', 0.06)):
    print(f"\n{lab}:"); print(pd.DataFrame([run(m, hc) for m in (1, 2, 3, 4, 5, 6, 8)]).to_string(index=False))
