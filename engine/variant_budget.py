"""Variant-budget / trial-logging tracker (RESEARCH_RULES.md 0.5, 0.7, 0.8).

RESEARCH_RULES.md 0.5 (unconditional, already-adopted text, not contingent on any
pending proposal): "Every variant tried -- every parameter, every feature
set, every labeling scheme -- is logged against a cumulative trial count
... Where multiple variants are compared, report the deflated Sharpe ratio
and/or an estimate of the probability of backtest overfitting." AFML's
"Third Law of Backtesting" (Ch.14): a result reported without its full
trial history cannot have its false-discovery probability assessed at all.

This tracker records each trial's full return series, not just a summary
Sharpe ratio, so that MLAM Ch.8's ONC-based effective-trial-count/trial-
variance estimation (`PHASE1_KNOWLEDGE_MAP.md` candidates #76-78) CAN be
computed at the end of Phase 10 if that methodology is adopted. **Storing
the full series is a forward-compatible engineering choice, not itself a
commitment to the ONC-clustering methodology** -- that remains one of
`PHASE1_SYNTHESIS.md` §5's proposed RESEARCH_RULES.md edits, awaiting owner
confirmation as of this writing. A plain trial *count* (RESEARCH_RULES.md's
existing, unconditional requirement) is always trivially derivable from
this log regardless of that confirmation, so nothing here is blocked by it.

Persisted as an append-only JSONL file (`reports/variant_budget_log.jsonl`,
one trial per line) so the log survives across sessions and can never be
silently edited or reordered after the fact -- append-only is itself a
safeguard against "modify evaluation criteria after seeing results," not
just a storage convenience.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parent.parent / "reports" / "variant_budget_log.jsonl"


@dataclass(frozen=True)
class Trial:
    trial_id: int
    timestamp_utc: str
    hypothesis_id: str          # traces to a named, pre-registered hypothesis (e.g. "H_entropy_momentum_v1")
    description: str
    parameters: dict = field(default_factory=dict)
    fold_or_split: str = ""      # which corpus split/fold this trial was evaluated on
    phase: str = ""               # "5" | "6" | "7" | "9" | "10" etc.
    n_bets: int | None = None     # AFML Ch.14: "bets," not raw trade count, is the sample-size unit
    sharpe_ratio: float | None = None
    return_series: list[float] | None = None  # per-bet or per-period returns, for later ONC clustering
    return_series_horizon: str | None = None   # which pre-registered horizon this series represents

    # CONVENTION, established 2026-08-02 after `reports/PHASE5_AGGREGATE_DSR_ANALYSIS.md` Section 2 found
    # trials A-L logged an inconsistently-chosen ("10d" / "60m" / "1d" / "30m", no stated principle) single
    # horizon as their return_series. Not fixed retroactively (this log is append-only by design -- editing
    # past entries would violate the exact "don't modify evaluation criteria after seeing results" discipline
    # this log exists to enforce). Fixed going forward, for every trial logged from this point on:
    #   1. `return_series_horizon` MUST be populated, naming the SAME horizon the trial's own pre-registration
    #      designates in advance as its "primary reporting horizon" -- decided before results are seen, not
    #      chosen at logging time by whichever felt natural.
    #   2. A genuine ONC-based effective-trial-count (RESEARCH_RULES.md 0.5's stated ideal, vs. the raw trial count
    #      used as a conservative substitute in the aggregate DSR analysis above) requires TIMESTAMPED return
    #      series to compute pairwise trial correlation. This dataclass does not yet carry timestamps --
    #      adding that is a separate, not-yet-justified schema change, deferred until a real need for
    #      ONC-based deflation (rather than the raw-count conservative substitute) actually arises.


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
    """Append one trial to the variant-budget log. Every call increments
    the cumulative trial count -- there is no "undo" (append-only), by
    design: a trial that produced a disappointing result must still count
    against the budget, exactly as much as one that looked good, or the
    log stops being an honest multiple-comparisons record.

    `return_series_horizon` should name the SAME horizon the trial's own
    pre-registration designates in advance as its primary reporting
    horizon (see the Trial dataclass's convention note) -- required for
    every trial logged from 2026-08-02 onward."""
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


# NON-P&L HORIZON CONVENTION, established 2026-08-14 after `reports/MNQ_VARIANT_BUDGET_DSR_BENCHMARK_
# SECOND_CORRECTION.md` found a SECOND instance (H_BB, a volatility ratio logged as return_series, Sharpe
# +2.4844 -- the single largest contaminant in the whole ledger) of a category error already fixed once
# before (H_V/H_W/H_Z/H_AA, five trials mismeasuring a volatility ratio/difference as trading P&L). Both
# fixes were applied ad hoc, per-script, at DSR-computation time -- never centralized, which is exactly why
# the second instance went unnoticed. This constant exists so no future DSR check has to re-derive this
# list from scratch, and so a newly-discovered instance only needs to be added here ONCE, not hunted down
# in every script that computes a benchmark. If you find a new trial whose `return_series` is not a genuine
# signed, investable P&L series (a ratio, a volatility measure, a difference-in-differences statistic),
# ADD ITS `return_series_horizon` VALUE HERE -- do not silently work around it in just one script.
NON_PNL_HORIZONS: frozenset[str] = frozenset({
    "fomc_pre_post_vol_diff",
    "nfp_pre_post_vol_diff",
    "cpi_pre_post_vol_diff",
    "nvda_earnings_pre_post_vol_diff",
    "closing_premium_ratio_2023",
})


def load_all_trials(exclude_trial_ids: set[int] | None = None) -> list[Trial]:
    """Load every trial from the append-only log, in order.

    `exclude_trial_ids`: trial_ids to omit from the returned list, WITHOUT
    touching the log file itself. Exists for exactly one documented case so
    far -- trial_ids 33-35, three accidental duplicate re-logs of
    Hypothesis A's already-closed arms caused by a diagnostic
    module-invocation check (`reports/PHASE5_HYPOTHESIS_N_RESULTS.md`
    Section 3a). Per this module's own append-only/no-undo design, those
    lines are never deleted from the log (the log's value as an audit trail
    depends on never editing history) -- any analysis that needs the
    genuine, de-duplicated trial set (e.g. cross-trial DSR, which would
    otherwise triple-count Hypothesis A's arms) must filter them out at
    read time instead, explicitly and by name, not silently."""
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


def load_pnl_trials(exclude_trial_ids: set[int] | None = None) -> list[Trial]:
    """`load_all_trials`, additionally filtering out every trial whose
    `return_series_horizon` is in `NON_PNL_HORIZONS` -- the correct trial
    population for any DSR/Sharpe-benchmark computation. Use this instead
    of `load_all_trials` for that purpose; use `load_all_trials` directly
    only when you genuinely want the raw, unfiltered log (e.g. computing
    the plain cumulative trial count for budget tracking, where a non-P&L
    trial still counts against the budget -- it just shouldn't count
    toward a Sharpe-magnitude benchmark)."""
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
            "Over budget is not a hard stop -- RESEARCH_RULES.md's own discipline is to LOG every trial "
            "honestly and report the resulting deflation, not to silently refuse the (n+1)th trial. "
            "Exceeding the declared budget is itself a signal to stop and reconsider selectivity "
            "(RESEARCH_RULES.md 0.7), not a technical limit."
        ),
    }
