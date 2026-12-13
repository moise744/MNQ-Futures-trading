"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.336+)
-- Track B, a genuinely fresh BASE mechanism (not a conditioning cut),
pivoting away from the now-exhausted conditioning-variable levers
(reference-level activity-regime, 0/4; Roll-spread illiquidity, 2/5
partial) per the standing "never stop" instruction.

The classic discretionary "break, retest, continue" pattern -- never
tested as its own two-stage construction in this program. Distinct from
every prior swing-point screen: the original break (v19.6/19.8, MARGINAL
after year-downgrade) tests the break's own immediate forward return; the
reclaim screen (v19.10, MARGINAL) tests what happens when price fully
CROSSES BACK through the broken level (a failure of the break). This
screen tests the THIRD, genuinely distinct outcome: price pulls back to
retest the broken level and HOLDS (does not cross back through it) --
the textbook "successful retest" setup traders use as a higher-confidence
continuation entry.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- a level that gets pulled back to and
DEFENDED (holds as new support/resistance) confirms genuine two-sided
participation validating the break, a higher-confidence continuation
signal than the raw break alone; countertrend fade traders betting on a
failed break are the losing counterparty once the level holds and price
resumes. EXHAUSTION/REVERSAL account -- the retest itself reflects
waning momentum (the break's own energy already spent pushing back to
retest so soon), and a level that merely "holds" on its own is not yet
evidence the break will resume; late continuation-chasers entering on
the retest are the losing counterparty if the level eventually fails on
a later attempt (outside this candidate's own tested window).

Construction: reuses the frozen K=3 fractal swing-structure-break event
population verbatim (v19.6: last_swing_high, last_swing_low, break_dir).
Within a causal RETEST_WINDOW_BARS window after a break, a retest-hold
event fires the first bar whose own low (for an up-break) or high (for a
down-break) comes within TOLERANCE_FRAC of the broken level WITHOUT that
bar's own close crossing back through it (a genuinely causal, real-time-
observable condition -- no forward information used). Forward return
measured from the retest-hold bar's own close, signed onto CONTINUATION
(matching the original break's own direction) and REVERSAL (against it).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth, build_signal, SWING_K

RETEST_WINDOW_BARS = 10
TOLERANCE_FRAC = 0.05  # fraction of the level's own distance from the break bar's own close, as a proxy scale
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_retest_hold_events(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    n = len(df)
    dates = df.index.date
    high = df["high"].to_numpy()
    low = df["low"].to_numpy()
    close = df["close"].to_numpy()
    break_dir = df["break_dir"].to_numpy()
    last_high = df["last_swing_high"].to_numpy()
    last_low = df["last_swing_low"].to_numpy()

    retest_fire = np.zeros(n, dtype=bool)
    retest_dir = np.zeros(n, dtype=int)

    break_idx = np.where(break_dir != 0)[0]
    for i in break_idx:
        d = break_dir[i]
        level = last_high[i] if d == 1 else last_low[i]
        if np.isnan(level):
            continue
        # a reasonable, disclosed tolerance scale: the break bar's own distance from the level itself
        dist = abs(close[i] - level)
        if dist <= 0:
            continue
        tol = max(dist * TOLERANCE_FRAC, 0.25)  # small floor to avoid a degenerately tiny tolerance
        found = False
        for j in range(i + 1, min(i + 1 + RETEST_WINDOW_BARS, n)):
            if dates[j] != dates[i]:
                break  # do not carry a retest search across a session boundary
            if d == 1:
                # up-break: retest = low comes back within tol of the level, close does NOT cross back below it
                if low[j] <= level + tol and close[j] > level:
                    retest_fire[j] = True
                    retest_dir[j] = 1
                    found = True
                    break
                if close[j] <= level:
                    break  # the level already failed (reclaimed) before a genuine hold retest -- stop searching
            else:
                if high[j] >= level - tol and close[j] < level:
                    retest_fire[j] = True
                    retest_dir[j] = -1
                    found = True
                    break
                if close[j] >= level:
                    break
        if not found:
            continue

    df["retest_fire"] = retest_fire
    df["retest_dir"] = retest_dir
    log_close = np.log(df["close"])
    for h in FORWARD_HORIZONS_MIN:
        df[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return df


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["retest_fire"] & (df["retest_dir"] != 0)]
    print(f"  n retest-hold events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (matches original break)", 1), ("REVERSAL (against original break)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["retest_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print(f"Building swing-structure-break signal (K={SWING_K}) and retest-hold events...")
    sig = build_signal(rth)
    sig = find_retest_hold_events(sig)
    n_events = int(sig["retest_fire"].sum())
    print(f"Total retest-hold events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The classic 'break, retest, continue' pattern -- never tested as its own two-stage")
    print("construction in this program, genuinely distinct from the raw-break and reclaim screens.")


if __name__ == "__main__":
    main()
