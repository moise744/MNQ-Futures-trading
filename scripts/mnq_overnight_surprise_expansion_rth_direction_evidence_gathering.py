"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.382+)
-- Track B, a genuinely fresh DIRECTIONAL (Question B) construction built
on the just-validated overnight range and range-persistence classifiers
(v22.185, v22.382): a "surprise" overnight range expansion -- a night
whose own range is unusually LARGE specifically AFTER a run of unusually
NARROW nights (a genuine break from an established compressed regime,
not merely a large range in isolation) -- and whether the overnight
session's own net (open-to-close) direction during that surprise
predicts RTH's own direction.

Distinct from every prior surprise/compression-then-expansion construct
this program has run: v22.168 (surprise expansion after COMPRESSION,
built on the 30-minute intraday range-persistence classifier, NULL,
direction-agnostic target) tests a materially finer intraday timescale;
this tests the OVERNIGHT-session timescale specifically, using the
overnight session's own net direction (not merely its magnitude) as the
signal, predicting RTH's own direction as the target -- a genuinely
different pairing never tested before.

CONTINUATION (a genuine surprise reflects a real information shock that
RTH continues to price in) vs. EXHAUSTION/REVERSAL (a surprise breakout
from a compressed regime overshoots on thin overnight liquidity, RTH
corrects it) -- both tested with equal seriousness, direction not
assumed in advance.

Construction: reuses the already-verified overnight-session daily panel
(overnight_ret, rth_ret) from the swing-count screen (v22.372) and the
already-verified overnight_range computation (v22.185) verbatim, merged
by trade date. "Surprise expansion" = overnight_range in the top decile
of a trailing 20-day rolling distribution (causal, shifted) AND the
immediately preceding night's own overnight_range was in the bottom
tercile of that same trailing window -- a genuine break from an
established narrow-range regime, not merely a large range in isolation.
RTH-only entries/exits per Part I Sec 2's hard no-overnight-exposure
requirement; overnight session used only to define the signal per Part I
Sec 19.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_overnight_swing_count_rth_evidence_gathering import build_daily as build_swing_daily
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range

RANGE_WINDOW = 20
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_panel(full: pd.DataFrame) -> pd.DataFrame:
    swing_daily = build_swing_daily(full)
    rth = to_rth(full)
    range_daily = build_daily_overnight_range(full, rth)

    swing_daily.index = pd.to_datetime(swing_daily.index).normalize()
    range_daily.index = pd.to_datetime(range_daily.index).normalize()

    daily = swing_daily[["overnight_ret", "rth_ret"]].join(range_daily[["overnight_range"]], how="inner")
    daily = daily.sort_index()

    # causal trailing distribution of overnight_range, shifted so today's own
    # value never contaminates its own percentile threshold
    daily["trailing_p90"] = daily["overnight_range"].shift(1).rolling(RANGE_WINDOW, min_periods=RANGE_WINDOW).quantile(0.90)
    daily["trailing_p33_prior"] = daily["overnight_range"].shift(2).rolling(RANGE_WINDOW, min_periods=RANGE_WINDOW).quantile(1 / 3)

    daily["is_surprise"] = (
        (daily["overnight_range"] > daily["trailing_p90"]) &
        (daily["overnight_range"].shift(1) < daily["trailing_p33_prior"])
    )
    return daily.dropna(subset=["trailing_p90", "trailing_p33_prior", "overnight_ret", "rth_ret"])


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = daily[daily["is_surprise"]]
    events = events[events["overnight_ret"] != 0]
    print(f"  n surprise-expansion events: {len(events):,}")
    if len(events) < 15:
        print("  too few obs, skipping")
        return
    signed = (events["rth_ret"] * np.sign(events["overnight_ret"])).tolist()
    res = block_bootstrap_mean(signed, block_size=5, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    direction = "CONTINUATION" if res.point_estimate > 0 else "EXHAUSTION/REVERSAL"
    print(f"  mean(signed RTH ret onto overnight surprise direction)={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] -- leans {direction}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)

    print("Building daily panel with overnight surprise-expansion flag...")
    daily = build_panel(full)
    print(f"Total usable trading days: {len(daily):,}")

    dev = daily[(daily.index >= pd.Timestamp(DEV_START)) & (daily.index <= pd.Timestamp(DEV_END))]
    val = daily[(daily.index >= pd.Timestamp(VAL_START)) & (daily.index <= pd.Timestamp(VAL_END))]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Does a surprise overnight range expansion (breaking a compressed regime) predict RTH continuation")
    print("or reversal of the overnight session's own net direction? Question B (direction).")


if __name__ == "__main__":
    main()
