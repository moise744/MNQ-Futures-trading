# MNQ Small-Stop / 1-Minute Family — Consolidated Status (2026-08-16, updated after the HHHH CPCV diagnostic)

**Purpose**: this research thread (14 Phase 5 trials plus 4 budget-free diagnostics, spanning
`config/project_config.yaml`'s cumulative trial count from 95 to 110) has grown large enough that a single
synthesis document is needed, matching this project's own established convention for major threads
(`HYPOTHESIS_S_CONSOLIDATED_STATUS.md`, `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`) — no such document
previously existed for this family. Read this before proposing a new trial in this family, to avoid
duplicating an angle already tried.

## 0. Origin and mandate

Owner-directed, RESEARCH_RULES.md v17.20: after the daily/weekly-EOD-signal, wide-or-no-stop candidates of the earlier
part of this cycle were largely exhausted, the owner explicitly redirected research toward a genuinely
different mechanism *class and style*: small, tight, mechanism-derived stops, traded at 1-minute resolution.
The MNQ variant budget has been raised three times specifically to fund this direction (105→115 across
v17.20/v17.35), with the owner's explicit authorization each time, per this project's own standing discipline.

## 1. Full trial roster (14 Phase 5 hypotheses)

| # | Hypothesis | Construction | Result | n (dev/valid) |
|---|---|---|---|---|
| 1 | SSS | 1-min thrust-bar (range-expansion) momentum | Clean exact-zero null | 3,349 |
| 2 | TTT | Decisive session-VWAP cross momentum | Weak null | 1,074 |
| 3 | UUU | 5-min MBO order-flow imbalance | Weak/wrong-signed null | 836 |
| 4 | VVV | 3-consecutive-bar directional streak | **Decisively WRONG-SIGNED** (p=0.0000) | 25,218 |
| 5 | WWW | 1-min Bollinger touch mean-reversion | **Gate 1 real** (p=0.0010), Gate 2 failed | 14,149 |
| 6 | XXX | WWW + 1.5×ATR stop (isolates stop width) | **Near-miss** (missed floor by 0.007pt) | 14,149 |
| 7 | YYY | Single-bar rejection-wick reversal | **Decisively WRONG-SIGNED** (p=0.0090) | 29,836 |
| 8 | ZZZ | Strong-body/marubozu continuation (blind, YYY's structural complement) | Correctly-signed clean null | 20,310 |
| 9 | AAAA | XXX + high-vol-regime filter (threshold frozen dev-only) | Dev PASSED, validation FAILED (non-sig.) — overfitting | 6,947 / 2,230 |
| 10 | BBBB | Round-number bounce (grounded in already-replicated MBO H7a) | Clean decisive null (largest sample at the time) | 30,056 |
| 11 | CCCC | Volume-confirmed directional-bar momentum | **Decisively WRONG-SIGNED** (p=0.0210) | 16,045 |
| 12 | DDDD | New-extreme-on-weak-volume reversal (blind reversion test) | Correctly-signed clean null | 6,335 |
| 13 | EEEE | Fast-move (ATR-scaled) exhaustion reversal (blind reversion test) | Correctly-signed, underpowered | 5,121 |
| 14 | FFFF | RTH opening-bar (09:30) reversal (once-daily cadence) | Clean null | 998 |
| — | GGGG | Lunch-hour thrust-bar (SSS restricted to 12:00-13:00 ET) | Dev PASSED, validation FAILED **significantly wrong-signed** | 616 / 170 |

*(GGGG is a session-restricted variant of SSS's own signal — RESEARCH_RULES.md 0.19 treats a session restriction as a
new hypothesis variant requiring its own trial, hence its own line here, but it is not counted as a fifteenth
independently-designed mechanism the way #1–14 are.)*

| — | HHHH | MBO large single-trade ("block") continuation — first individual-event MBO signal in this family, genuinely distinct from UUU's windowed OFI aggregate | Correctly signed and material (mean=+0.9463pt), but underpowered (p=0.168) | 456 |
| — | IIII | HHHH's own signal + 1.5×ATR(20) stop (isolates stop width, same design as XXX for WWW) | **Opposite of the WWW→XXX pattern** — mean collapsed to ~0 (p=0.969), not strengthened | 140 |

**Budget-free follow-up (no trial cost)**: a CPCV/PSR/outlier-sensitivity check on HHHH's own signal
(`PHASE10_HYPOTHESIS_HHHH_CPCV_ROBUSTNESS.md`) found the near-miss is substantially **outlier-driven** —
dropping just the single largest trade roughly halves the mean, dropping the top 3 collapses it toward zero;
CPCV path-stability is materially worse than XXX's or YYY's own diagnostics. This directly explains IIII's own
result and downgrades HHHH from "a promising near-miss" to "a fragile, outlier-driven result not worth further
pursuit absent a genuinely different construction."

## 2. Budget-free diagnostics (no trial cost)

- **CPCV/PSR/year-breakdown on WWW/XXX**: near-miss result concentrated almost entirely in **2022** (mean
  +1.14pt, p=0.006), with 2020 a near-miss and 2021/2023 near-zero. Only 25% of 28 combinatorial paths
  independently significant despite 85.7% sign-matching.
- **CPCV/PSR/year-breakdown on YYY**: same 2022-concentration pattern independently confirmed (mean −0.555pt,
  p=0.012 in 2022 alone, >2× the pooled magnitude).
- **Discovery-phase 2022 regime characterization**: 2022 is the **only bear-market year** in the entire dev
  block (net drift −5,683pt, 44.6% up-days vs. 56-61% every other year) — a trend/directionality signature, not
  distinguished by autocorrelation. Correctly declined to spend a trial on a trend-regime hypothesis, since only
  one instance of the regime exists in the corpus (a structural identifiability limit, not a power problem).
- **Year-breakdown on EEEE**: does **not** join the 2022-concentration pattern — its own (weak, non-significant)
  strongest year is 2020 instead, matching a separate, already-documented "2020 dominates subset cuts" pattern.
  Narrows rather than extends the 2022 question.

## 3. What this family has established, stated plainly

**No Category C (economically tradable) edge found.** Fourteen genuinely distinct constructions, spanning
price geometry (streak, wick, body), statistical extension (Bollinger/ATR), magnitude/exhaustion (fast-move),
data source (volume, round-number/MBO-grounded, MBO order-flow), cadence (recurring intraday vs. once-daily),
and session-conditioning (full session vs. lunch-restricted) — none reached a validated, cost-clearing,
regime-stable edge.

**The single most substantive finding is a real, three-way-confirmed cross-hypothesis pattern**: obvious
"momentum" signals at 1-minute resolution on MNQ (a directional streak, a dominant-wick rejection bar, a
volume-confirmed directional bar) each, independently, decisively reverse rather than continue — VVV, YYY, and
CCCC all found this at very high significance and large sample sizes. Three further, genuinely fresh, blind
attempts to construct a *forward* reversion strategy motivated by this pattern (DDDD, EEEE, FFFF) each failed
to independently confirm it at adequate power or significance — the pattern is real and disclosed, but not yet
converted into its own validated, tradable strategy.

**A second, narrower finding**: the WWW/XXX Bollinger-touch-reversion near-miss and the YYY reversal both
concentrate specifically in 2022 — this project's own only bear-market year in the corpus — while a direct
attempt to operationalize "high realized volatility" as the explanatory regime variable (AAAA) failed
out-of-sample, and a different construction (EEEE) showed no such concentration at all. What specifically makes
2022 different for *these two constructions* remains a genuine, disclosed open question, honestly not
resolvable further with the currently owned corpus (only one instance of the relevant regime).

**A third finding, added after IIII**: the "widen the stop to rescue a tight-stop near-miss" trick that worked
once (WWW→XXX) does not generalize automatically — applying the identical isolated-variable methodology to
HHHH's own near-miss (IIII) produced the *opposite* outcome, collapsing a promising +0.9463pt point estimate to
essentially zero rather than strengthening it. The lesson is not "wider stops don't help" or "wider stops always
help" — it is that this specific fix must be tested per-signal, not assumed to transfer, exactly as RESEARCH_RULES.md
0.7's own discipline requires.

**Two genuine overfitting cautionary tales** (AAAA, GGGG) — both passed dev-block gates cleanly and failed
validation, one merely non-significantly (AAAA), one significantly reversed (GGGG) — a useful, disclosed
demonstration of exactly the failure mode this project's dev/validation-split discipline exists to catch.

## 4. Variant budget

**112 of 115 used, 3 remaining** as of this update (2026-08-16, post-IIII). Genuinely scarce — treated as such,
not a comfortable margin. Any further trial in this family should be checked against the roster above first, to
avoid re-testing an already-covered angle or reusing an already-decisively-wrong-signed signal's own sign
(RESEARCH_RULES.md 0.7).

## 5. Candidate directions for the remaining budget, evaluated honestly

With the ATR-widening follow-up tested (collapsed HHHH's own edge rather than rescuing it) and the subsequent
CPCV/outlier diagnostic explaining why (HHHH's near-miss is substantially outlier-driven, not a broadly stable
pattern), the entire MBO large-trade thread (HHHH/IIII) is now honestly closed out, not merely paused — no
further point-estimate variant of it is well-motivated without risking exactly the kind of threshold-chasing
RESEARCH_RULES.md 0.7/0.21 exist to prevent. Remaining honest options, with only 3 trials left:

- **A properly-powered, independently pre-registered test of the reversal-after-momentum pattern, combining
  two already-separately-tested ingredients in a genuinely novel way** (e.g., a signal requiring *both* elevated
  volume *and* a dominant wick simultaneously) — plausible, but risks looking like assembling known-reversing
  ingredients post hoc; would need very careful, honest pre-registration to avoid that appearance.
- **Hold the remaining 3 trials in reserve** and shift entirely to budget-free work (further Stage 2
  engineering on H_S/Monday-RTH, or additional robustness diagnostics on this family's own existing results) —
  consistent with this project's own repeated practice this session of not spending budget without a genuinely
  well-motivated candidate in hand. With the budget this scarce, this is increasingly the more defensible
  default absent a genuinely new mechanism idea.

No recommendation is made here between these — this document exists to inform whichever choice the owner or a
future session makes, not to decide it.
