"""XAU/USD track (RESEARCH_RULES.md v22.372+) -- cross-instrument test of the
overnight-session SWING-POINT-DENSITY magnitude classifier just
validated on MNQ (v22.372, decisive two-gate pass, 5/6-year replication)
-- does the pre-New-York-session (Tokyo + London combined, mirroring
v22.186's own already-validated construction) swing-point density
predict NY-session realized volatility, and separately, does it
discriminate continuation/reversal of the pre-NY session's own net
direction into NY? Built and parameterized independently, no assumption
the MNQ result transfers (Part I Sec 2/22).

Genuinely distinct from every prior XAU/USD session construction:
Asian-range/London-breakout (`XAUUSD_ARLB1`, a LEVEL test, entirely
frozen and untouched); pre-NY RANGE magnitude (v22.186, a single scalar
per period); Asian-range/London-volatility (v22.73, NULL, a different
session pair and target). None count directional turning points within
the pre-NY window.

Two questions, both tested with equal seriousness (Part I Sec 6):
Question A (magnitude) -- CHOPPY pre-NY (many swing points) predicts a
LARGER or SMALLER NY realized-volatility session; Question B
(direction) -- does swing density discriminate whether NY continues or
reverses the pre-NY session's own net (open-to-close) direction.

Construction: `session_label` (already-established infrastructure)
identifies Tokyo/London/NY bars per UTC calendar date (already verified,
v22.67, that Tokyo and London sessions fall on the same UTC date);
K=3 fractal swing-point count computed on all Tokyo+London-labeled bars
that date, normalized by bar count into "swing density"; NY realized
volatility = std of 1-min log returns among that date's own NY-labeled
bars; NY signed return = log(NY close) - log(NY open), tested against
the sign of the pre-NY session's own net (open-to-close) return.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range

K = 3
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def count_swing_points(highs: np.ndarray, lows: np.ndarray) -> int:
    n = len(highs)
    if n < 2 * K + 1:
        return 0
    count = 0
    for i in range(K, n - K):
        window_h = highs[i - K:i + K + 1]
        window_l = lows[i - K:i + K + 1]
        if highs[i] == window_h.max() and highs[i] > window_h[np.arange(len(window_h)) != K].max():
            count += 1
        elif lows[i] == window_l.min() and lows[i] < window_l[np.arange(len(window_l)) != K].min():
            count += 1
    return count


def build_daily_panel(full: pd.DataFrame) -> pd.DataFrame:
    """CORRECTED per the v22.373 critical lookahead-bug discovery: a given
    UTC calendar date's own "tokyo"-labeled residual fragment (session_label's
    own "NY wins overlap" convention truncates it to ~UTC 22:00-23:59) occurs
    CHRONOLOGICALLY AFTER that SAME date's own "new_york" session has already
    closed -- using it as part of "pre-NY" for that same date is a lookahead
    bug (verified: 100% of such same-date pairings fail a direct timestamp-
    ordering check). The genuinely preceding Asian session for a given date
    D's own London/NY cycle is tokyo(D-1), which is combined here with
    london(D) (already correctly same-date, since london chronologically
    precedes new_york on the same UTC date)."""
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date

    tokyo = full[full["session"] == "tokyo"].sort_values("timestamp").copy()
    tokyo["utc_date"] = [d + pd.Timedelta(days=1) for d in tokyo["utc_date"]]  # shift to the date whose London it precedes
    london = full[full["session"] == "london"].sort_values("timestamp")
    pre_ny = pd.concat([tokyo, london]).sort_values("timestamp")

    rows = []
    for d, g in pre_ny.groupby("utc_date"):
        if len(g) < 2 * K + 1:
            continue
        swing_count = count_swing_points(g["high"].to_numpy(), g["low"].to_numpy())
        rows.append({
            "utc_date": d, "swing_density": swing_count / len(g),
            "pre_ny_ret": np.log(g["close"].iloc[-1]) - np.log(g["open"].iloc[0]),
        })
    pre_ny_panel = pd.DataFrame(rows).set_index("utc_date")

    ny = full[full["session"] == "new_york"].sort_values("timestamp").copy()
    ny_grp = ny.groupby("utc_date")
    ny["log_ret"] = np.log(ny["close"]).diff()
    ny_rv = ny.groupby("utc_date")["log_ret"].std()
    ny_ret = ny_grp.apply(lambda g: np.log(g["close"].iloc[-1]) - np.log(g["open"].iloc[0]))

    panel = pre_ny_panel.join(pd.DataFrame({"ny_rv": ny_rv, "ny_ret": ny_ret}), how="inner")
    panel.index = pd.to_datetime(panel.index)
    return panel.sort_index()


def run_question_a(block: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label} -- QUESTION A (magnitude): swing density -> NY realized volatility")
    print("=" * 90)
    terciles = block["swing_density"].quantile([1 / 3, 2 / 3])
    low = block[block["swing_density"] <= terciles.iloc[0]]
    high = block[block["swing_density"] > terciles.iloc[1]]
    print(f"  n LOW-density: {len(low):,}, n HIGH-density: {len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return
    res = block_bootstrap_difference(high["ny_rv"].dropna().tolist(), low["ny_rv"].dropna().tolist(),
                                      block_size_a=5, block_size_b=5, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  LOW mean NY RV: {low['ny_rv'].mean():.6f}, HIGH mean NY RV: {high['ny_rv'].mean():.6f}, "
          f"diff={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def run_question_b(block: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label} -- QUESTION B (direction): swing density -> continuation/reversal of pre-NY direction")
    print("=" * 90)
    terciles = block["swing_density"].quantile([1 / 3, 2 / 3])
    low = block[block["swing_density"] <= terciles.iloc[0]]
    high = block[block["swing_density"] > terciles.iloc[1]]
    for name, sub in [("LOW-density", low), ("HIGH-density", high)]:
        s = sub[sub["pre_ny_ret"] != 0].dropna(subset=["ny_ret"])
        if len(s) < 15:
            print(f"  {name}: too few obs, skipping")
            continue
        signed = (s["ny_ret"] * np.sign(s["pre_ny_ret"])).tolist()
        res = block_bootstrap_mean(signed, block_size=5, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {name}: n={len(s):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute corpus (2019-2026)...")
    full = load_range("2019-01-01", "2026-08-31")
    print("Building daily panel with pre-NY (Tokyo+London) K=3 swing-point density...")
    panel = build_daily_panel(full)
    print(f"Total usable days: {len(panel):,}")

    dev = panel[(panel.index >= DEV_START) & (panel.index <= DEV_END)]
    val = panel[(panel.index >= VAL_START) & (panel.index <= VAL_END)]

    run_question_a(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_question_a(val, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_question_b(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_question_b(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Cross-instrument test of the overnight/pre-session swing-point-density classifier just")
    print("validated on MNQ (v22.372) -- built fresh on XAU/USD, no assumption of transfer.")


if __name__ == "__main__":
    main()
