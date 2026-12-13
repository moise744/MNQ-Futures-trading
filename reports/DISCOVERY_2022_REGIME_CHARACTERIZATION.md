# Discovery-Phase: What Actually Distinguishes 2022 in MNQ's Own Dev-Block Data?

**Not a hypothesis test — budget-free Discovery-phase (RESEARCH_RULES.md 0.20) data characterization, no profitability
claim.** Motivated directly by the now three-way independent convergence on 2022 as the single most informative
year for the small-stop/1-minute family (H_S's own already-documented volatility-regime sensitivity; XXX's own
near-miss; YYY's own decisive finding — see `PHASE10_HYPOTHESIS_XXX_CPCV_ROBUSTNESS.md` and
`PHASE10_HYPOTHESIS_YYY_CPCV_ROBUSTNESS.md`). Hypothesis AAAA already tested the most obvious operationalization
(a realized-volatility median-split filter) directly and it failed out-of-sample — this diagnostic exists to
check whether a *different*, better-motivated variable might be worth the MNQ track's last remaining trial,
before spending it. Script: `scripts/discovery_2022_regime_characterization.py`.

## 1. Results — full dev-block (2020-2023) year-level descriptive statistics

| Year | Net drift (pt) | Mean daily chg | Mean daily range | Realized vol (std) | Lag-1 autocorr | % up days |
|---|---|---|---|---|---|---|
| 2020 | +3,888.8 | +15.07 | 202.8 | 205.50 | −0.286 | 61.2% |
| 2021 | +3,613.0 | +13.30 | 193.2 | 160.76 | −0.071 | 56.2% |
| **2022** | **−5,683.0** | **−21.39** | **304.3** | **256.18** | −0.027 | **44.6%** |
| 2023 | +5,355.2 | +20.52 | 197.6 | 154.31 | +0.023 | 56.4% |

## 2. Interpretation — 2022 is distinguished by TREND (the only down year), not just volatility level

**2022 is the only year in the entire dev block with a negative net annual drift** (−5,683pt, a genuine bear
year) and the only year with a minority of up days (44.6% vs. 56-61% every other year) — a materially different
signature from "merely higher realized volatility," which AAAA already tested in isolation and found does not
generalize to 2024. Lag-1 autocorrelation does **not** particularly distinguish 2022 from 2023 (both near zero)
— ruling out "2022 was distinctively more mean-reverting/trending at the daily level" as the explanation; the
2020 COVID-crash year is actually the most negatively autocorrelated (−0.286, consistent with this project's
own repeatedly-documented pattern of 2020 dominating subset cuts for unrelated reasons, e.g. the weekend-gap,
DAX-spillover, and HYG/IEF credit-proxy candidates all showing this same signature).

## 3. Why a trend/bear-regime-conditioned hypothesis is NOT well-motivated to test right now — an honest, disclosed power limitation

**The dev block contains exactly ONE bear-market year.** Any hypothesis conditioning this family's signals on
"trending down" or "bear regime," tested against this specific dev block, would not actually be testing a
generalizable regime relationship — with only one instance of the regime in the entire training data, such a
test is structurally indistinguishable from "does this signal work specifically in 2022," dressed up as a
regime claim. This is not a power problem that a larger sample size within the dev block could fix (there is
only one calendar year of this type available, period) — it is a fundamental identifiability limitation of the
currently owned MNQ OHLCV corpus (2020-2025) for this specific question. Testing it now, using the MNQ track's
own last remaining variant-budget trial, would risk exactly the kind of curve-fitting-disguised-as-a-hypothesis
this project's own discipline (0.7, 0.21) exists to prevent — reasoning backward from a known answer (2022) to
construct a filter that, by construction, can only really be validated by 2022 recurring, which the dev block
cannot test.

**This does not mean the underlying question is uninteresting or permanently closed** — a genuinely fresh bear-
market year appearing in future MNQ data (the corpus is not static; new years accrue) would make this a
properly testable, well-powered hypothesis for a future session. Recorded here explicitly as a disclosed,
data-availability-driven deprioritization (RESEARCH_RULES.md 0.21 — repeated/structural limitation, not a claim of
impossibility), not chased with the current corpus.

## 4. Disposition and recommendation

**The MNQ track's last remaining variant-budget trial should NOT be spent on a trend/bear-regime-conditioned
variant of this family given the current data.** No well-motivated, honestly-powered candidate for that trial
emerged from this characterization pass. Held in reserve pending either (a) a genuinely different, well-
motivated mechanism unrelated to the 2022 regime-concentration question, or (b) new MNQ data that would make a
trend-regime hypothesis properly testable.

## 5. Variant budget

**No cost.** Discovery-phase characterization only, no hypothesis tested. **MNQ track: 104 of 105 used, 1
remaining — unchanged by this entry.**
