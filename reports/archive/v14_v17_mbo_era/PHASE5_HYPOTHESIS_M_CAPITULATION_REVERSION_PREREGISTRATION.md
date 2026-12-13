# Phase 5 — Hypothesis M: Retail-Long Capitulation Reversion — Pre-Registration

**Written and committed before any forward-return outcome is computed.** Occurrence-count/power information
for candidate thresholds (`reports/CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`) and participant-composition
evidence (`reports/CAPITULATION_CANDIDATE_COT_EVIDENCE_AND_STATUS.md`) were computed beforehand and are used
here for design purposes only — consistent with this project's own established convention (e.g., Hypothesis
F's own power analysis informed its design before any result existed). **No forward-return, reversion, or
significance number appears anywhere in this document.**

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

CFTC Commitment of Traders data (checked this session, two snapshots including one inside this project's own
2020–2023 development window) shows MNQ's nonreportable (small/retail-trader) **long** position share is
40.7%–55.8% — 3–5x NQ's and ES's 10.4%–14.9% — while MNQ's short side is dominated by Leveraged Funds
(64.5%–85.2%). MNQ's participant base is genuinely, verifiably more retail-long-skewed than its full-size
sibling or the broader S&P-500 contract, not an assumption.

A meaningful share of this population is plausibly bound by externally fixed, price-independent daily-loss
constraints — a personal account's own risk budget, or (for prop-evaluation candidates, who specifically use
MNQ-sized contracts for funded-account evaluations) a program's daily loss limit. **Named loser**: retail
long holders forced to liquidate once a session's cumulative loss reaches their own fixed limit — a
forced sale for a reason unrelated to their view of value, not new information. As this forced, synchronized
selling exhausts itself, the artificial excess downside supply should abate, and price should show a
distinguishable bounce relative to what an ordinary, non-mechanism-relevant down-move of the same nominal
size would show.

**Named beneficiary / testable trade**: a participant who buys once the capitulation wave is judged
complete (operationalized below) is positioned to capture the reversion as forced selling pressure lifts.

## 2. Threshold — a single primary value, independently justified, plus a pre-specified control

**Primary threshold: 330 points**, the session's downside excursion from its own open. This is **not chosen
to maximize occurrence count** — it is this project's own already-established, independently-derived 2-sigma
daily-volatility threshold (`barrier_vol`, used unchanged since ML1/ML2, computed for an unrelated purpose
long before this hypothesis existed). Reusing it here avoids introducing a fresh, hypothesis-specific
threshold pulled from nowhere. Per the power analysis, this threshold has **105 occurrences** in the
2020–2023 development block (9.0% of sessions) — well above Hypothesis F's already-demonstrated 31-event
power ceiling.

**Control threshold: 100 points.** A materially smaller, far more common downside excursion (897 occurrences,
76.7% of sessions) — deliberately *not* large enough to plausibly force meaningful retail capitulation. Used
to test whether any observed effect at 330 points is genuinely tied to the large-move/capitulation mechanism,
or is merely generic microstructure mean-reversion present at any move size (§5's decisive comparison).

## 3. Event and trigger-price definition, fixed precisely

For each session in the 2020–2023 development block (23:00 UTC session boundary, per `session_vwap.py`'s
established convention): let `open` = the session's first 1-minute bar close. Scan forward; the **trigger
bar** is the first 1-minute bar whose `low ≤ open − threshold`. **Trigger price = that bar's close** (a
disclosed, realistic proxy for the price at which a threshold crossing could actually be detected and acted
on at 1-minute resolution — not the exact, unobservable threshold level itself).

**Eligibility rule, fixed in advance**: a session is only included if the trigger bar occurs with **at least
120 minutes remaining** until session close, so every one of §4's horizons is measurable for every included
event. Sessions where the threshold is never crossed, or is crossed too close to session end, are excluded
and their count is reported explicitly, not silently dropped.

