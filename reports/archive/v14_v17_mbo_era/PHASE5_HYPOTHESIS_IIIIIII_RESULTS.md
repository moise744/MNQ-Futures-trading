# Phase 5 Results — Hypothesis IIIIIII: 3:50 PM ET Closing-Imbalance-Disclosure Momentum Persistence

**Disposition: NOT SUPPORTED — dev block passed both gates decisively, validation block failed both, a real
and continuous weakening pattern already visible within the dev block's own final year, not a single-year
artifact reversing.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2020-2023, correlation) | r, p, n | +0.1631, p=0.0000, n=998 | r>0, p<0.05 | **PASS** |
| 2 (dev 2020-2023, materiality) | mean, p | +3.4554pt, p=0.0000 | ≥2.0pt, p<0.05 | **PASS** |
| 3 (validation 2024, correlation) | r, p, n | +0.0826, p=0.4230, n=249 | r>0, p<0.05 | **FAIL** |
| 3 (validation 2024, materiality) | mean, p | -0.1938pt, p=0.8800 | ≥2.0pt, p<0.05 | **FAIL** |

**Overall: NOT SUPPORTED.**

## Interpretation

The dev-block result was strong and, unlike several already-closed near-misses this session (H_WWWWW in
particular), was NOT a single-year artifact — three of four dev years (2020, 2021, 2022) were each
independently correctly signed and significant on their own. But this was disclosed, in the pre-registration
itself, **before** validation was touched, alongside an honest flag that the fourth dev year (2023) had
already gone flat (r=+0.0016, p=0.98). Validation (2024) extends that same weakening rather than reversing it:
the correlation stays weakly correctly signed (r=+0.0826) but the aligned/materiality mean actually turns
slightly negative (-0.19pt, essentially a coin flip at 51.0% win rate).

**The most coherent reading, disclosed rather than treated as a foregone conclusion**: this looks like a real,
genuinely mechanism-grounded effect (the closing-imbalance-disclosure momentum described across 10+ video
sessions by a source with direct professional experience of the underlying institutional flow) that has been
**decaying, not vanishing overnight** — a smooth 2020→2021→2022→2023→2024 attenuation is a materially
different, more informative failure shape than an abrupt reversal would be, and is consistent with a genuine
market-structure explanation the source material itself did not anticipate: increasing retail and algorithmic
awareness of exactly this kind of closing-imbalance dynamic (which has become considerably more discussed and
tradeable-around in recent years) could plausibly be competing away an edge that was real and stronger
earlier in this project's own sample. This is offered as a plausible, NOT established, explanation — not
tested here, and not a basis for any further action on this same result (RESEARCH_RULES.md 0.7).

## What this does and does not affect

The raw imbalance-number-based version of this mechanism (catalog entries 4/6's own primary claim) remains
correctly closed as data-blocked (paid Bloomberg feed), unaffected by this trial either way. Does not reopen
or touch any other closed hypothesis, including the already-closed VXN-closing-window check (a different
window boundary, no shared construction). Per RESEARCH_RULES.md 0.7, no threshold, window width, or year-restriction
is adjusted in response to this result — a fresh, independently pre-registered hypothesis restricted to a
pre-2023 sample (explicitly checking whether the decay itself is real and worth separately characterizing) is
named as a legitimate, distinct future candidate, not adopted here.

## MNQ variant budget

Logged as trial `H_IIIIIII_350pm_closing_momentum_mnq` in `reports/variant_budget_log.jsonl`. **MNQ variant
budget: 190 of 205 used, 15 remaining.**
