"""MBO Microstructure Track, Hypothesis Family #1: order-flow pressure ->
expected price response -> actual price response (failed-response /
absorption).

Owner directive (2026-09-24, "New Research Direction: MNQ Information &
Microstructure Edge Discovery"): the central, explicitly-flagged hypothesis
is that the RELATIONSHIP between aggressive order flow and the resulting
price move carries more information than aggressive volume alone --
extremely aggressive flow that fails to move price as much as similar flow
usually does (absorption) may predict something different from flow that
produces a normal/strong response (confirmation).

Data: real MBO trade-tape (Databento GLBX.MDP3), front-month instrument_id
per day (highest same-day TRADE volume, RESEARCH_RULES.md Part I §18's own
contract-roll-construction discipline). Aggressor-side convention verified
in engine/features/order_flow.py's own docstring and
reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md: a TRADE record's own `side`
field names the RESTING side that was hit, so the aggressor is the
OPPOSITE side. side=='A' (ask lifted) -> aggressive BUY (+size);
side=='B' (bid hit) -> aggressive SELL (-size).

Disclosed data-scope limitation, standing since v20.7/v21.2 (RESEARCH_RULES.md
Part I §3): the MBO corpus covers only 2020 (314 days) and Jan-May 2026
(129 days) -- 2021-2025 entirely missing. This is genuinely NOT a two-gate
test; both periods are reported side by side, on their own terms, neither
treated as "validation" of the other. Labeled OHLC+MBO throughout.

Construction (RTH-only, 09:30-16:00 ET):
  - 5-minute non-overlapping bins.
  - signed_flow = sum of aggressor-signed trade sizes in the bin (real MBO).
  - bvc_signed_flow = the BVC (Bulk Volume Classification) proxy already
    used extensively elsewhere in this program (v22.160/224/etc): total
    bin volume split by Phi(delta_price / sigma), sigma = trailing
    50-bar rolling std of 1-min close changes -- the OHLC+volume-only
    substitute for real order flow, computed from the SAME trade tape's
    own price/volume columns only (no side field used), so the
    incremental-value comparison is genuinely apples-to-apples on the
    same underlying trades.
  - bar_return = last trade price of bin minus last trade price of the
    PRIOR bin (a genuine, non-overlapping 5-min bar return).
  - Within each period's own pooled population, top-decile |signed_flow|
    events (real-MBO extreme-flow population) are split into WEAK/MID/
    STRONG response terciles by |bar_return| computed WITHIN that same
    extreme-flow subset (not the whole day) -- isolating "response
    strength given similarly extreme flow," the direct operationalization
    of "expected vs actual response" the owner's directive names.
  - WEAK-response (absorption candidate): REVERSAL hypothesis (flow
    failed to move price, liquidity defended -- the flow's own direction
    is the losing side going forward).
  - STRONG-response (confirmation candidate): CONTINUATION hypothesis
    (flow succeeded in moving price -- genuine information, momentum
    continues).
  Both tested with equal seriousness; forward return at 5/15/30-minute
  horizons from the triggering bin's own end, signed onto signed_flow's
  own direction (positive = "flow's own direction continues").

Incremental-value test (owner's own explicit requirement): the identical
construction is run TWICE per period -- once keyed on real-MBO
signed_flow (extreme-flow selection AND response classification both use
the real aggressor-signed flow), once keyed on the BVC proxy
(bvc_signed_flow) instead, holding everything else (bins, horizons,
tercile logic) identical. If real MBO shows no cleaner a signal than the
already-owned OHLC+volume BVC proxy, real order-flow data adds nothing
incremental for this specific hypothesis on this specific data.
"""
import sys, os, time
sys.path.insert(0, ".")
import numpy as np
import pandas as pd
import databento as db
from scipy.stats import norm

from engine.features.significance import block_bootstrap_mean

ET = "America/New_York"
BIN = "5min"
HORIZONS = {"5m": 1, "15m": 3, "30m": 6}  # in units of 5-min bins


def load_day_trades(path: str) -> pd.DataFrame | None:
    store = db.DBNStore.from_file(path)
    df = store.to_df()
    trades = df[df.action == "T"].copy()
    if trades.empty:
        return None
    # front-month resolution: highest same-day trade volume
    vol = trades.groupby("instrument_id")["size"].sum().sort_values(ascending=False)
    front = vol.index[0]
    trades = trades[trades.instrument_id == front].copy()
    trades = trades.reset_index()  # ts_recv becomes a column; ts_event already a column
    trades["ts_event"] = pd.to_datetime(trades["ts_event"], utc=True).dt.tz_convert(ET)
    trades = trades.set_index("ts_event").sort_index()
    trades = trades.between_time("09:30", "16:00")
    if len(trades) < 200:
        return None
    # aggressor sign: side=='A' (ask lifted) -> aggressive BUY (+); side=='B' -> aggressive SELL (-)
    sign = np.where(trades.side == "A", 1, np.where(trades.side == "B", -1, 0))
    trades["signed_size"] = sign * trades["size"].astype(float)
    trades["symbol"] = str(front)
    return trades


