"""Phase 5 -- Hypothesis EE: FOMC Statement Text Sentiment -> Statement-to-
Press-Conference Intraday Reaction (14:00-14:30 ET).

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_EE_PREREGISTRATION.md` -- the frozen lexicon
below is copied verbatim from that document, committed to disk BEFORE any
statement text was read by this process. No definition, threshold, or
window boundary may be changed after seeing output.

Reads `data/external_macro/fomc_statements_2020_2023.jsonl` (one JSON
object per meeting: date, scheduled, text, source_method, source_url).
"""
from __future__ import annotations

import json
from datetime import date, datetime, time

import numpy as np
import pandas as pd
import pytz

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
STATEMENTS_PATH = "data/external_macro/fomc_statements_2020_2023.jsonl"

# Frozen lexicon -- copied verbatim from PHASE5_HYPOTHESIS_EE_PREREGISTRATION.md section 3,
# written before any statement text was read by this process.
HAWKISH_TERMS = [
    "raise", "raising", "increase the target range", "additional firming", "further tightening",
    "restrictive", "elevated inflation", "persistently high", "vigilant", "upside risks to inflation",
    "firming", "hike", "hikes",
]
DOVISH_TERMS = [
    "lower", "lowering", "decrease the target range", "accommodative", "patient", "gradual",
    "downside risks", "soften", "softening", "ample accommodation", "support the economy", "cut", "cuts",
]

ET = pytz.timezone("America/New_York")


def sentiment_score(text: str) -> float | None:
    if not text:
        return None
    lower = text.lower()
    n_words = len(lower.split())
    if n_words == 0:
        return None
    hawk = sum(lower.count(t) for t in HAWKISH_TERMS)
    dove = sum(lower.count(t) for t in DOVISH_TERMS)
    return (hawk - dove) / n_words


def main():
    print(f"Loading FOMC statements from {STATEMENTS_PATH}...")
    records = []
    with open(STATEMENTS_PATH, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                records.append(json.loads(line))
    df = pd.DataFrame(records)
    print(f"Loaded {len(df)} statement records "
          f"({(df['scheduled'] == True).sum()} scheduled, {(df['scheduled'] == False).sum()} unscheduled)")

    scheduled = df[df["scheduled"] == True].copy()
    missing_text = scheduled["text"].isna().sum()
    print(f"Scheduled meetings: {len(scheduled)}; missing text: {missing_text}")
    scheduled = scheduled.dropna(subset=["text"])

    scheduled["sentiment"] = scheduled["text"].apply(sentiment_score)
    scheduled = scheduled.dropna(subset=["sentiment"])
    print(f"Scheduled meetings with a computed sentiment score: {len(scheduled)}")
    n_zero = (scheduled["sentiment"] == 0).sum()
    print(f"Zero-sentiment (excluded from primary test): {n_zero}")

    print("\nLoading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    ny_index = minute.index.tz_convert("America/New_York")
    minute = minute.copy()
    minute["ny_date"] = ny_index.date
    minute["ny_time"] = ny_index.time

    T_PRE = time(14, 0)
    T_POST = time(14, 30)

    results = []
    for _, row in scheduled.iterrows():
        d = date.fromisoformat(row["date"])
        day_bars = minute[minute["ny_date"] == d]
        if len(day_bars) == 0:
            print(f"  SKIP {d}: no bars found for this date")
            continue
        pre_bars = day_bars[day_bars["ny_time"] < T_PRE]
        post_bars = day_bars[day_bars["ny_time"] < T_POST]
        if len(pre_bars) == 0 or len(post_bars) == 0:
            print(f"  SKIP {d}: insufficient bars around 14:00-14:30 ET")
            continue
        pre_price = pre_bars["close"].iloc[-1]
        post_price = post_bars["close"].iloc[-1]
        reaction = post_price - pre_price
        results.append({"date": d, "sentiment": row["sentiment"], "reaction": reaction})

    res_df = pd.DataFrame(results)
    print(f"\nMatched meetings with a valid 14:00-14:30 ET reaction: {len(res_df)}")

    nonzero = res_df[res_df["sentiment"] != 0].copy()
    nonzero["aligned"] = np.sign(-nonzero["sentiment"]) * nonzero["reaction"]
    print(f"Non-zero-sentiment meetings (primary test sample): {len(nonzero)}")

    result = block_bootstrap_mean(nonzero["aligned"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = result.p_value < ALPHA and result.point_estimate > 0
    material = result.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS EE RESULT: FOMC statement sentiment -> 14:00-14:30 ET reaction")
    print("=" * 78)
    print(f"n={len(nonzero)}, mean(aligned)={result.point_estimate:+.2f} pts, p={result.p_value:.4f}, "
          f"CI=[{result.ci_low:+.2f},{result.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_EE {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Per-meeting detail ===")
    for _, r in res_df.sort_values("date").iterrows():
        print(f"  {r['date']}: sentiment={r['sentiment']:+.5f}, reaction={r['reaction']:+.2f}pt")

    trial = log_trial(
        hypothesis_id="H_EE_fomc_statement_sentiment",
        description="Frozen hawkish/dovish lexicon score of FOMC statement text predicts the direction of "
                    "MNQ's own 14:00-14:30 ET (statement-to-press-conference) intraday reaction",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA,
                    "window": "14:00-14:30 ET", "n_hawkish_terms": len(HAWKISH_TERMS),
                    "n_dovish_terms": len(DOVISH_TERMS)},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(nonzero),
        sharpe_ratio=None,
        return_series=nonzero["aligned"].tolist(),
        return_series_horizon="30min",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
