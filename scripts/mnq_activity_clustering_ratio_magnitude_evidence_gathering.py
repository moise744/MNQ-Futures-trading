"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.0) --
book-grounded ACTIVE-list direction #2 (Part I Sec 25): an OHLC+volume
**activity-clustering-ratio classifier**, tested as a Question-A-only
(magnitude, not direction -- Part I Sec 6) materiality screen in its own
right, BEFORE any pairing with a directional candidate -- the same
discipline already applied to GEX/VXN (Sec 19) before those series were
ever used as direction predictors.

Book grounding (`books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_
DIRECTIONS.md`, Sec 2 item 6): Bouchaud/Bonart/Donier/Gould Ch. 9 define
the clustering ratio r(tau) = Var[N(t+tau)-N(t)] / E[N(t+tau)-N(t)] for a
point process N(t) counting market events (mid-price changes, market-order
arrivals). r=1 -> Poisson/no clustering; r>1 -> bursty self-excitation
(the empirical finding for real markets, approaching the critical value
r->infinity, i.e. Hawkes branching ratio g_eff->1, as the observation
window widens). We have no message-level event-arrival data (MBO remains
deprioritized, Sec 3/v21.2) -- volume traded per 1-minute bar is used here
as the OHLC-native proxy for "number of underlying events" (the book
itself treats trade-count and volume as interchangeable activity proxies,
Ch. 2 Sec 2.2.4 and Ch. 9's own opening paragraph). The resulting
Var/Mean-of-volume statistic is the discrete-time Fano factor -- the
standard dispersion-index formalization of the same over/under-dispersion
question the book's own r(tau) asks, computed from a quantity (1-minute
volume) genuinely available at OHLC+volume tier.

Two pre-registered tests, both stated before any result is seen (Part II
Sec II.12), reported regardless of outcome:

  (1) PRIMARY -- unconditioned: does the causal, trailing clustering ratio
      CR_t predict near-term forward realized volatility? This is a direct
      replication of the book's own magnitude claim (bursty activity
      precedes/accompanies elevated volatility) using an OHLC+volume-native
      proxy.

  (2) LEVEL-CONTROLLED robustness check: forward realized volatility is
      already known, from this project's own prior work (Phase D
      volatility-regime screens, v19.14/v19.15) and from ordinary
      volatility clustering (GARCH-type persistence), to correlate with
      the recent LEVEL of volume/volatility -- so a naive positive result
      on (1) alone would be a re-derivation of already-known volatility
      persistence, not new information about *clustering* (dispersion)
      specifically. Test (2) removes the vol-level-tercile-conditional
      mean from both CR and the forward target before correlating, to ask
      whether burstiness carries information BEYOND simple level. This is
      the genuinely novel question this screen was built to ask.

Mechanism / market-behavior story (Part I Sec 13, Part II Sec II.6): if
markets operate close to a self-exciting, near-critical regime (Ch. 9),
periods where recent activity has clustered into bursts (high dispersion
at fixed level) plausibly reflect an elevated near-term probability of
further self-excited activity (more bursts begetting more bursts, the
book's own "aftershock" framing) -- distinct from, and not implied by,
merely having traded a lot recently. No named-loser mechanism is claimed
for this screen specifically, because it is explicitly Question A
(magnitude) only, per Sec 6/Sec 16's own required separation of magnitude
from direction; a magnitude-only finding requires no counterparty story.

Budget-free Discovery-phase screen (Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
0/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Data scope: OHLC+volume (Part I Sec 3 labeling
discipline), RTH only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

RTH_START, RTH_END = "09:30", "16:00"
CR_WINDOW_BARS = 30       # trailing window over which Var/Mean-of-volume (the clustering ratio) is computed
MIN_WINDOW_BARS = 30      # require a full window before CR is considered valid (no partial-window bias)
FORWARD_HORIZONS = [5, 10, 15]  # minutes, forward realized-volatility measurement windows
LEVEL_BINS = 3            # terciles for the level-control
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    df["ret_1m"] = df["log_close"].diff(1)

    vol = df["volume"]
    # Causal trailing Var/Mean-of-volume (Fano factor / clustering-ratio proxy), shifted by 1 so the
    # current bar's own volume never contributes to its own classification.
    roll_mean = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).mean().shift(1)
    roll_var = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).var().shift(1)
    df["vol_level"] = roll_mean
    df["clustering_ratio"] = roll_var / roll_mean

    # Forward realized volatility: std of 1-minute log returns over the next H bars (a standard,
    # variogram-consistent magnitude measure, Part I Sec 6's own Question-A framing).
    for h in FORWARD_HORIZONS:
        fwd_std = df["ret_1m"].shift(-1).rolling(h).std().shift(-(h - 1))
        df[f"fwd_vol_{h}m"] = fwd_std

    return df


