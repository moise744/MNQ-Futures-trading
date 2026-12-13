"""H_S: pre-registered improvement family (v22.437). Unsized per-contract P&L (avoid sizing artifact), all 194 raw signals
(minus warm-up), dev 2020-22 / val 2023-25. Entry signal and 2xATR initial stop untouched.
PREDICTORS (7, causal at signal close): vol_ratio (signal-day volume / trailing-20d mean), va_width (prior-day VAH-VAL / ATR),
clv (signal-day close location), ext200 (close vs 200d SMA), ret5 (prior 5d return), poc_dist ((prior POC - close)/ATR),
n_below (# of the prior 10 days closing below their own prior VAL). Rule: partial rho on causal_vol, dev&val same sign p<.10, Holm(7)<.10.
EXIT LEVERS (report all): hold 3/4/5/7/10 with the adopted arm/trail 1.0xATR; and POC-target (exit at prior POC when reached).
Exit rule: better total AND better/equal max DD in BOTH blocks vs adopted (hold5 trail)."""
import sys; sys.path.insert(0,'.')
from datetime import date
import numpy as np, pandas as pd
from scipy.stats import rankdata
from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
from scripts.hs_trailing_plus_continuous_sizing import build_trades_trail_plus_sizing
from scripts.hs_daytrading_family import daily_profile_full
from scripts.hs_fundamental_continuous_partial import boot_p, holm
import scripts.hs_daytrading_family as DF
minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
prof = build_corrected_ohlc_profile(minute)
full = daily_profile_full(minute)            # poc/vah/val per trading date
assert (full.date_only.to_numpy()==prof.date_only.to_numpy()).all()
prof = prof.copy(); prof["poc"]=full.poc.to_numpy(); prof["vah"]=full.vah.to_numpy()
# daily volume by same trading_date convention
m=minute.copy(); ny=m.index.tz_convert("America/New_York"); nd=np.array(ny.date,dtype=object)
wd=ny.to_series(index=m.index).dt.weekday.to_numpy()
adj=nd.copy()
for i in np.where(wd==6)[0]: adj[i]=(pd.Timestamp(nd[i])+pd.Timedelta(days=1)).date()
for i in range(len(adj)):
    if nd[i] in DF.HOLIDAY_MERGE_DATES: adj[i]=(pd.Timestamp(nd[i])+pd.Timedelta(days=1)).date()
m["td"]=adj; vol=m.groupby("td")["volume"].sum()
prof["volume"]=prof.date_only.map(vol).to_numpy(float)
eff,prof2=build_signals(prof); eff=eff.reset_index(drop=True)
print("signals",len(eff))
hi,lo,cl=prof["high"].to_numpy(),prof["low"].to_numpy(),prof["close"].to_numpy()
dates=prof.date_only.to_numpy(); n=len(prof)
def sim(bet,hold=5,poc_target=False,trail=True):
    i0=int(bet["row_idx"]); ec=float(bet["close"]); atr=float(bet["atr"]); stop=float(bet["stop_atr"])
    tgt=float(prof.poc.iloc[i0-0]) if False else float(prof.poc.iloc[i0-1])  # PRIOR day's POC (known at signal)
    peak=ec; armed=False
    for off in range(1,hold+1):
        i=i0+off
        if i>=n: return None
        if lo[i]<=stop: return stop,off
        if poc_target and hi[i]>=tgt>ec: return tgt,off
        peak=max(peak,hi[i])
        if trail:
            if not armed and peak-ec>=atr: armed=True
            if armed: stop=max(stop,ec,peak-atr)
    i=i0+hold
    return (cl[i],hold) if i<n else None
def trades(**kw):
    out=[]
    for _,b in eff.iterrows():
        r=sim(b,**kw)
        if r is None: continue
        out.append(dict(entry_date=pd.Timestamp(b["date_only"]),exit_date=pd.Timestamp(dates[int(b["row_idx"])+r[1]]),gross=(r[0]-float(b["close"]))*2.0,causal_vol=b["causal_vol"],row_idx=int(b["row_idx"]),ec=float(b["close"]),atr=float(b["atr"])))
    return pd.DataFrame(out)
