from engine.instruments import (
    DailyOutrightVolume,
    classify_instruments,
    compute_daily_outright_volume,
    is_outright_symbol,
    resolve_front_month_schedule,
)


def test_is_outright_symbol():
    assert is_outright_symbol("MNQH0")
    assert is_outright_symbol("MNQZ1")
    assert not is_outright_symbol("MNQH0-MNQU0")
    assert not is_outright_symbol("MNQU0-MNQZ0")


def test_classify_instruments_matches_known_corpus_symbols(calm_day_file):
    classes = classify_instruments(calm_day_file)
    assert len(classes) > 0
    assert set(classes.values()) <= {"outright", "spread"}
    assert "outright" in classes.values()
    assert "spread" in classes.values()


def test_compute_daily_outright_volume_excludes_spreads(calm_day_file):
    result = compute_daily_outright_volume(calm_day_file)
    assert result.date == "2020-01-02"
    assert len(result.volumes) > 0
    # every key must be an outright per this file's own symbol mapping
    for iid in result.volumes:
        assert is_outright_symbol(result.raw_symbols[iid])
    # on any real trading day at least one outright should show nonzero volume
    assert max(result.volumes.values()) > 0


def test_front_month_schedule_uses_prior_day_volume_not_same_day():
    day1 = DailyOutrightVolume(date="2020-01-01", volumes={100: 5, 200: 50}, raw_symbols={100: "MNQH0", 200: "MNQM0"})
    day2 = DailyOutrightVolume(date="2020-01-02", volumes={100: 500, 200: 1}, raw_symbols={100: "MNQH0", 200: "MNQM0"})
    schedule = resolve_front_month_schedule([day1, day2])
    # day1 has no prior day, so it bootstraps from its own volume
    assert schedule["2020-01-01"] == 200  # 200 had more volume on day1 itself
    # day2's front month must come from day1's volume (200 led on day1),
    # NOT day2's own volume (where 100 actually led) -- this is the
    # no-same-day-hindsight assertion.
    assert schedule["2020-01-02"] == 200


def test_front_month_schedule_handles_empty_prior_day():
    day1 = DailyOutrightVolume(date="2020-01-01", volumes={}, raw_symbols={})
    day2 = DailyOutrightVolume(date="2020-01-02", volumes={100: 10}, raw_symbols={100: "MNQH0"})
    schedule = resolve_front_month_schedule([day1, day2])
    assert schedule["2020-01-01"] is None
    assert schedule["2020-01-02"] is None  # prior (day1) had nothing to go on


def test_front_month_schedule_rebootstraps_across_a_corpus_gap():
    # Regression test for a real bug found by running the resolver over
    # the full corpus (reports/PHASE2_FRONT_MONTH_RESOLVER.md /
    # reports/front_month_schedule.json): the owned corpus jumps directly
    # from 2020-12-31 to 2026-01-02 (RESEARCH_RULES.md 0.20's ~5-year gap). Without
    # gap detection, 2026-01-02 silently inherited 2020's stale volume
    # leader instead of bootstrapping fresh, producing a meaningless
    # "roll transition" at the corpus boundary rather than a real one.
    day_2020 = DailyOutrightVolume(
        date="2020-12-31", volumes={100: 999, 200: 1}, raw_symbols={100: "MNQH1", 200: "MNQZ1"}
    )
    day_2026 = DailyOutrightVolume(
        date="2026-01-02", volumes={300: 5, 400: 500}, raw_symbols={300: "MNQZ5", 400: "MNQH6"}
    )
    schedule = resolve_front_month_schedule([day_2020, day_2026])
    assert schedule["2020-12-31"] == 100  # unaffected: bootstraps from its own volume (first day overall)
    # 2026-01-02 must bootstrap from ITS OWN volume (400 led that day),
    # not from 2020-12-31's leader (100) which isn't even a valid
    # instrument_id in the 2026 block.
    assert schedule["2026-01-02"] == 400


def test_front_month_schedule_small_gap_still_uses_prior_day():
    # a 3-day gap (e.g. over a long weekend) must NOT trigger a re-bootstrap
    day1 = DailyOutrightVolume(date="2020-01-02", volumes={100: 500, 200: 1}, raw_symbols={100: "MNQH0", 200: "MNQM0"})
    day2 = DailyOutrightVolume(date="2020-01-05", volumes={100: 1, 200: 500}, raw_symbols={100: "MNQH0", 200: "MNQM0"})
    schedule = resolve_front_month_schedule([day1, day2], max_gap_days=5)
    assert schedule["2020-01-05"] == 100  # from day1's volume, not day2's own
