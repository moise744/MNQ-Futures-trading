# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis M Results: FOMC Decision-vs-Minutes Magnitude Comparison

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_M_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed in BOTH blocks with a stable point estimate, replicating USD/JPY-S's own directional pattern (unlike the earlier Turnaround Tuesday family)

## Gate 1 — Development block (2011-2021)

87 FOMC decision days, mean |2-day reaction| = 0.008018; 86 corresponding minutes-release days, mean =
0.006539. Difference (decision − minutes) = **+0.001479, p=0.1248**, CI=[−0.000596, +0.003821] — correctly
signed (predicted positive), a genuine near-miss.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

24 FOMC decision days, mean |2-day reaction| = 0.007245; 23 corresponding minutes days, mean = 0.005649.
Difference = **+0.001596, p=0.3400** — correctly signed, and **essentially the same magnitude as the
development block's own** (+0.001479 dev vs. +0.001596 validation, a remarkably stable point estimate), the
smaller validation sample keeping the CI too wide for significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuine cross-pair replication of USD/JPY-S's own directional pattern** — both pairs show a correctly-
signed, power-limited near-miss with a stable-to-strengthening point estimate across blocks. This is a
materially different, and more encouraging, outcome than the Turnaround Tuesday family's own experience earlier
this session (where USD/JPY's own promising pattern failed to replicate on either EUR/USD or GBP/USD). **This
is now the third hypothesis in this track's own FOMC-decision-magnitude family (after USD/JPY-P's FOMC-vs-NFP
and USD/JPY-S's own decision-vs-minutes result) to show a correctly-signed, near-miss-or-better result in both
blocks with a stable or strengthening point estimate** — a genuinely notable cross-hypothesis consistency
specific to FOMC decision-day magnitude comparisons, distinct from the calendar-effect family's own much noisier
experience (E, M, Q, and the Turnaround Tuesday non-replication).

**Disclosed as encouraging but not yet decisive**: two independent pairs (USD/JPY, EUR/USD) both show the
identical qualitative shape for this specific decision-vs-minutes construction — a reasonable basis for treating
the underlying seed #100 intuition as a live, worthwhile candidate for future power-building work (a pooled or
longer-sample test, or individually verifying the computed minutes dates per USD/JPY-S's own §6 disclosure), not
performed this round (RESEARCH_RULES.md 0.7). A GBP/USD replication is named as the natural next step to complete a
three-pair picture for this specific family, mirroring the same discipline already applied to every other
family this session.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=13`. **EUR/USD variant budget: 13 of 40 used, 27
remaining.**
