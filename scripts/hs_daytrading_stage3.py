"""Stage 3: power + confound checks for the H_S next-session day trade (owner: "check all angles").
Pre-registered extension (family now 10): 
  D2A  = every breakdown day (close < prior VAL, NO MIN_GAP thinning) -> long 10:00 next RTH session, exit close.
  D2AS = D2A with the frozen extreme-vol skip (causal_vol >= 227.2644).
Confound: MNQ drifted up 2020-25, so compare against (i) ALL sessions and (ii) sessions after NON-breakdown days,
same 10:00->close window, block-bootstrap difference.  Skip rule needs causal_vol only (known at the prior close)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, block_bootstrap_difference
from scripts.hs_daytrading_family import rth_days, holm, COST_PTS, POINT
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
from engine.live_hs_hybrid import FROZEN_EXTREME_THRESHOLD as THR

minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
ref = build_corrected_ohlc_profile(minute)
eff, prof = build_signals(ref)
days = rth_days(minute); rd = sorted(days)
nxt = {rd[i]: rd[i + 1] for i in range(len(rd) - 1)}
dev_end = pd.Timestamp(DEV_END).date()
prof = prof.copy(); prof["date_only"] = prof["date_only"]
rows = []
for r in prof.itertuples():
    cands = [x for x in [nxt.get(r.date_only)] if x is not None]
    # next RTH session strictly after this trading day
    d = next((x for x in rd if x > r.date_only), None)
    if d is None: continue
    g = days[d]
    rows.append(dict(sig_date=r.date_only, date=d, bd=bool(r.breakout_down) if not pd.isna(r.breakout_down) else False,
                     cv=r.causal_vol, d2=float(g["close"].iloc[-1]) - float(g["close"].iloc[29])))
df = pd.DataFrame(rows).dropna(subset=["cv"]).drop_duplicates("date").sort_values("date").reset_index(drop=True)
df["skip"] = df.cv >= THR
sets = {"ALL_SESSIONS": df, "AFTER_NON_BREAKDOWN": df[~df.bd], "D2A": df[df.bd], "D2AS": df[df.bd & ~df.skip], "D2A_SKIPPED_OUT": df[df.bd & df.skip]}
print(f"{'set':22s} {'blk':4s} {'n':>5s} {'mean':>8s} {'win%':>6s} {'p':>6s}")
for k, s in sets.items():
    for blk, s2 in [("dev", s[s.date <= dev_end]), ("val", s[s.date > dev_end]), ("pool", s)]:
        v = s2.d2.to_list(); b = block_bootstrap_mean(v, 5)
        print(f"{k:22s} {blk:4s} {len(v):5d} {np.mean(v):+8.2f} {100*np.mean(np.array(v)>0):5.1f}% {b.p_value:6.3f}")
print("\nD2AS minus AFTER_NON_BREAKDOWN (same window; excess over market drift), difference test:")
a, b_ = sets["D2AS"], sets["AFTER_NON_BREAKDOWN"]
for blk, sa, sb in [("dev", a[a.date <= dev_end], b_[b_.date <= dev_end]), ("val", a[a.date > dev_end], b_[b_.date > dev_end]), ("pool", a, b_)]:
    r = block_bootstrap_difference(sa.d2.to_list(), sb.d2.to_list(), 5, 5)
    print(f"  {blk:4s} diff={r.point_estimate:+.2f}pts p={r.p_value:.3f}  (n={len(sa)} vs {len(sb)})")
print("\nD2AS year-by-year mean pts (n) vs after-non-breakdown:")
for y in sorted(set(df.date.map(lambda x: x.year))):
    x1 = a[a.date.map(lambda z: z.year) == y].d2; x0 = b_[b_.date.map(lambda z: z.year) == y].d2
    print(f"  {y}: D2AS {x1.mean():+.1f}({len(x1)})   baseline {x0.mean():+.1f}({len(x0)})")
