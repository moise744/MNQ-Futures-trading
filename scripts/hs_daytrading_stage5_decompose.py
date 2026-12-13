"""Stage 5 (owner: "continue, think deeper"): WHAT is the H_S next-session day-trade effect (D2A, +16pt)?  Is it the
value-area structure, or generic 'weak close' reversion (the v22.407 LOW-CLV lead)?  Pre-registered, fixed rules, no fitting:
  (a) 2x2: below prior VAL (close<prior VAL) x LOW-CLV (day close in bottom third of its own range, CLV<=0.333)
  (b) dose-response inside D2A: depth = (prior VAL - close)/ATR14 in fixed bins <0.25, 0.25-0.75, >0.75
  (c) day-return context: close-to-close change of the breakdown day, down-day vs not, inside D2A
Target = next RTH session 10:00->close, long, per-contract points.  Descriptive + block-bootstrap; nothing is adopted from this."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_daytrading_family import rth_days
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_combined_design_audit import build_signals, DEV_END
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
ref = build_corrected_ohlc_profile(minute)
_, prof = build_signals(ref)
days = rth_days(minute); rd = sorted(days)
dev_end = pd.Timestamp(DEV_END).date()
prof = prof.copy()
prof["prior_val"] = prof["val"].shift(1); prof["prior_close"] = prof["close"].shift(1)
rows = []
for r in prof.itertuples():
    d = next((x for x in rd if x > r.date_only), None)
    if d is None or pd.isna(r.prior_val) or pd.isna(r.atr): continue
    g = days[d]; rng = r.high - r.low
    rows.append(dict(date=d, below=bool(r.close < r.prior_val), clv=(r.close - r.low) / rng if rng > 0 else np.nan,
                     depth=(r.prior_val - r.close) / r.atr, dayret=r.close - r.prior_close,
                     d2=float(g.close.iloc[-1]) - float(g.close.iloc[29])))
df = pd.DataFrame(rows).dropna().drop_duplicates("date").sort_values("date")
df["lowclv"] = df.clv <= 1 / 3

def show(name, s):
    out = []
    for blk, s2 in [("dev", s[s.date <= dev_end]), ("val", s[s.date > dev_end]), ("pool", s)]:
        v = s2.d2.to_list()
        if len(v) < 8: out.append(f"{blk}: n={len(v)}"); continue
        out.append(f"{blk}: n={len(v)} {np.mean(v):+.1f} (p={block_bootstrap_mean(v,5).p_value:.2f})")
    print(f"{name:34s} " + " | ".join(out))

print("(a) 2x2 below-VAL x LOW-CLV")
show("below VAL & LOW-CLV", df[df.below & df.lowclv]); show("below VAL & not LOW-CLV", df[df.below & ~df.lowclv])
show("above VAL & LOW-CLV", df[~df.below & df.lowclv]); show("above VAL & not LOW-CLV (neither)", df[~df.below & ~df.lowclv])
print("share of below-VAL days that are LOW-CLV: %.0f%%" % (100 * df[df.below].lowclv.mean()))
print("\n(b) dose-response inside D2A (depth below prior VAL in ATR)")
b = df[df.below]
show("depth <0.25 ATR", b[b.depth < .25]); show("depth 0.25-0.75 ATR", b[(b.depth >= .25) & (b.depth <= .75)]); show("depth >0.75 ATR", b[b.depth > .75])
print("\n(c) day-return context inside D2A")
show("breakdown day was DOWN close-to-close", b[b.dayret < 0]); show("breakdown day was UP close-to-close", b[b.dayret >= 0])

# ---- robustness of the exploratory cell (post-hoc: chosen after seeing (a); NOT adoptable without a fresh frozen test) ----
print("\n(d) EXPLORATORY cell 'below VAL & NOT LOW-CLV': year-by-year, and CLV-threshold sensitivity")
cell = df[df.below & ~df.lowclv]
print("  years: " + "  ".join(f"{y}:{g.d2.mean():+.1f}({len(g)})" for y, g in cell.groupby(cell.date.map(lambda x: x.year))))
for th in (0.25, 0.333, 0.5):
    s = df[df.below & (df.clv > th)]
    show(f"  below VAL & CLV>{th}", s)
print("\n(e) Same split on the 5-day H_S trades (trailing-stop, per-contract, unsized) -- overlapping days, NOT independent")
from scripts.hs_trailing_plus_continuous_sizing import build_trades_trail_plus_sizing
eff, prof2 = build_signals(ref); eff = eff.reset_index(drop=True)
tr = build_trades_trail_plus_sizing(eff, prof2, size_fn=None)
tr["entry_date"] = pd.to_datetime(tr["entry_date"]).dt.date
clv = {r.date_only: ((r.close - r.low) / (r.high - r.low) if r.high > r.low else np.nan) for r in prof2.itertuples()}
tr["clv"] = tr.entry_date.map(clv)
for nm, s in [("5d trades CLV>1/3", tr[tr.clv > 1/3]), ("5d trades CLV<=1/3", tr[tr.clv <= 1/3])]:
    for blk, s2 in [("dev", s[s.entry_date <= dev_end]), ("val", s[s.entry_date > dev_end])]:
        print(f"  {nm:20s} {blk}: n={len(s2)} mean ${s2.gross_usd.mean():+.0f}  win {100*(s2.gross_usd>0).mean():.0f}%")
