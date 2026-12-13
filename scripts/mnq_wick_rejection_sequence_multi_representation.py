"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.316+) --
Alternative-sampling directional discovery track for MNQ. Mechanism
family #3: SEQUENCE / PRICE-PATH STRUCTURE, tested identically across
all four representations (1-minute time bars, causal volume bars,
causal dollar bars, causal BVC-imbalance bars) in a single run, per the
owner's own explicit instruction: representation is part of the
registered hypothesis, not chosen after seeing results.

Genuinely distinct from every prior single-bar wick-geometry screen in
this program (rejection candle, v19.3, NULL; two-sided rejection,
v22.279/280, NULL) -- those all test ONE bar's own wick in isolation.
This tests a SEQUENCE: a RUN of consecutive bars each independently
showing a one-sided rejection wick on the SAME side, REGARDLESS of each
bar's own body/close direction -- a genuine price-PATH structure (Part
I Sec 5's own explicitly-listed "sequences of candles" family), not a
single-bar pattern repeated.

Named loser, market-behavior mechanism (Part I Sec 13): a RUN of
consecutive bars all showing upper-wick rejection (each bar probes
higher and is pushed back, repeatedly, bar after bar) reflects a
persistent, structural resistance point being tested and failing
repeatedly -- REVERSAL/CONTINUATION-DOWN account: the repeated failure
itself is decisive information, predicting price ultimately turns down.
CONTINUATION-UP ("climbing the wall") account: each individual rejection
is shallow and temporary, and the underlying persistent probing itself
reflects genuine, still-unfolding buying pressure that eventually
breaks through. Both tested with equal seriousness; mirror construction
for lower-wick rejection runs (implying the opposite sign convention).

Construction: for each bar, upper_wick_frac = (high - max(open,close))
/ range; lower_wick_frac = (min(open,close) - low) / range. A bar counts
as an "upper rejection" bar if upper_wick_frac >= 0.4 (a substantial,
not merely a majority, wick), independent of its own close direction.
Causal, day-boundary-aware RUN length (never crosses a day boundary);
fires the FIRST time a run of >= MIN_RUN consecutive upper- (or lower-)
rejection bars is completed -- causal-by-design, no forward confirmation
required (learned directly from MNQ_SMBR1's own confirmed lookahead
flaw). Forward return measured in the SAME bar-type's own units (1/3/5
bars forward), signed onto the REVERSAL-predicted direction (down for
an upper-rejection run, up for a lower-rejection run) -- a positive
signed return confirms the reversal account, negative confirms the
continuation ("climbing the wall") account.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered FORMAL hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 3/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely
untouched throughout.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.alt_bars import build_volume_bars, build_dollar_bars, build_bvc_imbalance_bars
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

MIN_RUN = 3
WICK_FRAC_THRESHOLD = 0.4
FORWARD_HORIZONS_BARS = [1, 3, 5]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_wick_sequence_signal(bars: pd.DataFrame) -> pd.DataFrame:
    bars = bars.copy()
    high = bars["high"].to_numpy()
    low = bars["low"].to_numpy()
    open_ = bars["open"].to_numpy()
    close = bars["close"].to_numpy()
    rng = high - low
    upper_wick = high - np.maximum(open_, close)
    lower_wick = np.minimum(open_, close) - low
    with np.errstate(invalid="ignore", divide="ignore"):
        upper_frac = np.where(rng > 0, upper_wick / rng, 0.0)
        lower_frac = np.where(rng > 0, lower_wick / rng, 0.0)
    is_upper_rej = upper_frac >= WICK_FRAC_THRESHOLD
    is_lower_rej = lower_frac >= WICK_FRAC_THRESHOLD

    dates = bars.index.date
    n = len(bars)
    upper_run = np.zeros(n, dtype=int)
    lower_run = np.zeros(n, dtype=int)
    for i in range(n):
        same_day = i > 0 and dates[i] == dates[i - 1]
        if same_day:
            upper_run[i] = upper_run[i - 1] + 1 if is_upper_rej[i] else 0
            lower_run[i] = lower_run[i - 1] + 1 if is_lower_rej[i] else 0
        else:
            upper_run[i] = 1 if is_upper_rej[i] else 0
            lower_run[i] = 1 if is_lower_rej[i] else 0

    upper_event = upper_run == MIN_RUN
    lower_event = lower_run == MIN_RUN
    event_dir = np.zeros(n, dtype=int)  # REVERSAL-predicted direction
    event_dir[upper_event] = -1
    event_dir[lower_event & ~upper_event] = 1  # rare simultaneous (min_run=3 makes this essentially impossible), upper takes priority
    bars["event_dir"] = event_dir

    log_close = np.log(bars["close"])
    for h in FORWARD_HORIZONS_BARS:
        bars[f"fwd_ret_{h}b"] = log_close.shift(-h) - log_close
    return bars


def run_block(df: pd.DataFrame, label: str, unit: str):
    print(f"\n{'-' * 90}\n{label}\n{'-' * 90}")
    events = df[df["event_dir"] != 0].copy()
    upper_g = events[events["event_dir"] == -1]
    lower_g = events[events["event_dir"] == 1]
    print(f"  n wick-rejection-sequence events: {len(events):,} (upper-run/predict-down n={len(upper_g):,}, lower-run/predict-up n={len(lower_g):,})")

    for h in FORWARD_HORIZONS_BARS:
        col = f"fwd_ret_{h}b"
        sub = events.dropna(subset=[col])
        if len(sub) < 30:
            print(f"    horizon={h}{unit}: too few obs (n={len(sub)}), skipping")
            continue
        signed = sub[col] * sub["event_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "REVERSAL (rejection confirmed)" if res.point_estimate > 0 else "CONTINUATION (climbing the wall)"
        print(f"    horizon={h}{unit}: n={len(sub):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def run_representation(rep_name: str, bars: pd.DataFrame, unit: str):
    print(f"\n{'=' * 90}\nREPRESENTATION: {rep_name} (n bars = {len(bars):,})\n{'=' * 90}")
    sig = build_wick_sequence_signal(bars)
    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]
    run_block(dev, f"{rep_name} -- DEVELOPMENT ({DEV_START}..{DEV_END})", unit)
    run_block(val, f"{rep_name} -- VALIDATION ({VAL_START}..{VAL_END})", unit)


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building all four representations (this run tests the IDENTICAL wick-rejection-sequence construction on each)...")
    run_representation("1-MINUTE TIME BARS", rth, "m")

    vbars = build_volume_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("VOLUME BARS", vbars, "b")

    dbars = build_dollar_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("DOLLAR BARS", dbars, "b")

    ibars = build_bvc_imbalance_bars(rth, window_days=20, target_bars_per_day=60)
    run_representation("BVC-IMBALANCE BARS", ibars, "b")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests a SEQUENCE of consecutive one-sided rejection-wick bars (price-path structure),")
    print("identically across all 4 representations -- registered together, no cherry-picking.")


if __name__ == "__main__":
    main()
