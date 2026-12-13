"""Owner request 2026-10-18: start $200, about $10 risk per trade, let size grow when winning. Engineering on the frozen ODM1-T rule
(per-trade results in R from reports/odm1t_calendar.json, MNQ 2020-May 2026). Sizing schemes compared by bootstrap of the real trade
sequence (block bootstrap of whole months to keep streaks), 1 and 3 years, backtest edge and realistic edge (-0.06R per trade).
Sizing never increases after a loss beyond the scheme's base (no martingale, RESEARCH_RULES.md 4.7)."""
import json
import numpy as np, pandas as pd
D = pd.DataFrame([d for d in json.load(open('reports/odm1t_calendar.json')) if 'R' in d]); D['date'] = pd.to_datetime(D.date)
months = [g.R.values for _, g in D.groupby(D.date.dt.to_period('M'))]
TPY = len(D) / ((D.date.max() - D.date.min()).days / 365.25)
print(f"ODM1-T: {len(D)} trades, {TPY:.0f}/year, mean {D.R.mean():+.3f}R, win {(D.R > 0).mean():.0%}, best {D.R.max():+.1f}R, worst {D.R.min():+.1f}R")


def risk_for(scheme, eq, start, peak, last_win):
    if scheme == 'A fixed $10': return 10.0
    if scheme == 'B 5% of equity': return 0.05 * eq
    if scheme == 'C $10 + 25% of profit': return 10.0 + 0.25 * max(eq - start, 0)
    if scheme == 'D $10 + 50% of profit': return 10.0 + 0.5 * max(eq - start, 0)
    if scheme == 'E double after a win ($10/$20)': return 20.0 if last_win else 10.0
    if scheme == 'F 10% of equity': return 0.10 * eq


SCHEMES = ['A fixed $10', 'B 5% of equity', 'C $10 + 25% of profit', 'D $10 + 50% of profit', 'E double after a win ($10/$20)', 'F 10% of equity']
rng = np.random.default_rng(2026)
for lab, hc in (('BACKTEST edge', 0.0), ('REALISTIC edge (about half)', 0.06)):
    for years in (1, 3):
        print(f"\n=== {lab}, {years} year(s), start $200, 10,000 paths ===")
        print(f"{'scheme':34s} {'median end':>10s} {'10% worst':>10s} {'10% best':>10s} {'P(end<$200)':>12s} {'P(fall to $50)':>15s} {'median worst drop':>18s}")
        for sc in SCHEMES:
            ends, ruin, dds = [], 0, []
            for _ in range(10000):
                eq = 200.0; peak = 200.0; dd = 0.0; lw = False; n = 0; dead = False
                while n < TPY * years and not dead:
                    for r in months[rng.integers(len(months))]:
                        risk = min(risk_for(sc, eq, 200.0, peak, lw), eq)             # never risk more than the account
                        eq += risk * (r - hc); lw = r > 0; n += 1
                        peak = max(peak, eq); dd = min(dd, eq - peak)
                        if eq <= 50: dead = True; break
                        if n >= TPY * years: break
                ends.append(eq); ruin += dead; dds.append(dd)
            e = np.array(ends)
            print(f"{sc:34s} {np.median(e):>10.0f} {np.percentile(e, 10):>10.0f} {np.percentile(e, 90):>10.0f} {(e < 200).mean():>12.0%} {ruin / 10000:>15.1%} {np.median(dds):>18.0f}")
