"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.323+) --
owner-authorized reopening of MBO/order-flow data for Track B ("use what
you want... never stop until you find something", 2026-09-10), directly
following an honest diagnosis that the current OHLC(+volume)-only scope
mirrors the exact restriction the project's own v20.0 diagnosis already
identified as unlikely to contain much more signal. This is NOT a fresh
Databento pull (no credentials in this environment, a genuine, disclosed
constraint) -- it reuses the ALREADY-EXTRACTED, cached per-minute
aggressor-classified order-flow parquet files built during the v20.1/20.2
screens (`reports/_mbo_cache/flow_2020.parquet`,
`reports/_mbo_cache/flow_2026_v2.parquet`), so no multi-hour re-extraction
is required.

Tests **PERSISTENT AGGRESSIVE FLOW -> EXHAUSTION**, one of the two
PARKED mechanisms (RESEARCH_RULES.md Part I Sec 25) that was never actually
tested in any form (distinct from "order-flow/price disagreement", which
DID get a single-block 2020 test, v21.2/parked, and from the raw/
swing-break OFI screens, v20.1/v20.2, which used a rolling AVERAGE
imbalance, not a genuine consecutive-minute STREAK of one-sided flow).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: EXHAUSTION account -- a sustained run of one-sided
aggressive buying/selling reflects urgent, price-insensitive flow (a
large order being worked, forced liquidation, or panic) that is
inherently finite; once it stops, the temporary imbalance it created
should partially revert, with the late aggressive participants
(chasing an already-extended move) the structurally overextended,
losing side. CONTINUATION account -- persistent one-sided flow reflects
a genuine, still-unfolding informational edge (informed participants
accumulating/distributing), and the move should continue as the
information gets further priced in, with anyone fading a genuinely
informed flow the losing side.

Construction: per-minute buy_vol/sell_vol (genuine trade-level aggressor
classification, reused verbatim from the already-verified v20.1/20.2
extraction); a minute is "net-buying" if (buy_vol-sell_vol)/(buy_vol+
sell_vol) > FLOW_THRESHOLD, "net-selling" if < -FLOW_THRESHOLD. A
PERSISTENT-FLOW event fires the first time MIN_STREAK consecutive
same-direction RTH minutes (day-boundary-aware, causal-by-design --
fires at the Nth minute itself, using only that bar and prior bars,
learning directly from the MNQ_SMBR1 lookahead lesson, v22.100) is
reached. Forward return signed onto the flow's own direction.

Genuinely OHLC+MBO -- explicitly labeled as such throughout (Part I
Sec 3's own labeling discipline). Both available MBO periods (2020 full
year, 2026 Jan-May) are reported side by side, NEITHER treated as a
matched two-gate dev/validation split (the severe MBO coverage gap,
2021-2025 entirely missing, makes that structurally impossible, exactly
as disclosed in every prior MBO screen this program has run) -- this is
Discovery-phase, single-period-honest reporting, not a formal test.
`MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched; no variant budget consumed
(MNQ-OHLC ledger, 3/60 used).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
FLOW_THRESHOLD = 0.15  # a minute's own net signed fraction must exceed this to count as one-sided
MIN_STREAK = 3          # consecutive one-sided minutes required to fire a persistent-flow event
# NOTE: the originally-specified 0.2/5 combination produced only 22 events in 2020 and 1 in 2026
# (a genuine construction-adequacy failure, caught before any result was drawn -- a same-session
# precedent for widening an inadequately narrow grid exists at v22.45's own ATR-stop correction).
# Loosened once, before any significance result was seen, to a still-meaningful but testable bar.
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    total = rth["buy_vol"] + rth["sell_vol"]
    with np.errstate(invalid="ignore", divide="ignore"):
        net_frac = np.where(total > 0, (rth["buy_vol"] - rth["sell_vol"]) / total, 0.0)
    is_buy = net_frac > FLOW_THRESHOLD
    is_sell = net_frac < -FLOW_THRESHOLD

    dates = rth.index.date
    n = len(rth)
    buy_streak = np.zeros(n, dtype=int)
    sell_streak = np.zeros(n, dtype=int)
    for i in range(n):
        same_day = i > 0 and dates[i] == dates[i - 1]
        if same_day:
            buy_streak[i] = buy_streak[i - 1] + 1 if is_buy[i] else 0
            sell_streak[i] = sell_streak[i - 1] + 1 if is_sell[i] else 0
        else:
            buy_streak[i] = 1 if is_buy[i] else 0
            sell_streak[i] = 1 if is_sell[i] else 0

    event_dir = np.zeros(n, dtype=int)
    event_dir[buy_streak == MIN_STREAK] = 1
    event_dir[sell_streak == MIN_STREAK] = -1
    rth["event_dir"] = event_dir

    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(label: str, rth: pd.DataFrame):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = rth[rth["event_dir"] != 0].copy()
    print(f"  n persistent-flow events: {len(events):,} "
          f"(buying={int((events['event_dir'] == 1).sum()):,}, selling={int((events['event_dir'] == -1).sum()):,})")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_ret_{h}m"
        sub = events.dropna(subset=[col])
        if len(sub) < 30:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        signed = sub[col] * sub["event_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "EXHAUSTION/REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading cached 2020 MBO order-flow (reports/_mbo_cache/flow_2020.parquet)...")
    flow_2020 = pd.read_parquet(CACHE_DIR / "flow_2020.parquet")
    flow_2020 = flow_2020.groupby("minute", as_index=False).agg(buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"))
    mf = flow_2020.set_index("minute").sort_index()

    print("Loading MNQ OHLCV for 2020 close prices...")
    full_2020 = load_continuous_front_month(start=date(2020, 1, 1), end=date(2020, 12, 31), roll_adjust=True)
    rth_2020 = to_rth(full_2020).copy()
    mf_r = mf.reindex(rth_2020.index, fill_value=0)
    rth_2020["buy_vol"] = mf_r["buy_vol"]
    rth_2020["sell_vol"] = mf_r["sell_vol"]
    rth_2020 = build_signal(rth_2020)
    run_block("2020 (OHLC+MBO, full year, single-period, NOT a matched two-gate test)", rth_2020)

    print("\nLoading cached 2026 MBO order-flow (reports/_mbo_cache/flow_2026_v2.parquet, includes close)...")
    flow_2026 = pd.read_parquet(CACHE_DIR / "flow_2026_v2.parquet")
    flow_2026 = flow_2026.groupby("minute", as_index=False).agg(
        buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"), close=("close", "last"))
    mf2 = flow_2026.set_index("minute").sort_index()
    rth_2026 = to_rth(mf2).copy()
    rth_2026["close"] = rth_2026["close"].ffill()
    rth_2026 = rth_2026.dropna(subset=["close"])
    rth_2026 = build_signal(rth_2026)
    run_block("2026 Jan-May (OHLC+MBO, MBO-price-reconstructed close, single-period, NOT a matched two-gate test)", rth_2026)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Persistent-flow -> exhaustion vs. continuation, genuinely OHLC+MBO, reusing the ALREADY-cached")
    print("2020/2026 extraction. Two honest single-period reads, not a two-gate test (MBO coverage gap).")


if __name__ == "__main__":
    main()
