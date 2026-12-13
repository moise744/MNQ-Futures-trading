"""Discovery-phase evidence-gathering: order-flow imbalance computed from
LARGE trades only, vs. from small/medium trades only -- a genuinely
distinct, contested claim from the undifferentiated full-day OFI already
tested (`MBO_ORDER_FLOW_IMBALANCE_EVIDENCE_GATHERING.md`, comprehensively
null across single-day and accumulated constructions).

Mechanism (0.6), tested honestly for BOTH directions since the literature
itself is genuinely split: (a) large trades could reflect informed
institutional positioning (more size = more conviction/information), or
(b) per the "stealth trading" literature (Barclay & Warner 1993), informed
traders often deliberately break large orders into small-to-medium pieces
specifically to avoid detection and price impact -- in which case SMALL/
MEDIUM trades, not large ones, would carry the more informative signal.
Named loser: participants assuming large-trade size necessarily means more
information without checking which direction (if either) actually holds.

Reuses the verified extraction + corrected side-mapping from
`mbo_order_flow_imbalance_evidence_gathering.py` exactly, adding a
per-trade size filter before aggregating into daily OFI.

Data: MNQ MBO, full 2020 (all available days). Discovery/falsification
only per RESEARCH_RULES.md 0.8. Not a pre-registered hypothesis test.
Block-bootstrap significance. No decision rule. Not logged against the
variant budget (RESEARCH_RULES.md 0.20).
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

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol
from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
_PRICE_SCALE = 1e9
_UNDEF_PRICE = 9223372036854775807
_UNDEF_SIZE = 4294967295
_SIDE_MAP = {dbn.Side.BID: "BID", dbn.Side.ASK: "ASK", dbn.Side.NONE: "NONE"}
LARGE_TRADE_SIZE = 5  # contracts -- MNQ trade-size distribution is heavily skewed toward 1-2 lots;
                       # 5+ is a reasonable, round, non-fitted "large" threshold for a micro contract.


def dominant_outright_instrument(path: Path) -> int:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    return max(outright_volumes, key=outright_volumes.get)


def split_ofi_for_day(path: Path) -> dict:
    dominant = dominant_outright_instrument(path)
    store = db.DBNStore.from_file(str(path))
    large_buy = large_sell = small_buy = small_sell = 0
    n_large = n_small = 0
    for rec in store:
        if not isinstance(rec, dbn.MBOMsg):
            continue
        if rec.action != dbn.Action.TRADE or rec.size == _UNDEF_SIZE or rec.price == _UNDEF_PRICE:
            continue
        if rec.instrument_id != dominant:
            continue
        side = _SIDE_MAP.get(rec.side, "UNKNOWN")
        is_large = rec.size >= LARGE_TRADE_SIZE
        if is_large:
            n_large += 1
            if side == "BID":
                large_buy += rec.size
            elif side == "ASK":
                large_sell += rec.size
        else:
            n_small += 1
            if side == "BID":
                small_buy += rec.size
            elif side == "ASK":
                small_sell += rec.size
    large_total = large_buy + large_sell
    small_total = small_buy + small_sell
    return {
        "n_large": n_large, "n_small": n_small,
        "ofi_large": (large_buy - large_sell) / large_total if large_total > 0 else np.nan,
        "ofi_small": (small_buy - small_sell) / small_total if small_total > 0 else np.nan,
    }


def main():
    all_files = sorted(DATA_DIR.glob("glbx-mdp3-mnq-mbo-2020-*.dbn.zst"))
    file_dates = {}
    for f in all_files:
        d_str = f.stem.split("mbo-")[1].replace(".dbn", "")
        file_dates[date.fromisoformat(d_str)] = f

    print(f"=== Boundary check: large-trade-split OFI, threshold={LARGE_TRADE_SIZE} contracts ===")
    result = split_ofi_for_day(file_dates[date(2020, 1, 2)])
    print(f"  2020-01-02: {result}")
    assert result["n_large"] > 0 and result["n_small"] > 0, "One category has zero trades -- check threshold"
    print("  Boundary check passed.\n")

    print("=== Full 2020 run ===")
    rows = []
    dates_sorted = sorted(file_dates.keys())
    for i, d in enumerate(dates_sorted):
        try:
            r = split_ofi_for_day(file_dates[d])
            r["date"] = d
            rows.append(r)
        except Exception as e:
            print(f"  {d}: ERROR ({e}), skipped")
        if (i + 1) % 30 == 0:
            print(f"  ...processed {i+1}/{len(dates_sorted)}")

    ofi_days = pd.DataFrame(rows).dropna(subset=["ofi_large", "ofi_small"])
    print(f"\n  {len(ofi_days)} days with valid large+small OFI")
    print(f"  Trade counts: mean n_large={ofi_days['n_large'].mean():.0f}, "
          f"mean n_small={ofi_days['n_small'].mean():.0f}")

    print("\nLoading MNQ daily OHLCV for return targets...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = ofi_days.merge(daily[["date_only", "close"]], left_on="date", right_on="date_only", how="inner")
    panel = panel.sort_values("date").reset_index(drop=True)
    close_arr = panel["close"].to_numpy()
    panel["fwd_ret"] = np.r_[close_arr[1:] - close_arr[:-1], [np.nan]]
    sub = panel.dropna(subset=["fwd_ret"])
    print(f"  {len(sub)} matched days")

    print("\n=== Check 1: LARGE-trade-only OFI predicting forward return ===")
    res_large = block_bootstrap_correlation(sub["ofi_large"].tolist(), sub["fwd_ret"].tolist(), block_size=1,
                                             n_bootstrap=5000, seed=0)
    print(f"  n={len(sub)}, r={res_large.point_estimate:+.4f}, p={res_large.p_value:.4f}, "
          f"CI=[{res_large.ci_low:+.4f},{res_large.ci_high:+.4f}]")

    print("\n=== Check 2: SMALL/MEDIUM-trade-only OFI predicting forward return "
          "(the 'stealth trading' alternative) ===")
    res_small = block_bootstrap_correlation(sub["ofi_small"].tolist(), sub["fwd_ret"].tolist(), block_size=1,
                                             n_bootstrap=5000, seed=0)
    print(f"  n={len(sub)}, r={res_small.point_estimate:+.4f}, p={res_small.p_value:.4f}, "
          f"CI=[{res_small.ci_low:+.4f},{res_small.ci_high:+.4f}]")

    print("\n=== Check 3: do large and small OFI even AGREE in sign day-to-day (a basic sanity/divergence "
          "check -- if informed flow is genuinely concentrated in one trade-size bucket, the two should "
          "sometimes meaningfully diverge, not move in lockstep) ===")
    agree = (np.sign(sub["ofi_large"]) == np.sign(sub["ofi_small"])).mean()
    corr_ls = sub["ofi_large"].corr(sub["ofi_small"])
    print(f"  Same-sign agreement: {100*agree:.1f}% of days. Correlation between ofi_large and ofi_small: "
          f"{corr_ls:+.4f}")

    print("\nDiscovery-phase, MBO 2020-only (falsification, never calibration, per RESEARCH_RULES.md 0.8). "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