**One event per session per threshold** (the first crossing only) — deeper subsequent crossings the same
session do not generate additional events, avoiding double-counting within a single capitulation episode.

## 4. Forward horizons and materiality floor

Measured from the trigger price: **15, 30, 60, 120 minutes, and session close** (variable length, always
≥120 minutes past trigger by construction). Forward return = `price_at_horizon − trigger_price`, in points —
**positive means price moved up after the trigger** (the predicted direction).

**Materiality floor: 2.0 points**, unchanged from every prior hypothesis in this project.

## 5. Falsifiable decision rule, fixed before any number is computed

Using `engine/features/significance.py::block_bootstrap_mean` (`block_size=5`, chosen for this sparse,
~105-event series rather than the much denser MBO event streams the existing block size of 15 was set for;
`n_bootstrap=2000`, `seed=0`, matching project defaults) and `block_bootstrap_difference` for the
cross-threshold comparison:

**Confirmed** if, at a majority of the five horizons:
1. Mean forward return at the 330-point threshold is ≥ the 2.0-point materiality floor **and** significantly
   greater than zero (`block_bootstrap_mean`, null_value=0, p<0.05), **and**
2. The 330-point threshold's mean forward return is significantly **larger** than the 100-point threshold's
   mean forward return at the same horizon (`block_bootstrap_difference`, p<0.05) — the decisive check that
   any effect is tied to the large-move/capitulation mechanism specifically, not generic reversion present at
   any move size.

**Not supported** if condition 1 fails at a majority of horizons, **or** condition 1 holds but condition 2
does not (a real bounce exists but is indistinguishable from what happens after any ordinary down-move,
meaning the participant-composition/capitulation story adds nothing beyond generic mean-reversion already
tested and rejected as ML1/ML2/idea #1-refined's own null findings would predict).

**Both conditions are required, jointly**, per this project's established practice (ML1/ML2's own joint
materiality-and-significance rule) — a real-looking bounce that is not mechanism-specific is not confirmation
of *this* hypothesis, even if statistically significant on its own.

## 6. Reporting requirements, fixed in advance

- **By regime**: separately report the 2020 COVID-crash period, 2022 bear-market period, and the remaining
  calmer years, per RESEARCH_RULES.md §0.8's multi-regime reporting requirement — not to select the best-looking
  regime, but to disclose whether any effect is concentrated in, or independent of, the corpus's most extreme
  period.
- **Excluded-session count**: sessions where the threshold is never reached, or reached with <120 minutes
  remaining, reported explicitly for both thresholds.
- **Sign convention audit**: before interpreting any result, confirm the trigger-price and forward-return
  computation on at least one hand-verifiable session (e.g., a known 2020-03-16 COVID-crash session), per
  this project's standing "verify via boundary case" discipline.

## 7. What would NOT count as a fair test

- Adjusting the 330-point threshold, the 100-point control, the eligibility window, or any horizon after
  seeing results — any such change is a new, separately logged trial.
- Treating condition 1 alone (without condition 2) as confirmation.
- Discarding the COVID-crash or bear-market sub-periods after seeing an unfavorable regime breakdown.
- Treating a positive result here as a tradable strategy — this is a signal-level test only (RESEARCH_RULES.md
  §0.16); execution method (the trigger price assumes an idealized, immediate reaction — a real entry would
  need its own Step 7/8 realizability and cost treatment, exactly as idea #7/idea #1-refined required),
  costs, and position sizing are explicitly out of scope here and would be a distinct, later step if this
  trial confirms.
- Using any 2025 holdout or 2024 validation-block data — 2020–2023 development block only.

## 8. Multiple-comparisons / variant-budget bookkeeping

**One new hypothesis, consuming one variant-budget slot** (the two thresholds × five horizons are reported
as a single pre-registered design testing one mechanism, matching this project's own convention for
univariate hypotheses A–L, which each consumed one slot despite reporting multiple horizons).
**Cumulative trial count: 30 → 31 of 45.**
