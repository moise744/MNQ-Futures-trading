"""Technical & Microstructure Edge Discovery Program -- the first MBO-
based screen since RESEARCH_RULES.md v20.0 reopened order-book/order-flow data
(Part I Sec 3). Establishes the RAW BASELINE (Part II Sec II.2's own
explicit requirement: "the raw edge must be tested and shown credible
before any entry-mechanism research begins... establish a baseline
first") for intraday order-flow imbalance predicting short-horizon
forward returns -- before any combination with OHLC-derived structure
(support/resistance, breakouts, swing points) is attempted.

Reuses established, already-debugged extraction infrastructure directly
from the archived program rather than rebuilding it (Part II Sec II.8):
`extract_trade_tape_with_side` and `dominant_outright_instrument` from
`scripts/mbo_order_flow_imbalance_evidence_gathering.py`, including that
script's own hard-won, empirically-verified aggressor-side convention
(Databento MBO TRADE `side` is the RESTING order's side -- side=BID means
an aggressive SELL hit the bid; side=ASK means an aggressive BUY lifted
the ask -- the exact opposite of the naive reading, caught and fixed in
that script's own prior session after an initial wrong-signed result).

**Genuinely new to this construction**: the old script computed OFI at
DAILY granularity (one imbalance value per day, predicting next-day
return) -- appropriate for that program's own different objective. This
program's own core question (Part I Sec 1) is about INTRADAY, short-
horizon (1-60 minute) directional signals, so this screen computes OFI
at 1-MINUTE granularity, rolled into a short trailing window, tested
against 5/10/15-minute forward returns -- matching this session's own
established horizon convention throughout its OHLC-only phase.

**A critical, disclosed data-coverage limitation, verified before this
script was designed (RESEARCH_RULES.md Part V)**: the MBO corpus
(`data/mbo/`) covers only 2020 (314 daily files, essentially the full
year) and January-May 2026 (129 files) -- a five-year gap with ZERO
coverage 2021-2025. This makes a standard, matched-scale dev/validation
split (as used throughout this session's own OHLC work) impossible here.
This screen instead treats 2020 as the primary Discovery block and the
2026 partial year as a genuinely separate, later check -- NOT a matched
two-block split, and both results are reported in full regardless of
agreement. **An additional, specific caution**: 2020 was independently,
repeatedly implicated this session as a possibly-unusual regime (COVID
crash/recovery) behind several since-downgraded or contradicted findings
in the OHLC-only cycle -- any result found here on 2020 data alone
deserves the same skepticism already applied to those findings, not
elevated confidence merely because it now involves richer data.

Mechanism, named loser (Part II Sec II.6): aggressive buy/sell order flow
directly measures which side is paying to cross the spread right now --
a more direct signal of urgent, potentially informed participation than
any price-derived proxy. Late/uninformed participants trading against an
already-imbalanced tape are the structurally slow counterparty. Tested
for both continuation (imbalance predicts same-direction forward moves)
and reversal (imbalance predicts a reversion, e.g. if the imbalance
itself reflects exhausted, forced flow), neither assumed in advance.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Explicitly labeled
OHLC+MBO per Part I Sec 3's own labeling discipline.
"""
from __future__ import annotations

