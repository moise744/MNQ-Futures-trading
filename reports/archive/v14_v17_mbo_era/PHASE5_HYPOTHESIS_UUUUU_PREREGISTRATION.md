# Phase 5 — Hypothesis UUUUU Pre-Registration: Low-Relative-Volume Opening Move Predicts Rest-of-Day Direction

**Status: FROZEN before any 2024 validation-block result is seen (RESEARCH_RULES.md 0.20).** Trial 150 of the
declared 155 (5 remaining before this trial).

## 1. Honest disclosure — the data reversed my original hypothesis, and this is the corrected, now-empirically-
motivated construction, tested genuinely blind on validation

Discovery-phase evidence-gathering (`opening_volume_confirmed_direction_evidence_gathering.py`, budget-free,
dev block only) originally tested whether **HIGH** relative opening-window volume (genuine conviction/
participation) would show *stronger* directional continuation into the rest of the day than low-volume moves
— the standard "volume confirms price" technical-analysis framing. **The data showed the opposite**: high
relative-volume opening moves showed no relationship at all (r=−0.0257, p=0.5647, and the same near-zero
result in the top decile of volume specifically, r=−0.0025, p=0.9800), while **low** relative-volume opening
moves showed a real, significant continuation relationship (r=+0.1539, **p=0.0005**, n=505).

**This is disclosed exactly as it happened, per RESEARCH_RULES.md 0.7's discipline**: this pre-registration does not
pretend the low-volume direction was predicted in advance — it was not. What is being formally tested now is
the specific, empirically-motivated construction Discovery revealed, frozen before touching 2024, exactly
matching this project's own already-established Discovery → pre-registration → genuinely-blind-validation
pipeline (0.20) already used for Hypotheses SSSSS and TTTTT.

## 2. A candidate mechanism for the reversed finding, offered honestly as a plausible story, not asserted as
proven

A price move on unusually LOW relative volume may indicate an *absence of two-sided resistance* — the move
happens because there is comparatively little opposing flow to absorb it, letting price drift further in that
direction with less friction. A price move on unusually HIGH relative volume may instead reflect substantial
two-sided activity (a level being actively contested, or a large order being absorbed/worked), which can
represent exhaustion or a temporarily resolved tension rather than a one-sided, freely continuing move. This
mechanism is stated for completeness and to satisfy RESEARCH_RULES.md 0.6's "name a plausible story" discipline — it
is not itself being tested here (that would require its own separate microstructure-level investigation); this
trial tests only the empirical pattern itself.

## 3. Novelty check (RESEARCH_RULES.md 0.22)

Genuinely distinct from every already-closed volume-direction construction: CCCC (a single 1-minute bar's own
volume vs. its own trailing 20-*minute* average, a fast momentum bet held 10 minutes — wrong-signed);
VOLUME_PRICE_DIVERGENCE_EVIDENCE_GATHERING.md (a 10-*day* price trend confirmed by volume flow — disconfirmed,
an entirely different timescale). This trial uses the full 30-minute opening window's own aggregate volume
against a 20-*trading-day* rolling baseline (reusing Hypothesis TTTTT's own already-validated normalization
technique, RESEARCH_RULES.md 0.11), predicting the rest of the same day.

## 4. Construction — frozen

- `opening_move[d] = close[10:00] − open[09:30]` (net signed move during the opening 30-minute window).
- `rest_move[d] = close[16:00] − open[10:00]` (net signed move during the rest of the same day).
- `opening_volume[d]` = total traded volume during the opening 30-minute window.
- `volume_ratio[d] = opening_volume[d] / rolling_mean(opening_volume, 20 trading days strictly before d)` —
  reusing `causal_rolling_ratio` from Hypothesis TTTTT's own script verbatim (RESEARCH_RULES.md 0.11), strictly causal,
  no lookahead.
- **Low-relative-volume subset**: days where `volume_ratio[d]` is below the **dev-block median** (a threshold
  frozen from dev data only, applied unchanged to validation — never re-derived from 2024's own data).
- Statistical tool: Pearson correlation (`opening_move`, `rest_move`) within the low-volume subset only,
  one-tailed positive, α=0.05.

## 5. Sample period and split

Dev block: 2020-01-01 to 2023-12-31 (already examined during Discovery, n=505 low-volume days out of 1010
total after the rolling-baseline burn-in). Validation block: 2024-01-01 to 2024-12-31 (genuinely untouched).
2025 holdout remains untouched.

## 6. Decision rule

- **Gate 1 (dev block, already examined during Discovery)**: r>0 AND p<0.05 within the low-volume subset —
  already known to PASS (r=+0.1539, p=0.0005). Recorded here for the frozen record.
- **Gate 2 (validation block, genuinely blind, the decisive gate)**: identical construction — the dev-derived
  median volume-ratio threshold applied unchanged to classify 2024 days as low/high relative volume, then the
  same correlation test run on 2024's own low-volume subset.
- SUPPORTED only if Gate 2 independently clears α=0.05 in the predicted (positive) direction.

**Explicitly disclosed**: this is a raw-edge, directional correlation finding (RESEARCH_RULES.md 0.2) — it says
nothing yet about a specific entry/exit/position-sizing rule, execution costs, or whether the correlation
translates into a profitable trading rule net of costs. If SUPPORTED, converting it into an actual scalping
signal (entry timing, stop placement, position sizing) is a distinct, future Stage 2 step, not performed here.

## 7. Self-test plan

Already performed during Discovery (`opening_volume_confirmed_direction_evidence_gathering.py`'s own
self-test, verifying the window-splitting and rolling-volume-ratio construction) — passed cleanly before any
real-data result was seen. The validation-block run reuses this identical, already-verified machinery.

## 8. Variant-budget logging

`hypothesis_id="H_UUUUU_low_volume_opening_continuation_mnq"`, phase 5,
`dev_2020_2023_then_validation_2024`. Trial 150 of 155.
