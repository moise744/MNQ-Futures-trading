# Phase 5 — Hypothesis ZZZZZ Pre-Registration: Total Early Move, Conditioned on Low Opening-Window Volume

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 2 (validation) is run (RESEARCH_RULES.md 0.7/0.20). **This is the FINAL trial under the
currently declared MNQ variant budget (154/155 used, 1 remaining before this trial) — no further trial is
available after this one without the owner's own explicit authorization to raise the ceiling.**

## 0. Why this trial, and why now (owner's own explicit standing instruction)

The owner explicitly directed: do not spend the final trial unless a genuinely strong and completely new
directional hypothesis appears; a wasted trial is worse than an unused one; looking for a real edge, not just
a low p-value. This section states plainly why this candidate is judged to meet that bar, so the decision to
spend the final trial is fully transparent and reviewable.

**This is a genuine synthesis of this session's own two strongest prior leads, not a re-specification of
either.** H_UUUUU found that MNQ's opening-window move predicts continuation specifically when conditioned on
LOW relative opening-window volume (a genuine, correctly-signed dev finding, r=+0.1539, p=0.0003 — but
underpowered on validation, n=113, p=0.22). H_YYYYY found that COMBINING the overnight gap with the opening
move (rather than using the opening move alone) strengthens the signal (full-sample r=+0.0518 vs. opening-move-
alone r=+0.0396) — but the combined signal, tested unconditionally across all volume regimes, was itself only
a near-miss (p=0.097) and attenuated further on validation (p=0.59). **Neither prior trial tested the
COMBINATION of both refinements together** — the total early move (gap + opening), specifically restricted to
the low-relative-volume subset. This is not a parameter tweak of either closed hypothesis; it is a materially
different construction (a joint conditioning + combined predictor), a legitimate new hypothesis variant per
RESEARCH_RULES.md 0.19, in the same spirit as how H_TTTTT itself was formed by combining VIX and opening-range (two
already-independently-tested predictors) into the project's own best volatility model.

**Discovery-phase result is decisively stronger than any candidate found this entire session**:

| Subset | n | r | p |
|---|---|---|---|
| **LOW relative opening-window volume** | 505 | **+0.1821** | **0.0000** |
| HIGH relative opening-window volume | 505 | −0.0256 | 0.5654 |

The low-volume subset's own effect size (r=0.18) is materially larger than either parent construction alone
(H_UUUUU's own r=0.15; H_YYYYY's own r=0.05), and the p-value is not merely significant but decisively so
(p<0.0001) — the strongest, most decisive Discovery-phase result found in this entire directional search. The
high-volume subset is a clean, confirming null (matching the mechanism's own prediction that the effect should
be specific to genuinely thin, "not yet used up" participation).

**Year-by-year robustness, checked before this decision, per this session's own established discipline**:

| Year | n | r | p |
|---|---|---|---|
| 2020 | 108 | +0.2220 | 0.0209 |
| 2021 | 140 | +0.1235 | 0.1462 |
| **2022** | 130 | **+0.2389** | **0.0062** |
| 2023 | 127 | +0.0043 | 0.9618 |

**3 of 4 years correctly signed and reasonably strong (2020, 2021, 2022); 2023 is weak/flat, not a
significant reversal — no year opposes the majority direction significantly, unlike the closing-minutes-
momentum candidate ruled out earlier this same session (which showed two years independently significant in
OPPOSITE directions).** 2020 is not the dominant year — 2022 shows the single strongest individual result —
directly the opposite of H_WWWWW's own disqualifying signature.

## 1. Mechanism (RESEARCH_RULES.md 0.6)

Combining both parent mechanisms directly: a market that has already established a decisive cumulative
directional move by 10:00 ET (overnight gap plus opening window combined) reflects genuinely committed
directional capital — but this signal is only informative about FUTURE continuation when the volume behind
that early move was itself thin (low relative participation). A large early move on THIN volume means the
move has not yet attracted broad participation — there is real room for the move to continue as slower,
later-arriving participants catch up to the same information. A large early move on HEAVY volume means the
move may already be substantially "used up" — broad participation has already occurred, leaving less fresh
capital available to extend it further. **Named loser**: a participant treating every early move the same
regardless of how much of the market has already acted on it, missing that a large move on thin volume still
has genuine room to run, while an identical move on heavy volume may already be exhausted.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 159 prior entries). Genuinely distinct from every prior
hypothesis: this is the first construction to jointly (a) combine the overnight gap with the opening window's
own move into one signal AND (b) condition that combined signal on relative opening-window volume. Neither
H_UUUUU nor H_YYYYY tested this specific joint construction. No other hypothesis on this project combines
these two specific refinements.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31 (already examined during
  Discovery per RESEARCH_RULES.md 0.20's explicit allowance), validation block 2024-01-01 → 2024-12-31 (genuinely
  blind, untouched until Gate 2 below).
- **Total early move**: `overnight_gap + opening_move`, exactly as defined and computed in
  `scripts/total_early_move_continuation_evidence_gathering.py` (H_YYYYY's own already-verified
  implementation, reused verbatim — RESEARCH_RULES.md 0.11).
- **Relative opening-window volume**: `opening_volume` (the 09:30–10:00 ET window's own aggregate volume) run
  through `causal_rolling_ratio` with `ROLLING_WINDOW=20` (H_UUUUU's/H_TTTTT's own already-established
  rolling-baseline technique, reused verbatim).
- **Low-volume threshold**: the **dev-block-derived median** of the volume ratio — computed once, from dev
  data only, and **frozen** — applied **unchanged** to the validation block (matching the exact convention
  already used in H_UUUUU and H_VVVVV; never re-derived from validation's own distribution).
- **Target**: `rest_move` = the 10:00–16:00 ET window's own net move (matching both parent hypotheses' own
  convention exactly).
- **Statistical test**: Pearson correlation (`scipy.stats.pearsonr`) between `total_early_move` and
  `rest_move`, restricted to the low-volume subset only.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** (continuation).
- **Gate 1 (dev block, already examined during Discovery — RESEARCH_RULES.md 0.20's explicit allowance)**: `r > 0`
  **AND** `p < 0.05`. **Already known: r=+0.1821, p=0.0000 — PASS, decisively.**
- **Gate 2 (validation block, genuinely blind)**: apply the exact frozen dev-derived volume-ratio median
  threshold to classify each 2024 trading day as low/high relative volume. Within the validation-block
  low-volume subset: `r > 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if both Gate 1 and Gate 2 pass.**

## 5. Variant budget

This is the **final** trial under the currently declared MNQ variant budget, to be logged as
`H_ZZZZZ_total_early_move_low_volume_mnq` once run. **MNQ variant budget before this trial: 154 of 155 used, 1
remaining.**
