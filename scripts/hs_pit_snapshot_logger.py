"""Append-only point-in-time snapshot of the H_S fundamental predictors (owner request: accumulate
as things come, never overwrite, never revise). Each run appends one row per predictor for TODAY:
the value that would have been usable as of today's decision (last observation strictly before
today) plus that observation's own date. Existing rows are never modified, so the log becomes a
genuine out-of-sample record for future re-tests. Refresh the underlying data/external_macro
files first (they are updated by the existing downloaders), then run this script."""
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import pandas as pd
from scripts.hs_fundamental_continuous_partial import levels

OUT = Path(__file__).resolve().parent.parent / "data" / "pit_snapshots" / "hs_fundamentals_pit.csv"


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    today = pd.Timestamp(date.today())
    rows = []
    for k, s in levels().items():
        s = s.dropna(); s = s[s.index < today]
        if len(s):
            rows.append({"snapshot_date": today.date(), "predictor": k, "value": float(s.iloc[-1]), "obs_date": s.index[-1].date()})
    new = pd.DataFrame(rows)
    if OUT.exists():
        old = pd.read_csv(OUT)
        key = set(zip(old.snapshot_date.astype(str), old.predictor))
        new = new[[ (str(a), b) not in key for a, b in zip(new.snapshot_date, new.predictor)]]
        new = pd.concat([old, new], ignore_index=True)
    new.to_csv(OUT, index=False)
    print(f"{len(rows)} predictors snapshotted for {today.date()} -> {OUT} (total rows {len(new)})")

if __name__ == "__main__":
    main()
