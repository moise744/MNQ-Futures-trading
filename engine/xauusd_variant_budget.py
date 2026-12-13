"""Variant-budget / trial-logging tracker for the XAU/USD track (RESEARCH_RULES.md
0.5, 0.7, 0.8, 0.19).

A deliberately separate module from `engine/variant_budget.py`, not a
parameterized/shared one, specifically so the two tracks' trial counts are
never conflated (RESEARCH_RULES.md 0.8: "the two tracks' variant budgets and
effective-trial-count corrections are never pooled together, since they
are answering questions about different instruments"). The MNQ log
(`reports/variant_budget_log.jsonl`) is append-only, already has real
production history, and its own trial_id sequence; touching it to add an
`instrument` field and re-point some calls would risk that history for no
real benefit when a second, independent log file accomplishes the same
separation more safely. Schema and logic are otherwise identical to the
MNQ module by design (RESEARCH_RULES.md 0.11 -- reuse the proven pattern, don't
reinvent it) -- see that module's own docstring for the full design
rationale (append-only, full return-series storage for future ONC-based
effective-trial-count estimation, etc.).
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parent.parent / "reports" / "xauusd_variant_budget_log.jsonl"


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
    """Append one trial to the XAU/USD variant-budget log. Every call
    increments the cumulative trial count -- append-only, no undo, exactly
    as the MNQ tracker works."""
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


# NON-P&L HORIZON CONVENTION, established 2026-08-13 after `reports/XAUUSD_VARIANT_BUDGET_DSR_BENCHMARK_
# CORRECTION.md` found H12/H30/H36 logged a volatility difference-in-differences metric (not a trading
# return series) as their return_series -- the same category error later found a second time on the MNQ
# track's own ledger (H_BB). Fixed ad hoc in the correction report's own diagnostic at the time; centralized
# here so no future DSR check on this track has to re-derive the exclusion list from scratch. If you find a
# new trial whose `return_series` is not a genuine signed, investable P&L series, ADD ITS
# `return_series_horizon` VALUE HERE.
NON_PNL_HORIZONS: frozenset[str] = frozenset({
    "fomc_pre_post_vol_diff",
    "nfp_pre_post_vol_diff",
    "cot_pre_post_vol_diff",
})


def load_pnl_trials(exclude_trial_ids: set[int] | None = None) -> list[Trial]:
    """`load_all_trials`, additionally filtering out every trial whose
    `return_series_horizon` is in `NON_PNL_HORIZONS` -- the correct trial
    population for any DSR/Sharpe-benchmark computation on this track."""
    trials = load_all_trials(exclude_trial_ids=exclude_trial_ids)
    return [t for t in trials if t.return_series_horizon not in NON_PNL_HORIZONS]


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
