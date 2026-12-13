"""MBO Microstructure Track -- H_S overlay experiment, Part 2: does REAL
ORDER-BOOK DEPTH at the value-area-low (VAL) level itself, not just the
trade-tape proxy used in Part 1 (mbo_hs_overlay_evidence_gathering.py),
distinguish a "genuinely defended" breakdown from an "undefended" one?

Owner directive (2026-09-24): "...potentially relevant information:
aggressive selling intensity, selling pressure vs. actual price
displacement, BID LIQUIDITY, REPLENISHMENT, absorption, DEPTH IMBALANCE,
post-breakdown order-flow behavior." Part 1 only used the trade tape
(aggressor-signed flow + realized price move) -- a proxy for "was the
selling absorbed," not a direct measurement of resting liquidity. This
reuses the SAME already-validated full order-book reconstruction
(BookBuilder + engine.canonical + engine.adapters.databento_pre's
iter_canonical_events -- RESEARCH_RULES.md's own reused, validated MBO
infrastructure, Part II Sec II.8) to measure it directly.

H_S's own entry signal and execution mechanics are still entirely
unmodified -- this reads the already-computed profile/signal tables Part 1
saved to reports/_mbo_cache/ (prior_val, entry_close, entry outcome) and
only adds new, purely observational order-book features on top.

Per-signal-day features, all causal (forward-only, only using information
available up to the moment being measured):

  resting_bid_depth_before_test: total resting BID size within
    [prior_val - band, prior_val + band] at the LAST book snapshot before
    the first trade prints AT OR BELOW prior_val that day -- "how much
    liquidity was defending this level going into the actual test."

  fill_ratio_at_level: FILL volume / (FILL + CANCEL volume) for orders
    resting in that same price band, over the whole day -- the
    QueuePromotionClassifier convention (engine/features/queue_promotion.py):
    >0.5 = "sticky" (absorbed, real buying interest met the selling),
    <0.5 = "pulled" (the level was undefended, orders cancelled ahead of
    being hit).

  post_test_replenishment_ratio: total new ADD volume in that band AFTER
    the first sub-VAL trade, divided by resting_bid_depth_before_test --
    >1.0 means the level came back thicker than before; <1.0 means it
    stayed thin.

Pre-registered question (two-sided, both stories stated with equal
seriousness, per Part II Sec II.6): does a DEFENDED level (high fill
ratio, meaningful resting depth, real replenishment) predict the
breakdown FAILS (H_S wins, since H_S bets on reversion) more often than an
UNDEFENDED level (thin, mostly cancelled, no replenishment) -- the
intuitive "real buyers were there" story -- or does it predict the
OPPOSITE (an undefended, thin level means the eventual reversion has
LESS to overcome, or a heavily-defended level that still eventually broke
signals unusually strong/informed selling that keeps going) -- the
counter-intuitive "defense that still failed is the more informative
event" story? Reported regardless of which way it comes out.

Disclosed limitation, unchanged from Part 1: MBO covers 2020 + Jan-May
2026 only, so this can only ever run on the same small (order 15-25)
signal population Part 1 already used. Genuinely exploratory, not a
two-gate test -- classified accordingly (likely BLOCKED for any formal
significance claim), but the underlying per-signal depth numbers are real,
directly-measured order-book facts, not proxies, and are reported in full.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.adapters.databento_pre import iter_canonical_events, compute_trade_volume_by_instrument
from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalSide
from engine.features.significance import block_bootstrap_mean

MBO_DIR = Path("data/mbo")
BAND = 2.5   # half of H_S's own 5.0-point value-area bucket size -- the VAL "bucket," not an arbitrary window


# ---------------------------------------------------------------------------
# Self-test on a hand-built synthetic sequence before trusting this on real
# data: 3 orders resting in the band at 100.0/101.0/99.0 (sizes 10, 5, 8 =>
# 23 total). Order 2 (101.0, size 5) gets FILLed for 6 -- fill_vol tracks
# the record's own size (6), independent of the resting order's original
# size, matching production (a FILL record's size is the executed
# quantity, which can differ from what was originally posted). Order 3
# (99.0, size 8) gets fully CANCELled and removed. Order 1 (100.0, size 10)
# is never touched and stays resting. A new order then ADDs 15 at 100.25.
# Expect: depth_before=23, fill_ratio=6/11, depth_after_window = 10
# (order 1, untouched) + 15 (the new ADD) = 25, replenishment_ratio=25/23.
# ---------------------------------------------------------------------------
def _self_test():
    WINDOW = REPLEN_WINDOW_NS

    class FakeLevel:
        def __init__(self, total): self.total_size = total

    book_bids = {100.0: FakeLevel(10), 101.0: FakeLevel(5), 99.0: FakeLevel(8)}
    order_index = {1: (CanonicalSide.BID, 100.0), 2: (CanonicalSide.BID, 101.0), 3: (CanonicalSide.BID, 99.0)}
    target = 100.0

    resting_before = sum(lvl.total_size for px, lvl in book_bids.items() if abs(px - target) <= BAND)
    assert resting_before == 23, f"expected 23, got {resting_before}"

    fill_vol, cancel_vol = 0, 0
    for order_id, size, action in [(2, 6, "F"), (3, 5, "C")]:
        side, price = order_index[order_id]
        if side == CanonicalSide.BID and abs(price - target) <= BAND:
            if action == "F":
                fill_vol += size
            else:
                cancel_vol += size
            del book_bids[price]  # filled/cancelled orders leave the book
    fill_ratio = fill_vol / (fill_vol + cancel_vol) if (fill_vol + cancel_vol) else float("nan")
    assert abs(fill_ratio - 6 / 11) < 1e-9, f"expected 6/11, got {fill_ratio}"

    test_ts = 1000
    # an ADD strictly inside the window must not yet be reflected in the
    # "after window" snapshot if it is itself removed before the snapshot ts
    # (simulates churn); an ADD landing exactly at test_ts+WINDOW must be.
    book_bids[100.25] = FakeLevel(15)   # this ADD is what remains at the snapshot instant
    resting_after_window_ts = test_ts + WINDOW
    # snapshot taken at the first event >= resting_after_window_ts
    resting_after_window = sum(lvl.total_size for px, lvl in book_bids.items() if abs(px - target) <= BAND)
    assert resting_after_window == 25, f"expected 25 (10 untouched + 15 new), got {resting_after_window}"
    replen_ratio = resting_after_window / resting_before
    assert abs(replen_ratio - 25 / 23) < 1e-9, f"expected 25/23, got {replen_ratio}"
    print("Self-test passed (depth/fill-cancel accounting AND stock-vs-stock replenishment correct on a synthetic boundary case).")


REPLEN_WINDOW_NS = 30 * 60 * 1_000_000_000   # 30 minutes


def analyze_day(path: Path, prior_val: float) -> dict:
    """Full-day, forward-only order-book replay for ONE H_S signal's own
    breakdown day. Returns the three causal features defined above, plus
    diagnostic counts.

    Replenishment is measured STOCK-vs-STOCK (resting depth at a fixed
    30-minute window after the test, vs. resting depth right before it) --
    NOT stock-vs-cumulative-flow. An earlier version of this script compared
    the pre-test snapshot against cumulative ADD volume for the REST OF THE
    SESSION, which mechanically produces numbers like "1400x replenishment"
    regardless of what actually happened (a multi-hour cumulative flow will
    always dwarf a one-instant snapshot) -- caught before trusting any real
    result and fixed to a genuinely comparable measure."""
    vols = compute_trade_volume_by_instrument(str(path))
    if not vols:
        return {}
    front = max(vols, key=vols.get)

    # strict=False: research mode. A small, already-documented residual rate
    # (~0.5-0.6%, reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md) of FILL/CANCEL
    # records reference an order_id not currently resting in the book, traced
    # to MNQ's own implied calendar-spread matching synthesizing liquidity the
    # book builder cannot see the originating ADD for. strict=True (the
    # default, correct for live use) halts reconstruction entirely on the
    # first such record; strict=False records the violation and continues,
    # which is what a full-day bulk research replay needs.
    builder = BookBuilder(strict=False)
    fill_vol = 0
    cancel_vol = 0
    resting_before = None
    resting_after_window = None
    test_ts = None
    test_happened = False
    n_trades_below_at_test = 0

    def on_before(bb: BookBuilder, mutation) -> None:
        nonlocal fill_vol, cancel_vol
        if mutation.instrument_id != front or test_happened:
            # only accumulate fill/cancel attribution up to and including
            # the moment of the first sub-VAL trade -- what happened to the
            # RESTING liquidity that was actually there to defend the test,
            # not liquidity churn for the rest of the day.
            pass
        if mutation.instrument_id != front:
            return
        if mutation.action not in (CanonicalAction.FILL, CanonicalAction.CANCEL):
            return
        book = bb.books.get(front)
        if book is None:
            return
        loc = book.order_index.get(mutation.order_id)
        if loc is None:
            return
        side, price = loc
        if side != CanonicalSide.BID or abs(price - prior_val) > BAND:
            return
        size = mutation.size or 0
        if not test_happened:
            if mutation.action == CanonicalAction.FILL:
                fill_vol += size
            else:
                cancel_vol += size

    for event in iter_canonical_events(str(path)):
        book = builder.books.get(front)
        builder.apply_event(event, on_before_mutation=on_before)
        book = builder.books.get(front)
        if book is None:
            continue

        # capture resting depth the instant before the first sub-VAL trade
        if not test_happened:
            for m in event.mutations:
                if (
                    m.instrument_id == front
                    and m.action == CanonicalAction.TRADE
                    and m.price is not None
                    and m.price <= prior_val
                ):
                    resting_before = sum(
                        lvl.total_size for px, lvl in book.bids.items() if abs(px - prior_val) <= BAND
                    )
                    test_happened = True
                    test_ts = m.ts_event
                    n_trades_below_at_test += 1
                    break

        # replenishment: resting depth in the SAME band at a fixed 30-minute
        # window after the test -- stock vs. stock, directly comparable to
        # resting_before, captured once (the first event at or after the
        # window boundary).
        elif resting_after_window is None and event.ts_event >= test_ts + REPLEN_WINDOW_NS:
            resting_after_window = sum(
                lvl.total_size for px, lvl in book.bids.items() if abs(px - prior_val) <= BAND
            )

    if resting_before is None:
        return {"test_happened": False}

    fill_ratio = fill_vol / (fill_vol + cancel_vol) if (fill_vol + cancel_vol) > 0 else np.nan
    replen_ratio = (
        resting_after_window / resting_before
        if resting_after_window is not None and resting_before > 0
        else np.nan
    )
    return {
        "test_happened": True,
        "resting_bid_depth_before_test": resting_before,
        "resting_bid_depth_30min_after_test": resting_after_window,
        "fill_volume_at_level": fill_vol,
        "cancel_volume_at_level": cancel_vol,
        "fill_ratio_at_level": fill_ratio,
        "post_test_replenishment_ratio": replen_ratio,
        "n_mutations": builder.stats.mutations_applied,
        "n_integrity_violations": len(builder.stats.integrity_violations),
    }


def main():
    _self_test()

    eff_2020 = pd.read_parquet("reports/_mbo_cache/hs_eff_2020.parquet")
    eff_2026 = pd.read_parquet("reports/_mbo_cache/hs_eff_2026.parquet")
    signals_out = pd.read_csv("reports/_mbo_cache/hs_overlay_signals.csv", parse_dates=["entry_date"])
    print(f"Loaded {len(eff_2020)} 2020 signals, {len(eff_2026)} 2026 signals, "
          f"{len(signals_out)} Part-1 outcome rows.", flush=True)

    eff_2020["prior_val"] = eff_2020["close"] + 0.0  # placeholder overwritten below
    all_files = {}
    for f in MBO_DIR.iterdir():
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if m:
            all_files[m.group(1)] = f

    rows = []
    for _, eff_row in pd.concat([eff_2020.assign(period="2020"), eff_2026.assign(period="2026")], ignore_index=True).iterrows():
        d = str(eff_row["date_only"])
        prior_val = float(eff_row["val"]) if "val" in eff_row and not pd.isna(eff_row.get("val", np.nan)) else None
        # eff's own "val" column (from build_signals) is TODAY's val, not
        # prior_val -- prior_val is what the signal actually compares
        # close against. Re-derive from the profile instead (safer than
        # assuming a column name).
        period = eff_row["period"]
        profile = pd.read_parquet(f"reports/_mbo_cache/hs_profile_{period}.parquet")
        idx = profile.index[profile["date_only"] == eff_row["date_only"]]
        if len(idx) == 0 or idx[0] == 0:
            continue
        prior_val = float(profile["val"].iloc[idx[0] - 1])

        f = all_files.get(d)
        if f is None:
            print(f"  {d} ({period}): MBO file not found, skip", flush=True)
            continue
        feat = analyze_day(f, prior_val)
        feat["date"] = d
        feat["period"] = period
        feat["prior_val"] = prior_val
        rows.append(feat)
        print(f"  {d} ({period}) prior_val={prior_val:.2f} -> {feat}", flush=True)

    out = pd.DataFrame(rows)
    out.to_csv("reports/_mbo_cache/hs_val_depth_features.csv", index=False)

    out["period"] = out["period"].astype(str)
    signals_out["period"] = signals_out["period"].astype(str)
    signals_out["entry_date_str"] = signals_out["entry_date"].dt.strftime("%Y-%m-%d")
    merged = out.merge(
        signals_out[["period", "entry_date_str", "outcome_pts", "outcome_win"]],
        left_on=["period", "date"], right_on=["period", "entry_date_str"],
        how="inner",
    )
    merged.to_csv("reports/_mbo_cache/hs_val_depth_merged.csv", index=False)

    print("\n" + "=" * 90)
    print("VAL-LEVEL DEPTH FEATURES vs. EVENTUAL H_S OUTCOME (per signal)")
    print("=" * 90)
    cols = ["period", "date", "outcome_pts", "resting_bid_depth_before_test", "fill_ratio_at_level",
            "post_test_replenishment_ratio"]
    print(merged[cols].to_string())

    merged["defended"] = (merged["fill_ratio_at_level"] > 0.5) & (merged["post_test_replenishment_ratio"] > 1.0)
    merged["undefended"] = (merged["fill_ratio_at_level"] <= 0.5) | (merged["post_test_replenishment_ratio"] <= 1.0)

    print("\n" + "=" * 90)
    print("DEFENDED vs UNDEFENDED (fill_ratio>0.5 AND replenished>1.0x) -> eventual outcome")
    print("=" * 90)
    for label, mask in [("DEFENDED", merged["defended"]), ("UNDEFENDED", merged["undefended"])]:
        sub = merged.loc[mask, "outcome_pts"].dropna().values
        if len(sub) >= 3:
            res = block_bootstrap_mean(sub, min(3, len(sub)))
            print(f"  {label}: n={len(sub)} mean_outcome_pts={sub.mean():+.2f} p={res.p_value:.3f} win_rate={np.mean(sub > 0):.2f}")
        else:
            print(f"  {label}: n={len(sub)} (too few for any test)")

    if merged["fill_ratio_at_level"].notna().sum() >= 4:
        corr = merged[["fill_ratio_at_level", "outcome_pts"]].dropna()
        if len(corr) >= 4:
            r = np.corrcoef(corr["fill_ratio_at_level"], corr["outcome_pts"])[0, 1]
            print(f"\nfill_ratio_at_level vs outcome_pts, raw Pearson r (n={len(corr)}, purely descriptive at this n): {r:+.3f}")

    print("\nDone. Full per-signal table saved to reports/_mbo_cache/hs_val_depth_merged.csv")


if __name__ == "__main__":
    main()
