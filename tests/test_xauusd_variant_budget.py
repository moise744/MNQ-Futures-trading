"""Regression coverage for engine/xauusd_variant_budget.py -- mirrors
tests/test_variant_budget.py's own coverage of the MNQ module exactly,
since the two are deliberately parallel, independently-logged trackers
(RESEARCH_RULES.md 0.8). This module had no test coverage at all before this file
was added (a gap noted while adding `load_pnl_trials` to both modules,
filled here as a separate, self-contained engineering pass).
"""
import engine.xauusd_variant_budget as vb


def test_log_trial_round_trips_through_the_log_file(tmp_path, monkeypatch):
    monkeypatch.setattr(vb, "LOG_PATH", tmp_path / "xauusd_variant_budget_log.jsonl")
    trial = vb.log_trial(
        hypothesis_id="XAU_H_TEST", description="unit test trial",
        parameters={"x": 1}, fold_or_split="test-fold", phase="5",
        n_bets=10, sharpe_ratio=0.5, return_series=[1.0, -1.0, 2.0],
        return_series_horizon="1_day",
    )
    assert trial.trial_id == 1
    loaded = vb.load_all_trials()
    assert len(loaded) == 1
    assert loaded[0].hypothesis_id == "XAU_H_TEST"
    assert loaded[0].return_series == [1.0, -1.0, 2.0]
    assert loaded[0].return_series_horizon == "1_day"


def test_trial_ids_increment_and_the_log_is_append_only(tmp_path, monkeypatch):
    monkeypatch.setattr(vb, "LOG_PATH", tmp_path / "xauusd_variant_budget_log.jsonl")
    first = vb.log_trial(hypothesis_id="XAU_H_A", description="first")
    second = vb.log_trial(hypothesis_id="XAU_H_B", description="second")
    assert first.trial_id == 1
    assert second.trial_id == 2
    assert vb.cumulative_trial_count() == 2


def test_load_all_trials_returns_empty_list_when_no_log_exists(tmp_path, monkeypatch):
    monkeypatch.setattr(vb, "LOG_PATH", tmp_path / "does_not_exist.jsonl")
    assert vb.load_all_trials() == []
    assert vb.cumulative_trial_count() == 0


def test_load_all_trials_excludes_named_trial_ids_without_touching_the_log(tmp_path, monkeypatch):
    log_path = tmp_path / "xauusd_variant_budget_log.jsonl"
    monkeypatch.setattr(vb, "LOG_PATH", log_path)
    vb.log_trial(hypothesis_id="XAU_H_A", description="genuine")
    vb.log_trial(hypothesis_id="XAU_H_A", description="accidental duplicate")
    vb.log_trial(hypothesis_id="XAU_H_B", description="genuine")

    filtered = vb.load_all_trials(exclude_trial_ids={2})
    assert [t.trial_id for t in filtered] == [1, 3]
    assert vb.cumulative_trial_count(exclude_trial_ids={2}) == 2

    # The log file itself is untouched -- exclusion is read-time only.
    raw = vb.load_all_trials()
    assert len(raw) == 3


def test_budget_status_flags_over_budget_without_treating_it_as_an_error(tmp_path, monkeypatch):
    monkeypatch.setattr(vb, "LOG_PATH", tmp_path / "xauusd_variant_budget_log.jsonl")
    for i in range(3):
        vb.log_trial(hypothesis_id=f"XAU_H_{i}", description="x")
    status = vb.budget_status(declared_budget=2)
    assert status["cumulative_trials"] == 3
    assert status["over_budget"] is True
    assert status["remaining"] == -1


def test_load_pnl_trials_excludes_known_non_pnl_horizons_but_keeps_them_in_the_raw_log(tmp_path, monkeypatch):
    monkeypatch.setattr(vb, "LOG_PATH", tmp_path / "xauusd_variant_budget_log.jsonl")
    vb.log_trial(hypothesis_id="XAU_H_GENUINE", description="real P&L trial",
                  return_series=[1.0, -2.0], return_series_horizon="1_day")
    vb.log_trial(hypothesis_id="XAU_H_VOL_DIFF", description="category-error trial (the H12/H30/H36 instance)",
                  return_series=[0.01, 0.02], return_series_horizon="fomc_pre_post_vol_diff")
    vb.log_trial(hypothesis_id="XAU_H_COT_DIFF", description="second category-error horizon",
                  return_series=[0.03, -0.01], return_series_horizon="cot_pre_post_vol_diff")

    raw = vb.load_all_trials()
    assert len(raw) == 3  # append-only log is never filtered at write time

    pnl_only = vb.load_pnl_trials()
    assert [t.hypothesis_id for t in pnl_only] == ["XAU_H_GENUINE"]


def test_load_pnl_trials_composes_with_exclude_trial_ids(tmp_path, monkeypatch):
    monkeypatch.setattr(vb, "LOG_PATH", tmp_path / "xauusd_variant_budget_log.jsonl")
    vb.log_trial(hypothesis_id="XAU_H_A", description="genuine", return_series=[1.0], return_series_horizon="1_day")
    vb.log_trial(hypothesis_id="XAU_H_A", description="accidental duplicate", return_series=[1.0], return_series_horizon="1_day")
    vb.log_trial(hypothesis_id="XAU_H_VOL_DIFF", description="category error", return_series=[1.0], return_series_horizon="nfp_pre_post_vol_diff")

    filtered = vb.load_pnl_trials(exclude_trial_ids={2})
    assert [t.trial_id for t in filtered] == [1]


def test_xauusd_log_path_is_independent_of_the_mnq_log_path():
    """RESEARCH_RULES.md 0.8: the two tracks' variant budgets are never pooled or
    conflated -- verified here at the module level, not just by convention."""
    import engine.variant_budget as mnq_vb
    assert vb.LOG_PATH != mnq_vb.LOG_PATH
    assert vb.LOG_PATH.name == "xauusd_variant_budget_log.jsonl"
    assert mnq_vb.LOG_PATH.name == "variant_budget_log.jsonl"
