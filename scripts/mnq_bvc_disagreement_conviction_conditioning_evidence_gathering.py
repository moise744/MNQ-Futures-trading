"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.370+)
-- Track B, a third genuinely fresh order-flow-proxy sequence angle this
segment: does the MAGNITUDE ("conviction") of the estimated flow behind
a BVC flow-price disagreement event (v22.369, NULL unconditioned)
discriminate the outcome -- a fresh, independently-motivated conditioning
variable, NOT a rescue of the already-closed unconditioned null (Part I
Sec 12): v22.369 found essentially no development-block signal at all in
either direction, so this is a genuinely new question ("does conviction
matter"), not a post-hoc narrowing of a result that already showed
something.

Mechanism, both tested with equal seriousness: HIGH-CONVICTION disagree-
ment (the estimated flow is strongly one-sided despite the printed price
moving the other way -- a large, decisive BVC read) is plausibly a more
genuine signal than a LOW-CONVICTION disagreement (the flow estimate is
barely one-sided, closer to a coin-flip classification of otherwise
two-sided volume) -- so if either the PRICE-WINS or FLOW-WINS account
from v22.369 is real at all, it should concentrate in the HIGH-CONVICTION
subset and be weaker or absent in the LOW-CONVICTION subset. This
mirrors the already-established "conviction bar" (v22.259/267) and
"volume-accelerating momentum burst" (v22.275-276) logic -- a stronger,
more decisive underlying reading is a more informative one -- applied
here to the BVC flow-price-disagreement population specifically.

Construction: reuses v22.369's own exact disagreement-event population
and forward-return construction verbatim (RTH-only, 5-minute
non-overlapping windows, causal BVC buy-fraction). Conviction =
|window_signed_vol| z-scored causally against a trailing 60-trading-day
distribution of |window_signed_vol| (shifted, no lookahead), terciled
within each block. HIGH-conviction and LOW-conviction subsets each
tested for both the PRICE-WINS and FLOW-WINS accounts, both directions,
with equal seriousness, both subsets reported regardless of outcome.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy.stats import norm

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

WINDOW_MIN = 5
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
CONVICTION_WINDOW_DAYS = 60
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_windows(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dP = rth["close"].diff()
    sigma = dP.rolling(50, min_periods=50).std().shift(1)
    z = dP / sigma
    buy_frac = norm.cdf(z.fillna(0))
    rth["signed_vol"] = (2 * buy_frac - 1) * rth["volume"]

    rth["min_in_day"] = rth.groupby("trade_date").cumcount()
    rth["window_id"] = rth["trade_date"].astype(str) + "_" + (rth["min_in_day"] // WINDOW_MIN).astype(str)

    grp = rth.groupby("window_id", sort=False)
    win = grp.agg(
        open=("open", "first"),
        close=("close", "last"),
        signed_vol_sum=("signed_vol", "sum"),
        trade_date=("trade_date", "first"),
    )
    win.index = grp.apply(lambda g: g.index[-1])
    win = win.sort_index()
    win["price_ret"] = np.log(win["close"]) - np.log(win["open"])

    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        win[f"fwd_ret_{h}m"] = win.index.map(fwd)

    # causal daily-average |signed_vol| -> trailing 60-day rolling mean, shifted
    daily_abs = win.groupby("trade_date")["signed_vol_sum"].apply(lambda s: s.abs().mean())
    trailing_scale = daily_abs.rolling(CONVICTION_WINDOW_DAYS, min_periods=CONVICTION_WINDOW_DAYS).mean().shift(1)
    win["conviction"] = win["signed_vol_sum"].abs() / win["trade_date"].map(trailing_scale)
    return win


def build_disagreement_events(win: pd.DataFrame) -> pd.DataFrame:
    price_dir = np.sign(win["price_ret"])
    flow_dir = np.sign(win["signed_vol_sum"])
    disagree = (price_dir != flow_dir) & (price_dir != 0) & (flow_dir != 0)
    events = win[disagree].copy()
    events["price_dir"] = price_dir[disagree]
    events["flow_dir"] = flow_dir[disagree]
    return events.dropna(subset=["conviction"])


def run_subset(sub: pd.DataFrame, label: str):
    print(f"  {label}: n={len(sub):,}")
    if len(sub) < 30:
        print("    too few events, skipping")
        return
    for name, dir_col in [("PRICE-WINS", "price_dir"), ("FLOW-WINS", "flow_dir")]:
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            s = sub.dropna(subset=[col])
            if len(s) < 15:
                continue
            signed = (s[col] * s[dir_col]).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "ns"
            print(f"    {name} h={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def run_block(events: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    print(f"  total disagreement events (with valid conviction): {len(events):,}")
    if len(events) < 90:
        print("  too few events overall, skipping")
        return
    terciles = events["conviction"].quantile([1 / 3, 2 / 3])
    low = events[events["conviction"] <= terciles.iloc[0]]
    mid = events[(events["conviction"] > terciles.iloc[0]) & (events["conviction"] <= terciles.iloc[1])]
    high = events[events["conviction"] > terciles.iloc[1]]
    for name, sub in [("LOW-conviction", low), ("MID-conviction", mid), ("HIGH-conviction", high)]:
        run_subset(sub, name)


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building 5-minute BVC windows and disagreement events with conviction scaling...")
    win = build_windows(rth)
    events = build_disagreement_events(win)
    print(f"Total disagreement events (all periods, valid conviction): {len(events):,}")

    dev = events[(events.index.date >= pd.Timestamp(DEV_START).date()) & (events.index.date <= pd.Timestamp(DEV_END).date())]
    val = events[(events.index.date >= pd.Timestamp(VAL_START).date()) & (events.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Conviction-conditioning of the already-tested BVC flow-price disagreement (v22.369, NULL) --")
    print("a fresh discrimination question, not a rescue of a candidate that already showed a real effect.")


if __name__ == "__main__":
    main()
