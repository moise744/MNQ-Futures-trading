"""CAA1 under the owner's small-fixed-risk rule (FX v4 §15 transplanted to MNQ), descriptive engineering; CAA1 signal frozen.
Stops S pts with target 2S on the 90-minute post-signal paths (reports/_intraday_cache/caa1_paths.pkl); time stop 15 or 60 bars;
cost 1.5 pt round trip; stop assumed first if a bar touches both. Placebo: same signals with random direction (1,000 draws)."""
import pickle
import numpy as np, pandas as pd
P = pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb'))
COST = 1.5; rng = np.random.default_rng(21)
def bracket(p, d, S, T, maxbar):
    e = p['entry']; stop = e - d * S; tgt = e + d * T
    for i in range(min(maxbar, len(p['hi']))):
        hi, lo = p['hi'][i], p['lo'][i]
        if (d > 0 and lo <= stop) or (d < 0 and hi >= stop): return -S - COST
        if (d > 0 and hi >= tgt) or (d < 0 and lo <= tgt): return T - COST
    return d * (p['cl'][min(maxbar, len(p['cl'])) - 1] - e) - COST
def frozen(p, d): return d * (p['cl'][14] - p['entry']) - COST                       # 15-minute exit, no stop
print(f"{len(P)} CAA1 signals 2020-2025 (fills assumed at the signal price; limit-fill effects ignored -- disclosed)")
base = np.array([frozen(p, p['d']) for p in P]); flip = np.array([frozen(p, -p['d']) for p in P])
sims = [np.where(rng.random(len(P)) < .5, base, flip).mean() for _ in range(1000)]
print(f"FROZEN CAA1 (15 min, no stop): {base.mean():+.2f} pts = ${base.mean() * 2:+.2f}/trade at 1 micro | random 95th pct {np.percentile(sims, 95):+.2f} | worst trade ${base.min() * 2:.0f}")
print('stop pts | $ risk @1 micro | time stop | win% | targets | mean net pts | $/trade | $ per $4 risked | vs random 95th')
for S in (2, 5, 10, 20, 30, 40):
    for mb in (15, 60):
        s = np.array([bracket(p, p['d'], S, 2 * S, mb) for p in P]); f = np.array([bracket(p, -p['d'], S, 2 * S, mb) for p in P])
        sm = [np.where(rng.random(len(P)) < .5, s, f).mean() for _ in range(1000)]; q = np.percentile(sm, 95)
        print(f"{S:8d} | ${S * 2:13.0f} | {mb:6d} min | {(s > 0).mean():4.0%} | {(s >= 2 * S - COST - 1e-9).mean():7.0%} | {s.mean():+12.2f} | ${s.mean() * 2:+6.2f} | ${s.mean() * 2 / (S * 2) * 4:+.2f} | {q:+.2f} {'BEATS' if s.mean() > q else 'no'}")
