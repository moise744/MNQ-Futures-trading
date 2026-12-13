"""Phase 5 — statistical power analysis, NOT a new hypothesis test.

Three of six Phase 5 hypotheses (B, D, F) produced directionally-suggestive
but non-significant results, and the same open question has now been
flagged three times without being addressed directly: are these tests
underpowered to detect a real, economically modest effect, or is there
genuinely nothing there? This answers that concretely, using already-
logged, REAL MNQ markout data (from `reports/variant_budget_log.jsonl`) as
the realistic noise distribution -- not a synthetic assumption about
MNQ's volatility.

Method: bootstrap-resample the real noise distribution at each of this
project's three actually-used sample sizes (n=31 like Hypothesis F, n=159
like D, n=352 like A's baseline), inject a range of hypothetical TRUE
effect sizes as a constant shift, and measure what fraction of simulated
trials the existing `block_bootstrap_mean` test actually detects as
significant at alpha=0.05. This is a diagnostic about THIS PROJECT'S OWN
testing methodology, not a trading claim -- no market data assumption is
introduced beyond reusing already-collected, already-published results.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean

REPORTS_DIR_LOG = "reports/variant_budget_log.jsonl"
EFFECT_SIZES = [0, 2, 4, 6, 8, 10, 15, 20, 30]  # MNQ points
N_SIM = 100          # simulation replicates per (n, effect) cell -- bounded for tractability
N_BOOTSTRAP_INNER = 300  # bootstrap draws per simulated significance test -- bounded for tractability
SEED = 0

# (label, trial_id to source noise from, n, block_size) -- n and block_size match the ACTUAL
# hypotheses that produced these sample sizes, so the power estimate is directly relevant to them.
SCENARIOS = [
    ("n=31 (like Hypothesis F)", 8, 31, 2),
    ("n=159 (like Hypothesis D)", 6, 159, 10),
    ("n=352 (like Hypothesis A baseline)", 1, 352, 10),
]


def load_noise(trial_id: int) -> np.ndarray:
    """Returns the trial's return series DEMEANED (its own empirical mean
    subtracted). Bug caught during initial development: none of these real
    trials have a mean-zero return series (they range from +16.5 to +77.5
    points), so resampling them un-demeaned made "true_effect=0" silently
    test against each pool's own historical mean instead of an actual null
    -- confirmed by effect=0 showing 15-64% "detection" instead of the
    expected ~5% (alpha). Demeaning first makes effect=0 correspond to a
    genuine mean-zero data-generating process, and effect=X to a true mean
    of exactly X on top of that, as intended."""
    with open(REPORTS_DIR_LOG) as f:
        for line in f:
            d = json.loads(line)
            if d["trial_id"] == trial_id:
                arr = np.asarray(d["return_series"], dtype=float)
                return arr - arr.mean()
    raise ValueError(f"trial_id {trial_id} not found")


def estimate_power(noise: np.ndarray, n: int, effect: float, block_size: int, rng: np.random.Generator) -> float:
    detections = 0
    for _ in range(N_SIM):
        sample = rng.choice(noise, size=n, replace=True) + effect
        result = block_bootstrap_mean(list(sample), block_size=block_size, n_bootstrap=N_BOOTSTRAP_INNER,
                                       seed=int(rng.integers(0, 1_000_000)))
        if result.significant_at_05:
            detections += 1
    return detections / N_SIM


def main():
    rng = np.random.default_rng(SEED)
    rows = []
    for label, trial_id, n, block_size in SCENARIOS:
        noise = load_noise(trial_id)
        print(f"\n{label}: noise from trial {trial_id}, {len(noise)} real observations, "
              f"std={noise.std():.2f}, resampled to n={n}")
        for effect in EFFECT_SIZES:
            power = estimate_power(noise, n, effect, block_size, rng)
            rows.append({"scenario": label, "n": n, "true_effect_pts": effect, "power": power})
            print(f"  true effect={effect:+.0f} pts -> detected {power:.0%} of the time")

    df = pd.DataFrame(rows)
    df.to_csv("reports/phase5_power_analysis.csv", index=False)

    lines = ["# Phase 5 — Statistical Power Analysis\n",
              "Diagnostic only, not a hypothesis test. See `scripts/phase5_power_analysis.py` for method.\n"]
    for label, _, n, _ in SCENARIOS:
        sub = df[df["scenario"] == label]
        lines.append(f"\n## {label}\n")
        lines.append("| True effect (pts) | Detection rate (power) |")
        lines.append("|---|---|")
        for _, row in sub.iterrows():
            lines.append(f"| {row['true_effect_pts']:+.0f} | {row['power']:.0%} |")

    with open("reports/PHASE5_POWER_ANALYSIS.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("\nWrote reports/PHASE5_POWER_ANALYSIS.md and reports/phase5_power_analysis.csv")


if __name__ == "__main__":
    main()
