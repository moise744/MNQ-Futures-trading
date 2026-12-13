# XAU/USD Phase 5 Results — Hypothesis H63: US Presidential Election-Year Seasonality

**Disposition: NOT SUPPORTED — a clean, decisive null on the well-powered development block, and a wrong-
signed (though tiny, single-election-year) reading on validation. This was the final trial under the current
65-trial XAU/USD variant-budget ceiling.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2003-2018) | diff, p, n | -0.000089, p=0.8188, n=4,902 (4 election years) | diff<0, p<0.05 | **FAIL** |
| 2 (validation 2019-2022) | diff, p, n | +0.000576, p=0.4468, n=1,251 (1 election year, 2020) | diff<0, p<0.05 | **FAIL** — wrong-signed |

**Overall: NOT SUPPORTED**, per the frozen two-gate rule.

## Interpretation

**Gate 1 is a decisive, well-powered null, not a near-miss** — the difference between election-year and
non-election-year daily XAU/USD returns across four distinct election years (2004, 2008, 2012, 2016) and
4,902 total observations is negligible (-0.000089, essentially indistinguishable from zero) and correctly
signed only by chance. XAU/USD shows no detectable election-year seasonal pattern on this project's own
standard, well-powered development window.

**Gate 2's own wrong sign is fully attributable to the single election year it contains (2020)**, which was
itself already independently confirmed elsewhere in this project's own research as an unusually anomalous
macro period for multiple instruments (a COVID-crash/negative-real-rates gold bull run) — not a genuine
election-year effect, and disclosed in the pre-registration itself as an unavoidable small-sample limitation
before this result was seen.

**Cross-instrument comparison**: this is now the fourth instrument (after USD/JPY-X, EUR/USD-W, GBP/USD-W, all
also NOT SUPPORTED) to show no support for this seed's own claimed pattern — closing the election-year-
seasonality family across every instrument this track currently trades, with no instrument, of four tested,
showing anything resembling the original seed's claimed effect.

## What this does and does not affect

Does not reopen or touch any of the three FX pairs' own already-closed election-year hypotheses, and does not
touch H13's own already-closed, structurally distinct physical-demand-seasonality disposition (RESEARCH_RULES.md
0.7/0.22). Per RESEARCH_RULES.md 0.7, no threshold, year list, or split boundary is adjusted in response to this
result.

## XAU/USD variant budget

Logged as trial_id 65 (`H63_election_year_seasonality_xauusd`) in `reports/xauusd_variant_budget_log.jsonl`.
**XAU/USD variant budget: 65 of 65 used, 0 remaining — FULLY EXHAUSTED.**

**Combined with USD/JPY, EUR/USD, and GBP/USD already sitting at 40/40 (0 remaining) each, every instrument in
the FX & XAU/USD track is now Discovery-phase budget-exhausted.** No further Phase 5 hypothesis testing is
possible on any instrument in this track without the owner's own explicit authorization to raise one or more
of the declared ceilings — this reflects exhaustion of the currently-authorized research budget, not a claim
the mechanism space itself is exhausted (RESEARCH_RULES.md 0.21). Budget-free Stage 2 engineering and Phase 10
robustness/characterization work on already-closed findings remains available regardless, as does continued
reading of the still-unfinished portions of the Kathy Lien seed corpus for future, budget-authorized use.
