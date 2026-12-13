"""Stage 2 of the H_S day-trading study (owner: "check all angles"). Motivated by stage 1 (hs_daytrading_family.py):
H_S next-session day trades were positive in 5/6 years but strongly NEGATIVE in 2022 -- the same regime failure the
5-day design already handles with its frozen extreme-vol skip.  PRE-REGISTERED extension (2 more tests, family = 8):
  D1S / D2S = D1 / D2 with the SAME frozen extreme-vol skip as the adopted hybrid (causal_vol >= 227.2644 -> skip).
Descriptive only (no selection): intraday path (mean cumulative pts from the 10:00 entry at 11:00...15:00/close),
MAE/MFE percentiles.  Adoption rule as stage 1 (both blocks p<0.10 same sign, Holm(8) pooled<0.10, net-of-cost>0 both blocks)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_daytrading_family import daily_profile_full, rth_days, holm, COST_PTS, POINT
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
from engine.live_hs_hybrid import FROZEN_EXTREME_THRESHOLD as THR

def main():
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    ref = build_corrected_ohlc_profile(minute)
    eff, _ = build_signals(ref)
    days = rth_days(minute); rd = sorted(days)
    dev_end = pd.Timestamp(DEV_END).date()
    rows = []
    for _, s in eff.iterrows():
        cand = [x for x in rd if x > s["date_only"]]
        if not cand: continue
        d = cand[0]; g = days[d]
        o, c = float(g["open"].iloc[0]), float(g["close"].iloc[-1])
        e2 = float(g["close"].iloc[29])
        path = {h: float(g["close"].iloc[m]) - e2 for h, m in [("11:00", 89), ("12:00", 149), ("13:00", 209), ("14:00", 269), ("15:00", 329)]}
        lo = float(g["low"].iloc[30:].min()); hi = float(g["high"].iloc[30:].max())
        rows.append(dict(date=d, cv=float(s["causal_vol"]), d1=c - o, d2=c - e2, mae=e2 - lo, mfe=hi - e2, **{"p" + k: v for k, v in path.items()}))
    df = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    df["skip"] = df["cv"] >= THR
    print(f"signals->sessions n={len(df)}; skipped by frozen extreme-vol rule: {int(df.skip.sum())}; threshold {THR:.2f}")
    tests = {"D1": ("d1", df), "D2": ("d2", df), "D1S": ("d1", df[~df.skip]), "D2S": ("d2", df[~df.skip])}
    # add stage-1 tests to family for Holm count (their pooled p from stage 1)
    stage1_p = {"D3": 0.676, "D4L": 0.529, "D4S": 0.681, "D5": 0.108}
    res = {}
    for k, (col, sub) in tests.items():
        r = {}
        for blk, s2 in [("dev", sub[sub.date <= dev_end]), ("val", sub[sub.date > dev_end]), ("pool", sub)]:
            v = s2[col].to_list()
            b = block_bootstrap_mean(v, 3)
            r[blk] = (len(v), float(np.mean(v)), float(np.mean(np.array(v) > 0)), b.p_value)
        res[k] = r
    allp = [res[k]["pool"][3] for k in res] + list(stage1_p.values())
    adj = dict(zip(list(res) + list(stage1_p), holm(allp)))
    for k, r in res.items():
        for blk in ("dev", "val", "pool"):
            n, m, w, p = r[blk]
            print(f"{k:4s} {blk:4s} n={n:4d} mean={m:+7.2f}pts win={100*w:5.1f}% p={p:.3f} net$/trade={(m-COST_PTS)*POINT:+7.1f}")
        ok = (r["dev"][1] > COST_PTS and r["val"][1] > COST_PTS and r["dev"][3] < .1 and r["val"][3] < .1 and adj[k] < .1)
        print(f"     Holm(8) pooled={adj[k]:.3f}" + ("  <-- PASSES" if ok else ""))
    sub = df[~df.skip]
    print("\nYear-by-year D2S (skip applied) mean pts (n): " + "  ".join(f"{y}:{g.d2.mean():+.1f}({len(g)})" for y, g in sub.groupby(sub.date.map(lambda x: x.year))))
    print("Year-by-year D2  (no skip)      mean pts (n): " + "  ".join(f"{y}:{g.d2.mean():+.1f}({len(g)})" for y, g in df.groupby(df.date.map(lambda x: x.year))))
    print("\nDescriptive intraday path (10:00 entry, all signals / skip-applied): mean cumulative pts")
    for nm, d_ in [("all", df), ("skip-applied", sub)]:
        print(f"  {nm:13s} " + "  ".join(f"{h}:{d_['p'+h].mean():+.1f}" for h in ["11:00", "12:00", "13:00", "14:00", "15:00"]) + f"  close:{d_.d2.mean():+.1f}")
    print("\nMAE/MFE from 10:00 entry (pts) percentiles [50,75,90,max] (skip-applied):")
    for c in ("mae", "mfe"):
        q = np.percentile(sub[c], [50, 75, 90, 100]); print(f"  {c}: " + "  ".join(f"{x:.0f}" for x in q))
    print("\nIf a fixed intraday stop existed, share of trades whose MAE exceeds X pts (skip-applied): " + "  ".join(f"{x}:{(sub.mae>x).mean()*100:.0f}%" for x in (50, 100, 150, 200, 300)))
    df.to_csv("reports/hs_daytrading_stage2_events.csv", index=False)

main()
