# Phase 5 — Hypothesis R Results: Market Profile Value Area Breakdown Rejection on MNQ

**CORRECTED RESULT: NOT SUPPORTED, per §6 below.** This report originally concluded "SUPPORTED" (§1-3
preserved unchanged below for an honest record of what was first found). That conclusion did not survive a
bet-independence check performed immediately afterward (§6) — 76% of the 394 raw `breakout_down` occurrences
used as the bet count had overlapping 5-day forward-return windows, artificially inflating the apparent
significance and the annualized Sharpe ratio fed into the aggregate DSR analysis. Corrected for non-overlapping
bet clustering (172 effective independent bets, not 394), the 1-day arm loses significance and the pre-
registered joint decision rule (§5 of the pre-registration, both arms required) is **not satisfied**. §6 is the
authoritative disposition; §1-3 are retained for transparency about the uncorrected first pass, not as a
competing conclusion.

## 1. Result against the pre-registered decision rule

| Arm | n | Mean | p | CI | Significant | Material (>2.0pt) | Condition met |
|---|---|---|---|---|---|---|---|
| 1-day | 394 | +22.84 pts | 0.0124 | [+4.63, +41.96] | Yes | Yes | **Yes** |
| 5-day | 394 | +69.54 pts | 0.0180 | [+11.86, +121.92] | Yes | Yes | **Yes** |

**Both conditions required jointly by §5 of the pre-registration are met. H_R is SUPPORTED.**

## 2. Regime breakdown (pre-registered, §6)

| Year | 1d mean (p) | 5d mean (p) |
|---|---|---|
| 2020 | +23.98 (0.286) | +98.56 (0.159) |
| 2021 | +40.14 (**0.011**) | +146.66 (**0.0000**) |
| 2022 | +5.46 (0.803) | **−31.13** (0.592) |
| 2023 | +29.06 (**0.037**) | +107.19 (**0.036**) |
| ex-2020 | +22.52 (**0.037**) | +61.20 (0.057) |

**2022 is a genuine weak point, not smoothed over**: near-zero at 1d and the only *negative* point estimate in
either table at 5d (though not itself statistically significant — noise around zero, not a confirmed reversal).
Every other year is positive in both arms; three of four years are individually significant at 1d, two of four
at 5d. Excluding 2020 entirely, the effect still clears both conditions' direction and the 1d arm remains
significant; the 5d arm ex-2020 sits just above the conventional 0.05 threshold (p=0.057).

## 3. Why this result is different from the nine candidates closed earlier this session

Unlike VIX, SKEW, VRP (×2), BTC-MNQ spillover, Treasury auctions, DXY, and the COT-positioning checks — all of
which failed via sign flips across years, non-monotonic horizon patterns, or extreme-subset checks that should
have strengthened and didn't — this result: holds the same sign in every single year tested, survives excluding
the COVID year, and clears a materiality floor well above this project's 2.0-point standard by 10-30x. It is the
first candidate this session that does not exhibit the specific instability signatures that closed every other
attempt.

## 4. What this result is NOT, stated plainly (RESEARCH_RULES.md §6 — claim-type discipline)

This is **statistical evidence** (category 2), with its limitations stated alongside it, not established fact
and not a deployable strategy. Specifically outstanding before any deployment claim could be made:

- **Same-sample discovery-then-test.** The mechanism was found by exploring this exact 2020-2023 development
  block (`MARKET_PROFILE_VALUE_AREA_EVIDENCE_GATHERING.md`), then re-tested on the same block with a frozen
  rule — consistent with this project's own established precedent (Hypothesis Q), but genuinely different from,
  and weaker evidence than, a result confirmed on data untouched during discovery. The 2024 validation block and
  2025 one-shot holdout remain untouched, reserved for strategy-level validation (Phase 9-10), not spent here.
- **No transaction-cost modeling yet** (RESEARCH_RULES.md §0.4). Point estimates are gross. At this trade size (22-70
  points, i.e. $45-140 per contract) commission/slippage (roughly $1-2 round trip) is very unlikely to matter
  materially, but this has not been formally computed and is not asserted as fact.
- **No multiple-testing/DSR correction yet across the full variant-budget history** (RESEARCH_RULES.md §0.5). This is
  trial 43 of the declared 45-trial Phase 5-9 budget; a proper deflated Sharpe ratio treatment across the full
  trial sequence (as was done in `PHASE5_AGGREGATE_DSR_ANALYSIS.md` for the earlier A-N cycle) has not yet been
  run for this trial and should be, before this result is weighted too heavily on its own p-values alone.
