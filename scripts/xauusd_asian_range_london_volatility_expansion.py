"""XAU/USD track (RESEARCH_RULES.md v22.72+) -- a genuinely fresh, MAGNITUDE-ONLY
(Question A, RESEARCH_RULES.md Sec 6) construction: does a narrower-than-usual
Asian/Tokyo session range predict a LARGER subsequent London-session
realized range -- a session-specific "coiled spring" volatility-
expansion account, distinct from both (a) the already-tested generic
rolling-window range-compression screen (v20.15, a DIRECTIONAL question,
clean NULL after a data-quality fix) and (b) the already-established
Asian-range/London-breakout DIRECTION finding (v22.67-69, which uses the
Asian range as a REFERENCE LEVEL, not as a magnitude/volatility
predictor in its own right).

Reuses the already-tested Fano-factor/clustering-ratio precedent (MNQ's
own v22.1, PROMISING/EXPLORATORY for magnitude) as prior methodological
grounding that volatility-clustering-style magnitude predictions can
carry real, well-replicated signal on this program's own data even when
directional predictions of the same underlying quantity do not -- this
screen asks the analogous magnitude question for XAU/USD's own session
structure specifically.

Mechanism (Question A only -- no directional claim, RESEARCH_RULES.md Sec 6):
a narrow Asian range reflects genuine, unresolved uncertainty/low
activity pending London's own much larger participation -- the
book's own near-critical-Hawkes/clustering account (Bouchaud et al.
2018, already used for MNQ's own v22.1) predicts that a quieter,
lower-activity precursor period is associated with LARGER, not smaller,
forward volatility once activity resumes, the "coiled spring" account
already informally invoked by many discretionary session-based traders.

Construction: NY-session infrastructure not needed -- reuses the
Asian/London session labeling from the breakout screen's own
`build_labeled` verbatim. Asian range = high-low of that UTC date's own
"tokyo"-labeled bars; London realized range = high-low of that SAME
date's own "london"-labeled bars. Asian range terciles computed WITHIN
each block separately (causal in spirit -- a live version would use a
trailing rolling percentile, disclosed here as a simplification since
this is a magnitude-only Discovery-phase screen, not a live signal).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 0/60 used). Split-sample discipline (Part I Sec 10) applied
from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_ranges(full: pd.DataFrame) -> pd.DataFrame:
    tokyo = full[full["session"] == "tokyo"]
    asian_range = (tokyo.groupby("utc_date")["high"].max() - tokyo.groupby("utc_date")["low"].min())

    london = full[full["session"] == "london"]
    london_range = (london.groupby("utc_date")["high"].max() - london.groupby("utc_date")["low"].min())
    # also a volatility measure independent of pure range: std of 1-min log returns within London
    london_logret_std = london.groupby("utc_date")["close"].apply(lambda s: np.log(s).diff().std())

    df = pd.DataFrame({"asian_range": asian_range, "london_range": london_range, "london_vol": london_logret_std}).dropna()
    df.index = pd.to_datetime(df.index)
    return df.sort_index()


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))].copy()
    terc = pd.qcut(block["asian_range"], 3, labels=["narrow", "medium", "wide"])
    block["asian_tercile"] = terc

    narrow = block[block["asian_tercile"] == "narrow"]
    wide = block[block["asian_tercile"] == "wide"]
    print(f"  n narrow-Asian-range days: {len(narrow):,}, n wide-Asian-range days: {len(wide):,}")

    for target in ["london_range", "london_vol"]:
        diff = block_bootstrap_difference(
            narrow[target].tolist(), wide[target].tolist(),
            block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0,
        )
        sig = "SIGNIFICANT" if diff.p_value < 0.05 else "not significant"
        lean = "NARROW Asian -> LARGER London (coiled spring)" if diff.point_estimate < 0 else "NARROW Asian -> SMALLER London"
        print(f"  {target}: narrow_mean={narrow[target].mean():.5f}, wide_mean={wide[target].mean():.5f}, "
              f"diff(narrow-wide)={diff.point_estimate:+.6f}, p={diff.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)
    daily = build_daily_ranges(labeled)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (Question A/magnitude only, not a formal hypothesis)")
    print("=" * 78)
    print("Tests a 'coiled spring' magnitude account: does a narrow Asian range predict a LARGER subsequent")
    print("London range/volatility? Explicitly Question A only -- no directional claim (RESEARCH_RULES.md Sec 6).")


if __name__ == "__main__":
    main()