import sys
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.mbo_order_flow_imbalance_evidence_gathering import (
    dominant_outright_instrument,
    extract_trade_tape_with_side,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
RTH_START, RTH_END = "09:30", "16:00"
IMBALANCE_WINDOW_MIN = 5   # trailing rolling window for the OFI feature itself
FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30


def per_minute_buy_sell_volume(path: Path) -> pd.DataFrame:
    """(minute_bucket, buy_vol, sell_vol, close) for one day's dominant outright MNQ instrument.
    Reuses the exact, empirically-verified extraction and side convention from the archived
    program's own script -- side=="BID" is an aggressive sell hitting the bid (sell_vol),
    side=="ASK" is an aggressive buy lifting the ask (buy_vol); see that script's own docstring
    for the traced verification. Also captures the last traded price per minute (`close`) --
    added after discovering the separate MNQ OHLCV corpus (`data/ohlcv-1m/`) does not extend into
    2026 even though this MBO corpus does; the 2026 block's own forward-return targets are
    reconstructed directly from these MBO trade prices instead of the (unavailable) OHLCV corpus."""
    instrument_id = dominant_outright_instrument(path)
    trades = extract_trade_tape_with_side(path, instrument_id)
    if not trades:
        return pd.DataFrame(columns=["minute", "buy_vol", "sell_vol", "close"])
    df = pd.DataFrame(trades, columns=["ts_event", "price", "size", "side"])
    df["ts"] = pd.to_datetime(df["ts_event"], unit="ns", utc=True).dt.tz_convert("America/New_York")
    df["minute"] = df["ts"].dt.floor("min")
    df["buy_vol"] = np.where(df["side"] == "ASK", df["size"], 0)
    df["sell_vol"] = np.where(df["side"] == "BID", df["size"], 0)
    grouped = df.groupby("minute", as_index=False).agg(
        buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"), close=("price", "last")
    )
    return grouped


CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"


def process_year_range(label: str, glob_pattern: str, cache_name: str) -> pd.DataFrame:
    """Checkpointed, resumable, unbuffered-progress version -- rebuilt after a first attempt lost
    ~90 minutes of work to output buffering on an unmonitored, unrecoverable run. Each day's own
    per-minute flow is appended to a per-year Parquet cache immediately after processing (not held
    in memory only), and already-cached days are skipped on a subsequent run, so interrupting this
    (deliberately or not) never loses completed work again."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / f"{cache_name}.parquet"
    done_days: set[str] = set()
    cached_frames = []
    if cache_path.exists():
        existing = pd.read_parquet(cache_path)
        cached_frames.append(existing)
        done_days = set(existing["source_day"].unique())
        print(f"  {label}: resuming, {len(done_days)} days already cached", flush=True)

    files = sorted(DATA_DIR.glob(glob_pattern))
    todo = [f for f in files if f.stem not in done_days]
    print(f"  {label}: {len(files)} files total, {len(todo)} remaining to process", flush=True)

    t0 = time.time()
    for i, f in enumerate(todo):
        try:
            day_df = per_minute_buy_sell_volume(f)
            day_df["source_day"] = f.stem
            cached_frames.append(day_df)
            # Checkpoint to disk every 5 days -- bounded data loss on any interruption, not all-or-nothing.
            if (i + 1) % 5 == 0 or (i + 1) == len(todo):
                pd.concat(cached_frames, ignore_index=True).to_parquet(cache_path)
        except Exception as e:
            print(f"    {f.name}: ERROR ({e}), skipped", flush=True)
        elapsed = time.time() - t0
        print(f"    ...{i+1}/{len(todo)} files done ({elapsed:.0f}s elapsed, {elapsed/(i+1):.2f}s/file avg)", flush=True)
    elapsed = time.time() - t0
    print(f"  {label}: done, {len(todo)} new files in {elapsed:.0f}s", flush=True)

    if not cached_frames:
        return pd.DataFrame(columns=["minute", "buy_vol", "sell_vol"])
    result = pd.concat(cached_frames, ignore_index=True).sort_values("minute").reset_index(drop=True)
    return result.drop(columns=["source_day"], errors="ignore")


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def run_block(label: str, minute_flow: pd.DataFrame, start: str, end: str, use_mbo_price_fallback: bool = False):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")

    # Defensive aggregation before indexing: guards against any duplicate "minute" values (e.g. if
    # a source day's own trade tape produced the same floored minute twice across separate checkpoint
    # batches) -- caught when a raw .set_index/.reindex failed with "cannot reindex on an axis with
    # duplicate labels" on first run. Summing/last-price is the correct resolution regardless of root
    # cause: any genuine duplicate-minute rows represent volume that occurred in that same minute.
    # Schema-tolerant: the 2020 cache predates the "close" field (added only once the separate OHLCV
    # corpus was found not to cover 2026) -- re-extracting all 314 already-processed 2020 files just
    # for this field would waste real, completed work, so "close" is included only if present.
    agg_spec = {"buy_vol": ("buy_vol", "sum"), "sell_vol": ("sell_vol", "sum")}
    if "close" in minute_flow.columns:
        agg_spec["close"] = ("close", "last")
    minute_flow = minute_flow.groupby("minute", as_index=False).agg(**agg_spec)

    if use_mbo_price_fallback:
        # The separate MNQ OHLCV corpus (data/ohlcv-1m/) does not extend into 2026 even though this
        # MBO corpus does (verified: load_continuous_front_month raised "No objects to concatenate"
        # for 2026-01..2026-05). Reconstruct a minute-level close-price series directly from the MBO
        # trade tape's own last-traded-price-per-minute instead, forward-filling minutes with no
        # trades (a genuine, disclosed approximation -- price is only updated when a trade occurs).
        print("  MNQ OHLCV corpus does not cover this period -- reconstructing prices from MBO trades directly.")
        mf_full = minute_flow.set_index("minute").sort_index()
        rth = to_rth(mf_full)
        rth = rth.copy()
        rth["close"] = rth["close"].ffill()
        rth = rth.dropna(subset=["close"])
        rth["log_close"] = np.log(rth["close"])
    else:
        print("  Loading MNQ OHLCV for return targets...")
        full = load_continuous_front_month(start=date.fromisoformat(start), end=date.fromisoformat(end), roll_adjust=True)
        rth = to_rth(full)
        rth = rth.copy()
        rth["log_close"] = np.log(rth["close"])

    mf = minute_flow.set_index("minute")
    mf = mf.reindex(rth.index, fill_value=0)
    total = mf["buy_vol"] + mf["sell_vol"]
    signed = mf["buy_vol"] - mf["sell_vol"]

    roll_signed = signed.rolling(IMBALANCE_WINDOW_MIN).sum()
    roll_total = total.rolling(IMBALANCE_WINDOW_MIN).sum()
    ofi = (roll_signed / roll_total.replace(0, np.nan)).shift(1)  # causal: OFI known as of bar t
                                                                    # excludes bar t's own still-forming volume
    rth["ofi"] = ofi.reindex(rth.index)

    n_valid = rth["ofi"].notna().sum()
    print(f"  n bars with valid OFI: {n_valid:,} / {len(rth):,}")

    for h in FORWARD_HORIZONS:
        fwd = rth["log_close"].shift(-h) - rth["log_close"]
        sub = pd.DataFrame({"ofi": rth["ofi"], "fwd": fwd}).dropna()
        if len(sub) < 100:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        res = block_bootstrap_correlation(sub["ofi"].tolist(), sub["fwd"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "CONTINUATION (buy flow -> up)" if res.point_estimate > 0 else "REVERSAL (buy flow -> down)"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("=" * 78)
    print("MBO extraction phase (reusing archived program's own verified extraction/side convention)")
    print("=" * 78)
    flow_2020 = process_year_range("2020 (Discovery block)", "glbx-mdp3-mnq-mbo-2020-*.dbn.zst", "flow_2020")
    # "_v2" cache: the 2026 block needs the "close" field (MBO-price fallback, since the separate
    # OHLCV corpus does not cover 2026) -- a fresh cache name forces re-extraction with that field
    # included, rather than silently reusing the first pass's incomplete-schema cache.
    flow_2026 = process_year_range("2026 Jan-May (later check, NOT a matched validation block)", "glbx-mdp3-mnq-mbo-2026-*.dbn.zst", "flow_2026_v2")

    run_block("2020 DISCOVERY BLOCK (full year, OHLC+MBO)", flow_2020, "2020-01-01", "2020-12-31")
    run_block("2026 LATER CHECK (Jan-May, OHLC+MBO, NOT a matched validation block, coverage gap disclosed)",
              flow_2026, "2026-01-01", "2026-05-31", use_mbo_price_fallback=True)

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("EXPLICIT OHLC+MBO SCREEN (Part I Sec 3, v20.0). Coverage gap (2021-2025 missing) means this is")
    print("NOT a standard two-gate dev/validation test -- both blocks reported in full regardless of")
    print("agreement. 2020 was independently implicated multiple times this session as a possibly-unusual")
    print("regime; any 2020-only result deserves the same skepticism already applied to those findings.")


if __name__ == "__main__":
    main()
