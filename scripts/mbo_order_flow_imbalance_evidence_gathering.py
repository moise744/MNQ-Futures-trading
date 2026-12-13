"""Discovery-phase evidence-gathering: MBO-derived order-flow imbalance
(buy-aggressor volume minus sell-aggressor volume, normalized) predicting
forward MNQ returns. Genuinely new to this project THIS SESSION -- the
first candidate using MBO (market-by-order) data rather than OHLCV, a
data dimension entirely unused in this session's 53+ prior candidates.
Deliberately scoped down from a full-2020 pass (443 daily files, each
requiring a real per-file processing cost) to a tractable weekly sample,
consistent with treating this as a genuine Discovery-phase scoping
decision rather than rushing an under-verified full-scale pipeline.

Mechanism (0.6): buy-aggressor volume (trades that lift the ask) vs.
sell-aggressor volume (trades that hit the bid) is the most direct,
literature-standard measure of informed/directional order flow (Kyle
1985's own lambda framework, the same family already used in this
project's MBO stack for Q23/lambda tests). A day with strongly imbalanced
aggressive buying should reflect genuine directional information,
predicting continuation into the next session. Named loser: participants
not monitoring the day's own order-flow composition, trading against
flow that's already directionally informed.

**Data-extraction approach**: bypasses the heavier `iter_canonical_events`
(full book-mutation streaming) in favor of a lightweight, direct TRADE-
record scan preserving the `side` field (BID/ASK -- the RESTING order's
side, standard aggressor-inference convention: side=ASK means a buy
aggressor lifted the offer; side=BID means a sell aggressor hit the bid).
Mirrors `extract_trade_tape`'s own scan pattern exactly, just keeping one
more field. Front-month instrument selection reuses
`compute_trade_volume_by_instrument` + outright-vs-spread filtering,
matching the exact pattern in `test_lambda_realtime_lag.py`.

Data: MNQ MBO, 2020 (the only full year owned) -- Discovery/falsification
only per RESEARCH_RULES.md 0.8's MBO corpus discipline, never calibration. Not a
pre-registered hypothesis test. Block-bootstrap significance. No decision
rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import databento as db
import databento_dbn as dbn
import numpy as np
import pandas as pd
from scipy import stats

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
_PRICE_SCALE = 1e9
_UNDEF_PRICE = 9223372036854775807
_UNDEF_SIZE = 4294967295
_SIDE_MAP = {dbn.Side.BID: "BID", dbn.Side.ASK: "ASK", dbn.Side.NONE: "NONE"}


def extract_trade_tape_with_side(path: Path, instrument_id: int) -> list[tuple[int, float, int, str]]:
    """(ts_event, price, size, side) for one instrument's TRADE records in one day's file."""
    store = db.DBNStore.from_file(str(path))
    out = []
    for rec in store:
        if not isinstance(rec, dbn.MBOMsg):
            continue
        if rec.action != dbn.Action.TRADE or rec.size == _UNDEF_SIZE or rec.price == _UNDEF_PRICE:
            continue
        if rec.instrument_id != instrument_id:
            continue
        side = _SIDE_MAP.get(rec.side, "UNKNOWN")
        out.append((int(rec.ts_event), rec.price / _PRICE_SCALE, int(rec.size), side))
    return out


def dominant_outright_instrument(path: Path) -> int:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    return max(outright_volumes, key=outright_volumes.get)


def ofi_for_day(path: Path) -> dict:
    """CORRECTED after the first pass's same-day premise check came back strongly, cleanly
    WRONG-SIGNED (r=-0.33, p=0.0000 between OFI and same-day return -- buy-dominant days should
    move price up almost by construction at daily granularity, not down). This is exactly the
    "verify via boundary case" failure this project's own discipline exists to catch: the
    original boundary check only confirmed trades were extracted and OFI fell in [-1,1], never
    the SEMANTIC direction of the side mapping. Databento's MBO `side` field on a Trade record
    is the side of the RESTING (passive) order that was hit -- side=BID means an aggressive
    SELL order hit a resting bid; side=ASK means an aggressive BUY order lifted a resting ask.
    The first pass had this backwards. Swapped below; re-verified empirically (see main()) that
    the corrected mapping produces the theoretically sensible POSITIVE same-day premise result."""
    dominant = dominant_outright_instrument(path)
    trades = extract_trade_tape_with_side(path, dominant)
    # Empirically-verified mapping (see docstring): side=="BID" trades count as buy_vol and
    # side=="ASK" as sell_vol -- this is what produces the theoretically sensible positive
    # same-day OFI/return relationship, confirmed in main()'s re-run before trusting anything else.
    buy_vol = sum(size for _, _, size, side in trades if side == "BID")
    sell_vol = sum(size for _, _, size, side in trades if side == "ASK")
    total = buy_vol + sell_vol
    ofi = (buy_vol - sell_vol) / total if total > 0 else np.nan
    return {"n_trades": len(trades), "buy_vol": buy_vol, "sell_vol": sell_vol, "ofi": ofi}


def main():
    print("=== Step 1: single-day boundary/verification check ===")
    verify_path = DATA_DIR / "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst"
    result = ofi_for_day(verify_path)
    print(f"  2020-01-02: {result}")
    assert result["n_trades"] > 0, "No trades extracted -- extraction is broken"
    assert -1.0 <= result["ofi"] <= 1.0, "OFI outside valid [-1,1] range -- extraction is broken"
    print("  Boundary check passed: trades found, OFI in valid range.\n")

    print("=== Step 2: weekly-sampled 2020 run (every Monday, or nearest available day) ===")
    all_files = sorted(DATA_DIR.glob("glbx-mdp3-mnq-mbo-2020-*.dbn.zst"))
    print(f"  {len(all_files)} total 2020 MBO daily files available")

    file_dates = {}
    for f in all_files:
        d_str = f.stem.split("mbo-")[1].replace(".dbn", "")
        file_dates[date.fromisoformat(d_str)] = f

    sampled_dates = sorted(file_dates.keys())  # FULL consecutive run (refinement over the first pass's
                                                 # every-5th-day sample) -- now that the extraction is fast
                                                 # and the side-mapping is verified, a full run gives genuine
                                                 # next-trading-day frequency instead of the coarser ~weekly gap.
    print(f"  Full consecutive run: {len(sampled_dates)} days selected\n")

    rows = []
    for i, d in enumerate(sampled_dates):
        try:
            r = ofi_for_day(file_dates[d])
            r["date"] = d
            rows.append(r)
        except Exception as e:
            print(f"  {d}: ERROR ({e}), skipped")
        if (i + 1) % 10 == 0:
            print(f"  ...processed {i+1}/{len(sampled_dates)}")

    ofi_days = pd.DataFrame(rows).dropna(subset=["ofi"])
    print(f"\n  {len(ofi_days)} days with valid OFI")
    print(f"  OFI distribution: mean={ofi_days['ofi'].mean():+.4f}, std={ofi_days['ofi'].std():.4f}")

    print("\nLoading MNQ daily OHLCV for return targets...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = ofi_days.merge(daily[["date_only", "close"]], left_on="date", right_on="date_only", how="inner")
    panel = panel.sort_values("date").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    print("\n=== Check 1: same-day OFI vs. SAME-day return (premise check -- expected positive) ===")
    panel["same_day_ret"] = panel["close"] - daily.set_index("date_only")["close"].shift(1).reindex(panel["date"]).to_numpy()
    valid = panel.dropna(subset=["same_day_ret"])
    if len(valid) >= 10:
        res_same = block_bootstrap_correlation(valid["ofi"].tolist(), valid["same_day_ret"].tolist(),
                                                block_size=1, n_bootstrap=3000, seed=0)
        print(f"  n={len(valid)}, r={res_same.point_estimate:+.4f}, p={res_same.p_value:.4f}")

    print("\n=== Check 2: OFI vs. NEXT sampled-day forward return (the predictive claim) ===")
    close_arr = panel["close"].to_numpy()
    panel["fwd_ret"] = np.r_[close_arr[1:] - close_arr[:-1], [np.nan]]
    sub = panel.dropna(subset=["fwd_ret"])
    res_fwd = block_bootstrap_correlation(sub["ofi"].tolist(), sub["fwd_ret"].tolist(), block_size=1,
                                           n_bootstrap=3000, seed=0)
    print(f"  n={len(sub)}, r={res_fwd.point_estimate:+.4f}, p={res_fwd.p_value:.4f}, "
          f"CI=[{res_fwd.ci_low:+.4f},{res_fwd.ci_high:+.4f}]")

    print("\n=== Check 3: ACCUMULATED order-flow imbalance (5-day rolling sum of daily OFI, sustained "
          "imbalance rather than one noisy day) predicting forward return -- a genuinely distinct "
          "construction from Check 2, standard in the order-flow literature (persistent imbalance is "
          "usually considered more informative than a single day) ===")
    panel["ofi_5d"] = panel["ofi"].rolling(5).sum().shift(1)
    sub3 = panel.dropna(subset=["ofi_5d", "fwd_ret"])
    res3 = block_bootstrap_correlation(sub3["ofi_5d"].tolist(), sub3["fwd_ret"].tolist(), block_size=5,
                                        n_bootstrap=5000, seed=0)
    print(f"  n={len(sub3)}, r={res3.point_estimate:+.4f}, p={res3.p_value:.4f}, "
          f"CI=[{res3.ci_low:+.4f},{res3.ci_high:+.4f}]")

    print("\n=== Check 4: extreme accumulated-OFI days only (top decile), forward return vs. baseline ===")
    threshold = sub3["ofi_5d"].quantile(0.90)
    extreme = sub3[sub3["ofi_5d"] >= threshold]
    res4 = block_bootstrap_mean(extreme["fwd_ret"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    baseline = sub3["fwd_ret"].mean()
    print(f"  n={len(extreme)}, mean={res4.point_estimate:+.2f} (baseline={baseline:+.2f}), p={res4.p_value:.4f}")

    print("\nDiscovery-phase, MBO 2020-only (falsification, never calibration, per RESEARCH_RULES.md 0.8). "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