def level_control_residual(level: pd.Series, target: pd.Series) -> pd.Series:
    """Demean `target` within each tercile of `level` (computed on the same, already-restricted
    sample) -- removes the conditional mean attributable to vol-LEVEL alone, isolating whatever
    remains associated with clustering specifically."""
    bins = pd.qcut(level, LEVEL_BINS, labels=False, duplicates="drop")
    means_by_bin = target.groupby(bins).transform("mean")
    return target - means_by_bin


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    valid = df.dropna(subset=["clustering_ratio", "vol_level"])
    valid = valid[valid["vol_level"] > 0]
    print(f"  n bars total (CR defined): {len(valid):,}")
    print(f"  clustering_ratio: mean={valid['clustering_ratio'].mean():.2f}, "
          f"median={valid['clustering_ratio'].median():.2f}, "
          f"p10={valid['clustering_ratio'].quantile(0.10):.2f}, "
          f"p90={valid['clustering_ratio'].quantile(0.90):.2f}")

    for h in FORWARD_HORIZONS:
        sub = valid.dropna(subset=[f"fwd_vol_{h}m"])
        if len(sub) < 100:
            print(f"  horizon={h}m: too few obs (n={len(sub)}), skipping")
            continue

        # (1) PRIMARY -- unconditioned correlation.
        cr = sub["clustering_ratio"].to_numpy()
        fv = sub[f"fwd_vol_{h}m"].to_numpy()
        res_raw = block_bootstrap_correlation(cr.tolist(), fv.tolist(), block_size=BLOCK_SIZE,
                                               n_bootstrap=3000, seed=0)
        sig_raw = "SIGNIFICANT" if res_raw.p_value < 0.05 else "not significant"
        print(f"  horizon={h}m  (1) PRIMARY unconditioned: n={len(sub):,}, r={res_raw.point_estimate:+.4f}, "
              f"p={res_raw.p_value:.4f} [{sig_raw}], CI=[{res_raw.ci_low:+.4f},{res_raw.ci_high:+.4f}]")

        # (2) LEVEL-CONTROLLED robustness check.
        cr_resid = level_control_residual(sub["vol_level"], sub["clustering_ratio"])
        fv_resid = level_control_residual(sub["vol_level"], sub[f"fwd_vol_{h}m"])
        res_ctrl = block_bootstrap_correlation(cr_resid.tolist(), fv_resid.tolist(), block_size=BLOCK_SIZE,
                                                n_bootstrap=3000, seed=0)
        sig_ctrl = "SIGNIFICANT" if res_ctrl.p_value < 0.05 else "not significant"
        print(f"  horizon={h}m  (2) LEVEL-CONTROLLED (clustering beyond level): "
              f"r={res_ctrl.point_estimate:+.4f}, p={res_ctrl.p_value:.4f} [{sig_ctrl}], "
              f"CI=[{res_ctrl.ci_low:+.4f},{res_ctrl.ci_high:+.4f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Question A (magnitude) only -- per Sec 6/Sec 16, this screen makes no directional claim.")
    print("Two pre-registered tests per horizon per block: (1) primary unconditioned clustering-ratio ->")
    print("forward-vol correlation; (2) level-controlled residual correlation, isolating clustering")
    print("specifically from mere volume/volatility LEVEL persistence (already well-established).")
    print("Split-sample discipline (Part I Sec 10) applies: only described as encouraging if both blocks")
    print("agree in sign and clear significance at the same horizon and test.")


if __name__ == "__main__":
    main()
