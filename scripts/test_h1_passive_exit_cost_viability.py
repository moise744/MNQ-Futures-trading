"""Phase 5 -- Idea #1-refined, passive-exit cost-model variant. The one
gap explicitly left open by `reports/PHASE5_H1_FULL_ROUND_TRIP_COST_CORRECTION.md`
Section 5 ("a materially different execution design, e.g. a passive
exit accepting some non-fill risk... not ruled out... but would need
its own explicit, pre-registered cost model"). Pre-registration:
`reports/PHASE5_HYPOTHESIS_MM_PREREGISTRATION.md`.

Reuses, does not rebuild (RESEARCH_RULES.md 0.11):
- `engine.features.thin_book_impact.ThinBookImpactClassifier`'s already-
  validated `on_thick_pulled` hook for entry-signal detection (identical
  thin/thick thresholds, 1-lot filter, 2s post-touch window as every
  prior H1 test this cycle).
- `engine.features.passive_fill.PassiveFillSimulator`'s `auto_join=False`
  / `request_join()` mode -- built in session 24 EXPLICITLY for this
  combination (its own docstring: "Session 24, Phase 5 Step 8 for the
  post-touch-replenishment candidate... some candidate mechanisms' entry
  condition is a delayed confirmation... `auto_join=False` disables the
  automatic per-promotion join so an external caller can trigger a join
  explicitly via request_join() at the exact moment its own signal
  fires") -- used there for a PASSIVE ENTRY test (STEP8, NOT SUPPORTED,
  94%+ non-fill rate). This script applies the identical machinery to
  the EXIT leg instead, keeping entry AGGRESSIVE (as
  AGGRESSIVE_ENTRY_COST_VIABILITY already established and validated).

Direction convention, derived and verified against `aggressor_side`'s own
flip logic before writing this script (documented in the Hypothesis MM
pre-registration): the fader's OWN entry side equals the touched level's
own resting side (`tt.side`); the fader's EXIT must be on the OPPOSITE
side (`aggressor_side(tt.side)`) to close that position.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder
from engine.features.markout import MarkoutTracker
from engine.features.order_flow import aggressor_side
from engine.features.passive_fill import PassiveFillSimulator
from engine.features.thin_book_impact import ThinBookImpactClassifier, TrackedThickTouch
from engine.variant_budget import log_trial

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

THIN_THRESHOLD = 5
THICK_THRESHOLD = 15
TRADE_SIZE_FILTER = 1
POST_TOUCH_WINDOW_NS = 2_000_000_000  # 2s, unchanged from every H1 test this cycle
EXIT_MAX_TRACKING_NS = 30_000_000_000  # 30s -- matches the longest independent horizon (30s) already
                                        # used throughout this cycle's markout convention
COST_LEVELS_ROUND_TRIP = {"LOW": 0.5, "MEDIUM": 1.0, "HIGH": 2.0}  # unchanged, H16/Q28
ENTRY_SPREAD_COST = 0.25  # unchanged, aggressive entry pays 1-tick spread crossing (Phase 2 audit)

ALL_DAYS = [
    "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-04-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-05-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-08-03.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-09-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-10-01.dbn.zst",
    "glbx-mdp3-mnq-mbo-2020-12-01.dbn.zst",
]


def run(path: Path, max_events: int = 300_000) -> dict:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    outright_volumes = {iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")}
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]}", flush=True)

    builder = BookBuilder(strict=False)
    clf = ThinBookImpactClassifier(
        dominant, thin_threshold=THIN_THRESHOLD, thick_threshold=THICK_THRESHOLD,
        trade_size_filter=TRADE_SIZE_FILTER, post_touch_window_ns=POST_TOUCH_WINDOW_NS,
    )
    exit_sim = PassiveFillSimulator(dominant, max_tracking_ns=EXIT_MAX_TRACKING_NS, auto_join=False)
    # Fallback markout tracker: gives the "exit aggressively at the mid-price 30s after entry" P&L
    # for cases where the passive exit never fills -- reuses MarkoutTracker's own validated
    # mid-price forward-lookup, already signed correctly by side (positive=favorable), instead of
    # inventing a new price-lookup mechanism. horizon fixed at 30s = EXIT_MAX_TRACKING_NS, so the
    # "give up and exit" timing is internally consistent with the tracking window itself.
    fallback_markout = MarkoutTracker(horizons_ns={"30s": EXIT_MAX_TRACKING_NS})

    # My own bookkeeping: one entry per successful request_join(), keyed by side, in time order --
    # PassiveFillSimulator allows at most one active order per side (auto_join=False), so a given
    # side's `completed` entries resolve strictly in the same order their joins were requested.
    pending_by_side: dict[str, list[dict]] = {"BID": [], "ASK": []}
    n_signals = 0
    n_blocked = 0

    def on_thick_pulled(tt: TrackedThickTouch, now: int) -> None:
        nonlocal n_signals, n_blocked
        n_signals += 1
        entry_side = tt.side  # fader's own entry side (same as the originally-touched resting side)
        exit_side = aggressor_side(tt.side)  # exit must be on the OPPOSITE side to close the position
        label = "BID" if exit_side.name == "BID" else "ASK"
        joined = exit_sim.request_join(builder, exit_side, now)
        if not joined:
            n_blocked += 1
            return
        pending_by_side[label].append({"entry_price": tt.price, "entry_side": entry_side, "touch_ts": tt.touched_at_ts})
        fallback_markout.record_fill(ts_event=tt.touched_at_ts, price=tt.price, side=entry_side, instrument_id=dominant)

    clf.on_thick_pulled = on_thick_pulled

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=lambda bb, m: (clf.on_before_mutation(bb, m), exit_sim.on_before_mutation(bb, m)))
        clf.on_event(builder, event)
        exit_sim.on_event(builder, event)
        fallback_markout.on_event(builder, event)
        n += 1
        if n >= max_events:
            break
    clf.flush()
    exit_sim.flush()
    fallback_markout.flush()

    print(f"  events={n} n_thick_pulled_signals={n_signals} n_blocked_occupancy={n_blocked}", flush=True)

    # Pair each side's pending entries with exit_sim.completed, in chronological order.
    completed_by_side: dict[str, list] = {"BID": [], "ASK": []}
    for o in exit_sim.completed:
        label = "BID" if o.side.name == "BID" else "ASK"
        completed_by_side[label].append(o)
    # Fallback markouts resolve in the SAME chronological order as their own record_fill() calls
    # (MarkoutTracker.completed preserves insertion order, per its own on_event/flush logic), which
    # is also the same order as pending_by_side's own entries across BOTH sides combined -- zip
    # against the combined, chronologically-ordered pending list directly (touch_ts is monotonic
    # across the whole day since on_thick_pulled fires in event-processing order).
    all_pending_ordered = sorted(
        [e for label in ("BID", "ASK") for e in pending_by_side[label]], key=lambda e: e["touch_ts"]
    )
    fallback_by_touch_ts = {pm.fill_ts: pm.results.get("30s") for pm in fallback_markout.completed}

    trades = []
    mismatch = 0
    for label in ("BID", "ASK"):
        entries = pending_by_side[label]
        exits = completed_by_side[label]
        if len(entries) != len(exits):
            mismatch += abs(len(entries) - len(exits))
            continue  # length mismatch -- something genuinely unresolved at day-boundary, don't pair blindly
        for entry, exit_order in zip(entries, exits):
            # Pessimistic bound (conservative): only a genuine FILL of an ahead order counts as
            # queue progress -- the more defensible bound for a cost-viability claim.
            filled = exit_order.outcome_pessimistic == "filled"
            if filled:
                exit_price = exit_order.price  # a resting order fills at its own resting/limit price
                entry_side_is_bid = entry["entry_side"].name == "BID"
                raw_pnl = (exit_price - entry["entry_price"]) if entry_side_is_bid else (entry["entry_price"] - exit_price)
            else:
                fallback_val = fallback_by_touch_ts.get(entry["touch_ts"])
                if fallback_val is None:
                    continue  # never resolved even the fallback horizon (end-of-day censoring) -- exclude, don't guess
                raw_pnl = fallback_val
            trades.append({"filled": filled, "raw_pnl": raw_pnl})

    print(f"  paired trades={len(trades)} (side-count mismatch, unpaired={mismatch})", flush=True)
    return {"file": path.name, "n_signals": n_signals, "n_blocked": n_blocked, "trades": trades}


def main():
    all_trades = []
    for name in ALL_DAYS:
        path = DATA_DIR / name
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        r = run(path)
        all_trades.extend(r["trades"])

    print("\n" + "=" * 78)
    print("PASSIVE-EXIT COST VIABILITY -- pooled across all days")
    print("=" * 78)
    n_filled = sum(1 for t in all_trades if t["filled"])
    print(f"Total paired trades: {len(all_trades)} ({n_filled} passive-exit fills, "
          f"{len(all_trades) - n_filled} timeout/depleted fallback exits, "
          f"fill rate={100*n_filled/len(all_trades):.1f}%)" if all_trades else "0 trades")

    if not all_trades:
        print("No trades to evaluate.")
        return

    gross_mean = sum(t["raw_pnl"] for t in all_trades) / len(all_trades)
    print(f"Gross mean P&L per trade (before any cost): {gross_mean:+.4f} pts")

    # Per-trade cost, applied BEFORE pooling (not a blanket average-level subtraction): every trade
    # pays commission + entry-side spread (aggressive entry, always); a FILLED passive exit pays NO
    # additional spread (a resting order fills at its own price, by construction); an unfilled
    # FALLBACK trade exits aggressively too, paying the exit-side spread as well -- the real cost
    # asymmetry a passive-exit design is specifically trying to capture.
    low_net_pnls = None
    for level, commission in COST_LEVELS_ROUND_TRIP.items():
        net_pnls = []
        for t in all_trades:
            cost = commission + ENTRY_SPREAD_COST + (0.0 if t["filled"] else ENTRY_SPREAD_COST)
            net_pnls.append(t["raw_pnl"] - cost)
        net_mean = sum(net_pnls) / len(net_pnls)
        print(f"  {level} (commission={commission}pt): net mean={net_mean:+.4f}pt -> "
              f"{'CLEARS (net positive)' if net_mean > 0 else 'does not clear'}")
        if level == "LOW":
            low_net_pnls = net_pnls

    print("\nDiagnostic-critical, Discovery-phase per RESEARCH_RULES.md 0.20. See "
          "reports/PHASE5_HYPOTHESIS_MM_RESULTS.md for the full pre-registered decision rule and disposition.")

    trial = log_trial(
        hypothesis_id="H_MM_h1_passive_exit_cost_model",
        description="Idea #1-refined (post-touch thick-level fade) passive-exit cost-model variant: "
                    "aggressive entry unchanged, exit via a passive order tracked by PassiveFillSimulator "
                    "(request_join, pessimistic bound), 30s aggressive fallback for non-fills -- the one "
                    "execution combination left open by PHASE5_H1_FULL_ROUND_TRIP_COST_CORRECTION.md",
        parameters={"thin_threshold": THIN_THRESHOLD, "thick_threshold": THICK_THRESHOLD,
                    "trade_size_filter": TRADE_SIZE_FILTER, "post_touch_window_ns": POST_TOUCH_WINDOW_NS,
                    "exit_max_tracking_ns": EXIT_MAX_TRACKING_NS, "cost_level": "LOW"},
        fold_or_split="2020 MBO (7 usable days)",
        phase="5",
        n_bets=len(all_trades),
        sharpe_ratio=None,
        return_series=low_net_pnls,
        return_series_horizon="variable_up_to_30s",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
