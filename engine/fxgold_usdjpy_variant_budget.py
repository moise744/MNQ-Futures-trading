"""Variant-budget / trial-logging tracker for the FX & XAU/USD track's own
USD/JPY pair specifically (RESEARCH_RULES.md 0.5, 0.7, 0.8, 0.19, 0.24 pt.8).

A deliberately separate module from `engine/variant_budget.py` (MNQ) and
`engine/xauusd_variant_budget.py` (XAU/USD), following the exact same
established precedent those two modules already set for each other: never a
shared/parameterized ledger, specifically so no instrument's trial count is
ever conflated with another's (RESEARCH_RULES.md 0.24 pt.8: "each instrument gets
its own ledger, not one shared FX-track-wide number, so that a finding on
EUR/USD is never accidentally used to justify budget headroom on GBP/USD or
vice versa"). Schema and logic are otherwise identical to the two existing
modules by design (RESEARCH_RULES.md 0.11 -- reuse the proven pattern, don't
reinvent it). A future FX pair (EUR/USD, GBP/USD, etc.) gets its own
analogous module the same way, not a parameter on this one.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parent.parent / "reports" / "fxgold_usdjpy_variant_budget_log.jsonl"


@dataclass(frozen=True)
class Trial:
    trial_id: int
    timestamp_utc: str
    hypothesis_id: str
    description: str
    parameters: dict = field(default_factory=dict)
    fold_or_split: str = ""
    phase: str = ""
    n_bets: int | None = None
    sharpe_ratio: float | None = None
    return_series: list[float] | None = None
    return_series_horizon: str | None = None


def _next_trial_id() -> int:
    if not LOG_PATH.exists():
        return 1
    with open(LOG_PATH, encoding="utf-8") as f:
        lines = [l for l in f if l.strip()]
    return len(lines) + 1


def log_trial(
    hypothesis_id: str,
    description: str,
    parameters: dict | None = None,
    fold_or_split: str = "",
    phase: str = "",
    n_bets: int | None = None,
    sharpe_ratio: float | None = None,
    return_series: list[float] | None = None,
    return_series_horizon: str | None = None,
) -> Trial:
    """Append one trial to the USD/JPY variant-budget log. Every call
    increments the cumulative trial count -- append-only, no undo, exactly
    as the MNQ and XAU/USD trackers work."""
    LOG_PATH.parent.mkdir(exist_ok=True)
    trial = Trial(
        trial_id=_next_trial_id(),
        timestamp_utc=datetime.now(timezone.utc).isoformat(),
        hypothesis_id=hypothesis_id,
        description=description,
        parameters=parameters or {},
        fold_or_split=fold_or_split,
        phase=phase,
        n_bets=n_bets,
        sharpe_ratio=sharpe_ratio,
        return_series=return_series,
        return_series_horizon=return_series_horizon,
    )
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(trial)) + "\n")
    return trial


def load_all_trials(exclude_trial_ids: set[int] | None = None) -> list[Trial]:
    if not LOG_PATH.exists():
        return []
    trials = []
    with open(LOG_PATH, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                trials.append(Trial(**json.loads(line)))
    if exclude_trial_ids:
        trials = [t for t in trials if t.trial_id not in exclude_trial_ids]
    return trials


def cumulative_trial_count(exclude_trial_ids: set[int] | None = None) -> int:
    return len(load_all_trials(exclude_trial_ids=exclude_trial_ids))


def budget_status(declared_budget: int) -> dict:
    n = cumulative_trial_count()
    return {
        "declared_budget": declared_budget,
        "cumulative_trials": n,
        "remaining": declared_budget - n,
        "over_budget": n > declared_budget,
        "note": (
            "Over budget is not a hard stop -- log every trial honestly and report the resulting "
            "deflation, not silently refuse the (n+1)th trial. Exceeding the declared budget is "
            "itself a signal to stop and reconsider selectivity (RESEARCH_RULES.md 0.7)."
        ),
    }
