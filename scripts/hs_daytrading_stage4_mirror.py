"""Stage 4 (pre-registered, family -> 11): the UPSIDE MIRROR of the H_S day trade.  Every day that closes ABOVE the prior day's
value-area HIGH (VAH) -> SHORT at 10:00 next RTH session, exit close.  Baseline drift is positive, so a short must beat drift.
Also the neutral case: close INSIDE prior value -> long 10:00->close (context).  Descriptive + block-bootstrap, both blocks."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_daytrading_family import daily_profile_full, rth_days
from scripts.hs_combined_design_audit import DEV_END
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
p = daily_profile_full(minute); days = rth_days(minute); rd = sorted(days)
dev_end = pd.Timestamp(DEV_END).date()
rows = []
for i in range(1, len(p)):
    r, pr = p.iloc[i], p.iloc[i - 1]
    d = next((x for x in rd if x > r.date_only), None)
    if d is None: continue
    g = days[d]; rows.append(dict(date=d, cls=("above" if r.close > pr.vah else "below" if r.close < pr.val else "inside"), d2=float(g.close.iloc[-1]) - float(g.close.iloc[29])))
df = pd.DataFrame(rows).drop_duplicates("date")
for cls, sign, nm in [("above", -1, "SHORT after close>prior VAH"), ("inside", +1, "LONG after close inside value"), ("below", +1, "LONG after close<prior VAL (=D2A)")]:
    s = df[df.cls == cls]
    for blk, s2 in [("dev", s[s.date <= dev_end]), ("val", s[s.date > dev_end]), ("pool", s)]:
        v = (sign * s2.d2).to_list(); b = block_bootstrap_mean(v, 5)
        print(f"{nm:36s} {blk:4s} n={len(v):4d} mean={np.mean(v):+7.2f} win={100*np.mean(np.array(v)>0):5.1f}% p={b.p_value:.3f}")
