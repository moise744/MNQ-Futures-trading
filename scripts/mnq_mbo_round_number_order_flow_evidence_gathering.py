"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+) --
an OHLC+MBO screen testing whether TRUE aggressor-side order flow (not
just raw volume) at a round-number price-level crossing explains the
rejection-vs-acceleration outcome better than the earlier pure-volume
variant did. Directly follows up on `MNQ_OHLC_VOLUME_ROUND_NUMBER_
BARRIER_VARIANT_EVIDENCE_GATHERING.md` (RESEARCH_RULES.md v19.26), which tested
raw MNQ volume at round-100 crossings and found the Karpoff (1987)-style
"volume confirms breakout" hypothesis CONTRADICTED (the pure-OHLC screen's
own 15m development significance was concentrated in LOW-volume breaks,
not high-volume). Genuine aggressor-side buy/sell imbalance is a richer,
more direct measure of "who is actually pushing the price through the
level" than raw two-sided volume, which cannot distinguish a level broken
by one-sided aggression from one broken by high two-sided churn.

Reuses the round-number crossing detection verbatim from `mnq_phaseB_
round_number_barrier_evidence_gathering.py` (Part II Sec II.8) and the
order-flow-agreement construction pattern from `mnq_mbo_swing_break_
order_flow_evidence_gathering.py` (v20.2) -- applied to a genuinely
different price-structure event (a fixed round-number level, not a
dynamically-computed swing point).

Data advantage over the earlier MBO screens: both the 2020 (real OHLCV)
AND the 2026 (true-OHLC reconstruction, `flow_2026_true_ohlc.parquet`,
already built for the swing-break replication, v20.2) blocks have genuine
intrabar high/low here, so this is a materially cleaner two-period check
than v20.1's own close-only 2026 proxy.

Mechanism, named loser (Part II Sec II.6): a round-number level broken on
genuine, one-sided aggressor volume (heavy buying lifting the offer
through a round level, or heavy selling hitting the bid through it)
plausibly reflects real conviction pushing through a level known to
attract resting orders -- BARRIER-BREAK-ACCELERATION, with participants
positioned for a bounce the losing side. A level crossed on THIN or
two-sided/balanced flow (price ticking through without one-sided
aggression backing it) is more consistent with a temporary liquidity
gap that reverts -- BARRIER-REJECTION, with breakout-chasers the losing
side. Both tested, neither assumed.

Data scope/labeling (Part I Sec 3): OHLC+MBO. Coverage gap disclosed as in
every other MBO screen this cycle (2020 + Jan-May 2026 only).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from scripts.mnq_phaseB_round_number_barrier_evidence_gathering import build_signal, to_rth, FORWARD_HORIZONS

CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"
RTH_START, RTH_END = "09:30", "16:00"
BLOCK_SIZE = 30
OFI_WINDOW_MIN = 3


def load_2020_flow() -> pd.DataFrame:
    df = pd.read_parquet(CACHE_DIR / "flow_2020.parquet")
    df = df.groupby("minute", as_index=False).agg(buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"))
    df["minute"] = pd.to_datetime(df["minute"], utc=True).dt.tz_convert("America/New_York")
    return df.set_index("minute").sort_index()


def load_2026_true_ohlc() -> pd.DataFrame:
    df = pd.read_parquet(CACHE_DIR / "flow_2026_true_ohlc.parquet")
    df["minute"] = pd.to_datetime(df["minute"], utc=True).dt.tz_convert("America/New_York")
    df = df.groupby("minute", as_index=False).agg(
        open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last"),
        buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"),
    )
    df = df.set_index("minute").sort_index()
    idx_ny = df.index
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    return df.loc[mask]


def analyze(sig: pd.DataFrame, flow: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    n_up = (sig["cross_dir"] == 1).sum()
    n_down = (sig["cross_dir"] == -1).sum()
    print(f"  Round-100 crossings: up={n_up:,}, down={n_down:,}, total={n_up + n_down:,}")

    flow = flow.reindex(sig.index, fill_value=0)
    total = flow["buy_vol"] + flow["sell_vol"]
    signed = flow["buy_vol"] - flow["sell_vol"]
    roll_signed = signed.rolling(OFI_WINDOW_MIN).sum()
    roll_total = total.rolling(OFI_WINDOW_MIN).sum()
    ofi_at_bar = roll_signed / roll_total.replace(0, np.nan)
    sig = sig.copy()
    sig["ofi_at_bar"] = ofi_at_bar.reindex(sig.index)

    crossings = sig[sig["cross_dir"] != 0].copy()
    crossings["agreement"] = crossings["ofi_at_bar"] * crossings["cross_dir"]
    crossings = crossings.dropna(subset=["agreement"])
    print(f"  Crossings with valid OFI: {len(crossings):,}")

    for h in FORWARD_HORIZONS:
        col = f"fwd_ret_signed_{h}m"
        sub = crossings.dropna(subset=[col, "agreement"])
        if len(sub) < 100:
            print(f"    horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue
        res = block_bootstrap_correlation(sub["agreement"].tolist(), sub[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp = "supporting flow -> ACCELERATION" if res.point_estimate > 0 else "supporting flow -> REJECTION"
        sig_str = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], "
              f"p={res.p_value:.4f} [{sig_str}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("Loading 2020 MNQ OHLCV (real intrabar high/low) + cached MBO flow...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth_2020 = rth[(rth.index.date >= pd.Timestamp("2020-01-01").date()) & (rth.index.date <= pd.Timestamp("2020-12-31").date())]
    sig_2020 = build_signal(rth_2020)
    flow_2020 = load_2020_flow()
    analyze(sig_2020, flow_2020, "2020 (OHLC+MBO, real intrabar OHLC)")

    print("\nLoading 2026 true-OHLC MBO reconstruction (open/high/low/close from trade tape)...")
    rth_2026 = load_2026_true_ohlc()
    sig_2026 = build_signal(rth_2026)
    flow_2026 = rth_2026[["buy_vol", "sell_vol"]]
    analyze(sig_2026, flow_2026, "2026 Jan-May (OHLC+MBO, true-OHLC reconstruction, real intrabar OHLC)")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("OHLC+MBO screen (Part I Sec 3). Coverage gap (2021-2025 missing) means this is NOT a matched")
    print("dev/validation split -- both blocks reported independently, both use real intrabar OHLC")
    print("(an advantage over the v20.1 screen's own close-only 2026 proxy). 2020 deserves the same")
    print("skepticism already applied to other 2020-only findings this session.")


if __name__ == "__main__":
    main()
