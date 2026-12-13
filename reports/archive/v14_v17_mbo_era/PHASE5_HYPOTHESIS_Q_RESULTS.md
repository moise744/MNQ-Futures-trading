# Phase 5 — Hypothesis Q Results: Overnight-vs-Intraday Return Decomposition on MNQ

**Result: NEGATIVE. H_Q is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_Q_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_q_test.py`.

## 1. What was tested

1,031 paired trading days (2020–2023), each decomposed into an overnight arm (cash close to next cash open)
and an intraday arm (cash open to cash close), both long-only. This is the first *formal*, fully rigorous
test of this candidate — `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md` §4.1a's own earlier check was explicitly
informal (a paired cumulative-return comparison, no block-bootstrap, no materiality floor, no regime
breakdown).

## 2. Results

| Arm | n | mean (pts) | 95% CI | p |
|---|---|---|---|---|
| Overnight | 1,031 | +4.42 | [−1.51, +10.28] | 0.152 |
| Intraday | 1,031 | +2.58 | [−6.13, +11.20] | 0.548 |
| Difference (overnight − intraday) | — | +1.83 | [−8.68, +12.07] | 0.707 |

**Neither arm individually clears α=0.05, and the decisive arm-vs-arm difference is nowhere close
(p=0.707).** Condition 1 (overnight significant, positive, ≥2.0pt materiality) fails on significance alone
despite the point estimate itself exceeding the floor (+4.42 > 2.0). Condition 2 (overnight significantly
greater than intraday) fails outright.

## 3. Regime breakdown (per the pre-registration's own commitment, §6)

| Period | n | Overnight mean (pts) | p | Intraday mean (pts) | p |
|---|---|---|---|---|---|
| 2020 (COVID year) | 259 | +12.52 | 0.084 | +2.92 | 0.676 |
| 2021–2023 | 772 | +1.70 | 0.641 | +2.47 | 0.662 |

**The overnight effect, to whatever extent it appears at all, is concentrated almost entirely in the 2020
COVID-crash year** — an order of magnitude larger point estimate (+12.52 vs +1.70) and the closest any
figure in this test came to conventional significance (p=0.084, still short of α=0.05). This is consistent
with the mechanism's own risk-compensation logic (overnight gap risk should be most acutely priced during the
highest-uncertainty period this project's corpus contains), but it is exactly the "one regime dominates, the
rest is flat" pattern this project's own multi-regime disclosure discipline (RESEARCH_RULES.md §0.8) exists to
surface and *not* quietly average away — a single volatile year driving a whole-sample point estimate is not
a stable, generalizable effect, and per §7 of the pre-registration, this sub-period is reported, not
selectively used to declare victory.

## 4. Relationship to the informal §4.1a check

Consistent in substance, sharper in execution: §4.1a's own informal, non-block-aware check found a
directionally similar pattern (overnight contributing disproportionately to cumulative return) with p=0.807
on the difference. This formal test, using proper block-bootstrap methodology, a materiality floor, and a
paired same-day-sample design, finds a *closer-to-significant* but still clearly non-significant difference
(p=0.707) — a slightly sharper, still negative picture, now backed by this project's actual evidentiary
standard rather than a descriptive note. The upgrade in rigor did not rescue the informal finding; if
anything it confirms the informal check was not simply underpowered by crude methodology.

## 5. Does this invalidate the underlying academic literature?

No — the general "overnight effect" in US equities is a real, multi-decade documented pattern in a much
larger, more diversified universe of stocks and equity indices than this project's single MNQ series. This
closes the specific implication tested (MNQ's own 2020–2023 overnight-vs-intraday split, at this materiality
floor, this session-boundary definition) to this project's own evidentiary standard — it does not and cannot
speak to whether the effect holds for the broader equity universe the original literature covers.

## 6. Disposition: closed

**H_Q is closed at this specification.** This was the single candidate `ACCESSIBLE_TRADING_EDGE_RESEARCH_
MAP.md` flagged as "highest priority by a clear margin" among everything outside MNQ-intraday scope — the
only one requiring no new market, no new data, and no scope decision. It has now received this project's
full evidentiary treatment and failed to clear the bar. Nineteen hypotheses now tested across the full v15.0
Phase 5 program (A–Q, ML1, ML2, M): all nineteen falsified.

## 7. Variant budget

1 trial logged (`H_Q_overnight_intraday_decomposition`, phase 5, "2020-2023 development block").
**Cumulative count: 39/45, 6 remaining.**