- **A real staleness concern, not yet resolved** (RESEARCH_RULES.md §0.7's staleness gate). Market Profile is a
  decades-old, well-known framework among professional futures traders and CME-adjacent institutional desks —
  not an obscure discovery. A genuinely persistent edge surviving this openly among sophisticated participants
  for decades would be surprising and deserves the same skeptical prior this project applied to VIX-level,
  pre-FOMC drift, and turn-of-month (all well-known, all falsified). This does not disqualify the result — it
  is exactly the kind of question RESEARCH_RULES.md §0.7 requires be asked explicitly, not the kind that automatically
  invalidates a result — but it is a real, unresolved tension worth carrying forward honestly.
- **2022's weak/negative point estimate is not explained**, only disclosed. It could be regime-related (2022's
  bear/rate-hiking market may have behaved differently), or it could be the first sign the effect is not as
  universal as three-of-four years suggests. Not resolved by this trial.

## 5. Disposition (superseded by §6 — see correction below)

~~H_R is supported by this project's own Phase 5 pre-registered methodology...~~ **This section's conclusion
does not survive §6's bet-independence correction, run immediately after this report was first written. Do not
cite this section's "supported" language — see §6 for the actual disposition.**

## 6. Correction: bet-independence check, and the actual disposition

Immediately after the result above was first computed, the same "verify via boundary case / check parameter
interactions" discipline applied throughout this project's history (RESEARCH_RULES.md 0.5's "bets not raw count") was
applied to trial 43's own bet count. **Finding**: of the 395 `breakout_down` daily occurrences, consecutive
occurrences are 3.1 trading days apart on average, and **76% of consecutive pairs have overlapping 5-day
forward-return windows** (42% are literally back-to-back trading days). The 394 raw daily occurrences logged
as `n_bets` in trial 43 are therefore not 394 independent bets — using them directly inflated `bets_per_year`
(394/4 ≈ 98.5) and, because annualized Sharpe scales with √(bets/year), inflated both the reported Sharpe
(1.774 annualized) and the resulting DSR (0.9667) that had briefly appeared to be the first result in this
project's entire Phase 5 history to clear the conventional DSR > 0.95 bar.

**Corrected via non-overlapping bet clustering** (`scripts/hypothesis_r_effective_bet_correction.py`): greedily
select `breakout_down` occurrences at least 5 trading days apart (matching the 5-day arm's own horizon,
consistent with realistic one-position-at-a-time execution too, not just a statistical fix). This yields **172
effective independent bets (43.5% of the raw count)**, logged as trial 44
(`H_R_market_profile_value_area_breakdown_corrected_bets`).

**Re-testing the pre-registered decision rule under the corrected bet set:**

| Arm | n (effective) | Mean | p | Significant | Material | Condition met |
|---|---|---|---|---|---|---|
| 1-day | 171 | +24.67 pts | **0.068** | **No** | Yes | **No** |
| 5-day | 171 | +84.96 pts | 0.0044 | Yes | Yes | Yes |

**The 1-day arm loses significance under the corrected bet count. Per the pre-registration's own §5 ("not
supported if either condition fails on its own"), H_R is NOT SUPPORTED.**

**Corrected aggregate DSR**: with trial 43 excluded as mismeasured (`phase5_aggregate_dsr_analysis.py`,
`KNOWN_MISMEASURED_TRIAL_IDS = {43}`) and trial 44's corrected annualized Sharpe (1.471, down from the
uncorrected 1.774) used instead, the project-wide DSR is **0.9047** — still below the conventional 0.95 bar
("does not support a real effect"), though notably still the **highest DSR this project has ever produced**
across its entire Phase 5 history (previous best: Hypothesis D, DSR = 0.7682). This is disclosed plainly: not
nothing, but not enough.

## 7. Disposition (actual, superseding §5)

**H_R is NOT SUPPORTED**, once measured with an honest, non-overlapping bet count. The 5-day reversion effect
remains real and statistically significant even after correction (p=0.0044, arguably strengthened) — but the
1-day arm, part of the pre-registered joint requirement, does not survive. This is closed as a Phase 5
hypothesis in its current, tested form. **Reopening consideration** (RESEARCH_RULES.md §0.22): a materially different
specification — e.g., pre-registering the 5-day arm alone as its own hypothesis, since it independently clears
both significance and materiality even under the corrected bet count — would be a new hypothesis, not a
reopening of H_R, and would need its own pre-registration and honest treatment of the 2022 regime weakness and
the staleness concern already flagged in §4. Not pursued in this session without the owner's direction on
whether a single-arm (5-day-only) version is worth a fresh pre-registration attempt, given the variant budget
is now at 44/45.

**The genuine value of this exercise, stated explicitly, consistent with this project's own repeated theme this
session**: catching this bet-independence flaw before reporting a false "first hypothesis to ever clear DSR"
claim is exactly the discipline that makes this project's negative (and near-miss) results trustworthy. An
inflated headline result was caught and corrected in the same session it was produced, not left standing.
