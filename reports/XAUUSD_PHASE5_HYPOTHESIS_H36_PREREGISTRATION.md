# XAU/USD Phase 5 — Hypothesis H36 Pre-Registration: Pre/Post-COT-Release Volatility Regime

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/xauusd_phase5_h36_cot_release_vol_regime.py` is run.

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

A third generalization of the scheduled-information-arrival compression-then-expansion pattern already found
twice on this track: H12 (FOMC statement releases, 14:00 ET) and H30 (NFP releases, 8:30 ET) both showed a
statistically decisive volatility jump immediately following a scheduled macro release, relative to the same
clock-time window on non-event days. The CFTC's weekly Commitments of Traders (COT) report — showing aggregate
positioning by trader category, including the Managed Money category this track's own H26/H34 already used —
has been released every Friday at 15:30 ET for many years. Named loser: participants holding positions based on
stale positioning assumptions get repriced as the market digests the new report, consistent with the same
information-arrival mechanism already twice confirmed on this track.

**Genuinely different in kind from H26/H34** (which tested the report's own *content* — positioning level and
week-over-week change — as a forward-return predictor): this hypothesis tests only the *release event itself* as
a volatility-regime trigger, exactly parallel to H12/H30's own construction, not the positioning data.

**A real, disclosed confound this construction cannot fully separate**: unlike FOMC/NFP (which occur on specific
calendar dates that vary month to month, cleanly isolable from "just being a particular weekday"), COT is
released on *every* Friday — so this test cannot fully distinguish a COT-release-specific effect from a generic
Friday-afternoon effect (pre-weekend risk reduction, weekly options-related flow, or other Friday-specific
behavior unrelated to the COT report itself). This is stated plainly, not glossed over: a positive result here is
evidence of *a* Friday-afternoon volatility regime shift, not unambiguous proof the COT report itself causes it.

## 2. Construction, fixed in advance

- **Data**: XAU/USD 1-minute Dukascopy corpus, 2008-01-01 to 2018-12-31 — identical sample window to H12/H30, for
  direct comparability and reusing this track's own already-established reasoning for excluding the noisier,
  higher-flat-bar-percentage 2003–2007 era.
- **Session time**: `to_session_time(df, "America/New_York")`, identical to H12/H30.
- **Pre-window**: 14:30–15:30 ET realized volatility (std of 1-min log returns), per calendar day.
- **Post-window**: 15:30–16:30 ET realized volatility, per calendar day. (Symmetric 1-hour windows centered on
  the 15:30 ET release, matching H12's own 1-hour-pre/1-hour-post structure around its 14:00 ET event time.)
- **Event definition**: `is_friday` = calendar day is a Friday (COT is released weekly, every Friday — no
  separate release-date list is needed or exists the way FOMC/NFP required one).
- **Diff-in-diff**: `(post_vol − pre_vol on Fridays)` vs. `(post_vol − pre_vol on Monday–Thursday)`, identical
  statistical structure to H12/H30.

## 3. Statistical test

- `block_bootstrap_difference`, block_size_a=3 (Friday group), block_size_b=5 (weekday group), n_bootstrap=2000,
  seed=0 — identical parameters to H12 for direct methodological comparability.
- **Decision rule, fixed, sign-gated exactly like H12/H30**: SUPPORTED (descriptive only) iff `p < 0.05` AND
  diff-in-diff `> 0` (post-event vol rises more on Fridays than the weekday baseline). Otherwise FALSIFIED.

## 4. Evidentiary status, stated up front (identical caveat to H12/H30)

**This hypothesis, even if SUPPORTED, is descriptive only — not a Category B/C edge.** The logged statistic is a
volatility-difference, not a return series; this project owns no options data to monetize a pure volatility view.
If supported, it strengthens the case that scheduled-information-arrival vol compression-then-expansion is a
general market-microstructure phenomenon (now tested on FOMC, NFP, and a weekly recurring report) — a Discovery
Phase-1 mechanism-confirmation, not a new tradable candidate. This is disclosed before the result is seen, not
after, precisely to avoid the temptation to reframe a "merely confirmatory" result as more than it is.

## 5. Variant budget

XAU/USD trial 36 of the 50-trial budget (15 remaining before this trial; 14 after). Logged via `log_trial()`
regardless of outcome.
