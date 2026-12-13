"""Variant-budget / trial-logging tracker for the OHLC-Based Technical Edge
Discovery Program's own MNQ track specifically (RESEARCH_RULES.md v19.0 Part I
Sec 24, Part II Sec II.13, Part III).

A deliberately fresh, separate module from the archived MBO-era MNQ ledger
(`engine/variant_budget.py`, frozen at 195/205, v1-v17 track) and from every
FX Macro Nowcasting pair ledger (`engine/fxgold_*_variant_budget.py`,
frozen) -- following the project's own established precedent that no
instrument's trial count is ever conflated across programs, let alone
across instruments. Starting research under a new program is never itself
a reopening of anything closed under a prior one (RESEARCH_RULES.md Part II
Sec II.13). Schema and logic are otherwise identical by design
(RESEARCH_RULES.md Part II Sec II.8).
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parent.parent / "reports" / "mnq_ohlc_variant_budget_log.jsonl"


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
    """Append one trial to the MNQ OHLC-program variant-budget log.
    Every call increments the cumulative trial count -- append-only, no undo."""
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
            "itself a signal to stop and reconsider selectivity (RESEARCH_RULES.md Part II Sec II.7)."
        ),
    }