def build_bins(trades: pd.DataFrame) -> pd.DataFrame:
    g = trades.groupby(pd.Grouper(freq=BIN))
    out = pd.DataFrame({
        "close": g["price"].last(),
        "n_trades": g["price"].count(),
        "total_vol": g["size"].sum(),
        "signed_flow": g["signed_size"].sum(),
    }).dropna(subset=["close"])
    out["bar_return"] = out["close"].diff()
    # BVC proxy: bin-level signed volume via Phi(delta_price/sigma) on the bin's own close-to-close change
    ret = out["close"].diff()
    sigma = ret.rolling(50, min_periods=20).std()
    buy_frac = pd.Series(norm.cdf(ret / sigma.replace(0, np.nan)), index=ret.index)
    buy_frac = buy_frac.fillna(0.5)
    out["bvc_signed_flow"] = (2 * buy_frac - 1) * out["total_vol"]
    return out.dropna(subset=["bar_return"])


def run_family(bins: pd.DataFrame, flow_col: str) -> pd.DataFrame:
    flow = bins[flow_col]
    thr = flow.abs().quantile(0.90)
    extreme = bins[flow.abs() >= thr].copy()
    if len(extreme) < 30:
        return pd.DataFrame()
    resp = extreme["bar_return"].abs()
    lo, hi = resp.quantile(1/3), resp.quantile(2/3)
    extreme["response_bucket"] = np.select(
        [resp <= lo, resp >= hi], ["WEAK", "STRONG"], default="MID"
    )
    n = len(bins)
    idx_of = {ts: i for i, ts in enumerate(bins.index)}
    rows = []
    for ts, row in extreme.iterrows():
        i = idx_of.get(ts)
        if i is None:
            continue
        direction = np.sign(row[flow_col])
        if direction == 0:
            continue
        for label, h in HORIZONS.items():
            j = i + h
            if j >= n:
                continue
            fwd = bins["close"].iloc[j] - row["close"]
            rows.append({
                "bucket": row["response_bucket"], "horizon": label,
                "signed_fwd": direction * fwd,
            })
    return pd.DataFrame(rows)


def analyze(rows: pd.DataFrame, period_label: str, flow_label: str):
    out = []
    for bucket in ["WEAK", "STRONG"]:
        for h in HORIZONS:
            sub = rows[(rows.bucket == bucket) & (rows.horizon == h)]["signed_fwd"].dropna().values
            if len(sub) < 8:
                out.append((period_label, flow_label, bucket, h, len(sub), np.nan, np.nan))
                continue
            res = block_bootstrap_mean(sub, 5)
            out.append((period_label, flow_label, bucket, h, len(sub), np.mean(sub), res.p_value))
    return out


def main():
    import re
    files = sorted(os.listdir("data/mbo"))
    dates = []
    for f in files:
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f)
        if m:
            dates.append(m.group(1))
    period_2020 = sorted([d for d in dates if d.startswith("2020")])
    period_2026 = sorted([d for d in dates if d.startswith("2026")])
    # sample spread through each period to keep runtime tractable
    sample_2020 = period_2020[::8][:40]
    sample_2026 = period_2026[::3][:40]
    print(f"2020 sample: {len(sample_2020)} days, 2026 sample: {len(sample_2026)} days", flush=True)

    all_results = {}
    for period_label, sample in [("2020", sample_2020), ("2026", sample_2026)]:
        all_bins = []
        t0 = time.time()
        for i, d in enumerate(sample):
            path = f"data/mbo/glbx-mdp3-mnq-mbo-{d}.dbn.zst"
            if not os.path.exists(path):
                continue
            try:
                trades = load_day_trades(path)
            except Exception as e:
                print(f"  {d} SKIP ({e})", flush=True)
                continue
            if trades is None:
                continue
            bins = build_bins(trades)
            bins["date"] = d
            all_bins.append(bins)
            if (i + 1) % 10 == 0:
                print(f"  [{period_label}] {i+1}/{len(sample)} days loaded, {time.time()-t0:.0f}s elapsed", flush=True)
        pooled = pd.concat(all_bins) if all_bins else pd.DataFrame()
        print(f"[{period_label}] pooled bins: {len(pooled)}", flush=True)
        pooled.to_parquet(f"reports/_mbo_cache/absorption_bins_{period_label}.parquet")
        for flow_col, flow_label in [("signed_flow", "REAL_MBO"), ("bvc_signed_flow", "BVC_PROXY")]:
            rows = run_family(pooled, flow_col)
            res = analyze(rows, period_label, flow_label)
            all_results[(period_label, flow_label)] = res
            for r in res:
                print(r, flush=True)

    print("\n=== SUMMARY TABLE ===")
    print(f"{'period':<6} {'flow':<10} {'bucket':<7} {'horizon':<8} {'n':>6} {'mean':>10} {'p':>8}")
    for key, res in all_results.items():
        for r in res:
            print(f"{r[0]:<6} {r[1]:<10} {r[2]:<7} {r[3]:<8} {r[4]:>6} {r[5]:>10.4f} {r[6]:>8.4f}" if not np.isnan(r[6]) else f"{r[0]:<6} {r[1]:<10} {r[2]:<7} {r[3]:<8} {r[4]:>6} n/a")


if __name__ == "__main__":
    main()
