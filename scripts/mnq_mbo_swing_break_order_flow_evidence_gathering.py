"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) -- an
OHLC+MBO conditional screen, independently motivated (NOT a rescue of the raw
order-flow-imbalance null in mnq_mbo_intraday_order_flow_imbalance_evidence_
gathering.py, per Part II Sec II.2/Part I Sec 12).

Question: at the moment of an already-studied MNQ swing-structure break
(Phase B screen 1, RESEARCH_RULES.md v19.6-v19.8 -- MARGINAL after replication,
reclaim/fade-leaning, effect concentrated in 2020), does the AGGRESSOR-SIDE
ORDER FLOW accompanying the break predict whether the break continues or
reverts? This is a genuinely distinct hypothesis from the raw OFI screen
(v20.1, NULL): that screen asked whether flow imbalance predicts direction
UNCONDITIONALLY; this asks whether flow imbalance explains the OUTCOME of an
already-identified price-structure event, which is exactly the kind of
OHLC+MBO combination v20.0's own "be dynamic" instruction and Part I Sec 3
were written to enable.

Mechanism, named loser (Part II Sec II.6): a swing-structure break
accompanied by genuine aggressive volume IN THE BREAK'S OWN DIRECTION
reflects real conviction -- informed/momentum participants pushing through
the level, with countertrend traders positioned for the old (now broken)
structure the losing side (BREAK-CONTINUATION). A break that occurs on THIN
or OPPOSING aggressor flow (price ticks through the level without matching
aggressive volume backing it) is more consistent with a stop-run/liquidity-
grab through a temporarily thin book, with breakout-chasers the losing side
once the level is reclaimed (BREAK-FAILURE/RECLAIM). Both tested, neither
assumed.

Data scope and disclosed limitation: MBO data covers only 2020 (full year)
and Jan-May 2026 (Part I Sec 3 v20.0 labeling: this finding is OHLC+MBO).
This screen runs on 2020 ONLY, using 2020's own real Databento OHLCV bars
(true intrabar high/low) for swing/break detection -- NOT the 2026 MBO-
reconstructed close-only price series, because true intrabar high/low
(needed for the fractal swing-point detection to mean the same thing it did
in the original Phase B screen) is not available for 2026 without a further,
expensive full re-extraction of open/high/low from the MBO trade tape. This
is a genuine, disclosed scope reduction, not a a data-mining choice -- a
future screen could extend to 2026 by re-extracting true OHLC from the MBO
trade tape rather than reusing the last-price-only fallback.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.mnq_phaseB_swing_structure_break_evidence_gathering import (
    build_signal,
    to_rth,
    FORWARD_HORIZONS,
)

CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"
BLOCK_SIZE = 30
OFI_WINDOW_MIN = 3  # synchronous window ending at (including) the break bar itself


def load_2020_flow() -> pd.DataFrame:
    cache_path = CACHE_DIR / "flow_2020.parquet"
    df = pd.read_parquet(cache_path)
    df = df.groupby("minute", as_index=False).agg(
        buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum")
    )
    df["minute"] = pd.to_datetime(df["minute"], utc=True).dt.tz_convert("America/New_York")
    return df.set_index("minute").sort_index()


def main():
    print("=" * 78)
    print("Loading 2020 MNQ OHLCV (real intrabar high/low) for swing-break detection...")
    print("=" * 78)
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth_2020 = rth[(rth.index.date >= pd.Timestamp("2020-01-01").date()) & (rth.index.date <= pd.Timestamp("2020-12-31").date())]
    print(f"  2020 RTH bars: {len(rth_2020):,}")

    sig = build_signal(rth_2020)
    n_up = (sig["break_dir"] == 1).sum()
    n_down = (sig["break_dir"] == -1).sum()
    print(f"  Swing-K=3 breaks in 2020: up={n_up:,}, down={n_down:,}, total={n_up + n_down:,}")

    print("\nLoading cached 2020 MBO per-minute order flow...")
    flow = load_2020_flow()
    flow = flow.reindex(sig.index, fill_value=0)
    total = flow["buy_vol"] + flow["sell_vol"]
    signed = flow["buy_vol"] - flow["sell_vol"]
    # Synchronous (not shifted) rolling window INCLUDING the current bar -- legitimate because we
    # are characterizing the break bar itself, fully known once that bar's own close is observed.
    roll_signed = signed.rolling(OFI_WINDOW_MIN).sum()
    roll_total = total.rolling(OFI_WINDOW_MIN).sum()
    ofi_at_bar = (roll_signed / roll_total.replace(0, np.nan))
    sig["ofi_at_bar"] = ofi_at_bar.reindex(sig.index)

    breaks = sig[sig["break_dir"] != 0].copy()
    breaks["agreement"] = breaks["ofi_at_bar"] * breaks["break_dir"]
    breaks = breaks.dropna(subset=["agreement"])
    print(f"\nBreak bars with valid OFI: {len(breaks):,} / {n_up + n_down:,}")

    print(f"\n{'=' * 78}\n2020 -- order-flow AGREEMENT at break vs. forward signed return (OHLC+MBO)")
    print("=" * 78)
    print("agreement = (aggressor buy-sell imbalance in the break's own 3-min synchronous window)")
    print("            signed onto the break's own direction. Positive = flow backs the break.")
    for h in FORWARD_HORIZONS:
        col = f"fwd_ret_signed_{h}m"
        sub = breaks.dropna(subset=[col, "agreement"])
        if len(sub) < 100:
            print(f"  horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        res = block_bootstrap_correlation(
            sub["agreement"].tolist(), sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0
        )
        interp = "supporting flow -> MORE continuation" if res.point_estimate > 0 else "supporting flow -> MORE reversal"
        sig_str = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], "
              f"p={res.p_value:.4f} [{sig_str}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print(f"\n{'=' * 78}\nSecondary check: median split on |agreement| strength (weak vs. strong flow backing)")
    print("=" * 78)
    for h in FORWARD_HORIZONS:
        col = f"fwd_ret_signed_{h}m"
        sub = breaks.dropna(subset=[col, "agreement"])
        if len(sub) < 200:
            continue
        med = sub["agreement"].median()
        weak = sub[sub["agreement"] <= med][col]
        strong = sub[sub["agreement"] > med][col]
        print(f"  horizon={h}m: weak/negative-agreement mean_signed_ret={weak.mean():+.6f} (n={len(weak):,})  "
              f"vs strong-agreement mean_signed_ret={strong.mean():+.6f} (n={len(strong):,})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+MBO screen (Part I Sec 3, v20.0). Single-block (2020 only) due to a disclosed MBO/true-OHLC")
    print("coverage limitation -- not a two-gate dev/validation test. Any finding here needs an independent")
    print("check (a different year with both real OHLC and MBO, or a re-extracted 2026 true-OHLC series)")
    print("before being treated as more than a single-block Discovery-phase lead.")


if __name__ == "__main__":
    main()