base=trades()
chk=build_trades_trail_plus_sizing(eff,prof2,size_fn=None)
print("baseline reproduces builder:",len(base),len(chk),round(base.gross.sum(),2),round(chk.gross_usd.sum(),2))
# ---- predictors
i=base.row_idx.to_numpy()
vr=[]; 
volv=prof.volume.to_numpy(); 
base["vol_ratio"]=[volv[k]/np.nanmean(volv[k-20:k]) for k in i]
base["va_width"]=[(prof.vah.iloc[k-1]-prof.val.iloc[k-1])/a for k,a in zip(i,base.atr)]
base["clv"]=[(cl[k]-lo[k])/max(hi[k]-lo[k],1e-9) for k in i]
base["ext200"]=[cl[k]/np.mean(cl[max(0,k-200):k])-1 if k>=200 else np.nan for k in i]
base["ret5"]=[cl[k]/cl[k-5]-1 for k in i]
base["poc_dist"]=[(prof.poc.iloc[k-1]-cl[k])/a for k,a in zip(i,base.atr)]
below=(prof.close<prof.val.shift(1)).astype(float).to_numpy()
base["n_below"]=[below[k-10:k].sum() for k in i]
base=base.dropna().reset_index(drop=True)
dev_end=pd.Timestamp(DEV_END)
blocks={"dev":base[base.exit_date<=dev_end],"val":base[base.exit_date>dev_end],"pool":base}
feats=["vol_ratio","va_width","clv","ext200","ret5","poc_dist","n_below"]
res={}
for f in feats:
    row={}
    for b,s in blocks.items():
        x,y,z=s[f].to_numpy(float),s.gross.to_numpy(float),s.causal_vol.to_numpy(float)
        row[b]=boot_p(x,y,z)
    res[f]=row
ad=holm([res[f]["pool"][1] for f in feats])
print(f"\nPREDICTORS n={len(base)} (dev {len(blocks['dev'])}, val {len(blocks['val'])}) partial rho on causal_vol")
for f,a in zip(feats,ad):
    r=res[f]; ok=(r["dev"][0]*r["val"][0]>0 and r["dev"][1]<.1 and r["val"][1]<.1 and a<.1)
    print(f"{f:9s} rho {r['dev'][0]:+.2f}/{r['val'][0]:+.2f}/{r['pool'][0]:+.2f} p {r['dev'][1]:.3f}/{r['val'][1]:.3f}/{r['pool'][1]:.3f} holm {a:.3f}"+("  <-- PASSES" if ok else ""))
# ---- exit levers
def stat(t):
    t=t.sort_values("exit_date"); e=t.gross.cumsum(); dd=(e-e.cummax()).min()
    mo=t.groupby(t.exit_date.dt.to_period("M")).gross.sum()
    return dict(n=len(t),total=t.gross.sum(),mean=t.gross.mean(),win=(t.gross>0).mean(),dd=dd,worst=t.gross.min(),lm=int((mo<0).sum()),nm=len(mo))
print(f"\nEXIT LEVERS (unsized, per contract $)")
print(f"{'design':16s} {'blk':5s} {'n':>4s} {'total':>8s} {'mean':>7s} {'win%':>5s} {'maxDD':>8s} {'worst':>7s} {'loseMo':>7s}")
D={}
for name,kw in [("hold5 (adopted)",{}),("hold3",dict(hold=3)),("hold4",dict(hold=4)),("hold7",dict(hold=7)),("hold10",dict(hold=10)),("POC target h5",dict(poc_target=True)),("no trail h5",dict(trail=False))]:
    t=trades(**kw); D[name]={}
    for b in ("dev","val","pool"):
        s=t[t.exit_date<=dev_end] if b=="dev" else (t[t.exit_date>dev_end] if b=="val" else t)
        D[name][b]=stat(s); x=D[name][b]
        print(f"{name:16s} {b:5s} {x['n']:4d} {x['total']:8.0f} {x['mean']:7.1f} {100*x['win']:5.1f} {x['dd']:8.0f} {x['worst']:7.0f} {x['lm']:3d}/{x['nm']:<3d}")
print("\nvs adopted hold5: better total AND >= DD in BOTH blocks?")
for k in D:
    if k.startswith("hold5"): continue
    ok=all(D[k][b]["total"]>D["hold5 (adopted)"][b]["total"] and D[k][b]["dd"]>=D["hold5 (adopted)"][b]["dd"] for b in ("dev","val"))
    print(f"  {k:16s} {'PASS' if ok else 'fail'}")
