# MNQ Phase 5 — Hypothesis OOO Results: NOT SUPPORTED — Correctly-Signed Correlation, But Net-Negative Mean Outcome

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_OOO_PREREGISTRATION.md`. Script: `scripts/phase5_hypothesis_ooo_treasury_auction_demand.py`.

## 1. Result

Dev block (2020-2023), frozen bottom-quartile `bid_to_cover_ratio` threshold (≤2.3475):

| Metric | Value |
|---|---|
| Qualifying auctions (of 72 combined 7Y/10Y) | 18 |
| Min gap between qualifying entry dates | 12 calendar days (confirms non-overlapping construction) |
| Gate 1 correlation (bid_to_cover level vs. short trade return, predicted POSITIVE) | r=+0.1711, p=0.2670 |
| Gate 2 mean edge (short MNQ, n=18) | −55.2361 pts, p=0.2690 |

**Gate 1 (dev correlation, predicted POSITIVE): FAIL — correctly signed, but not significant** (n=18, genuinely
underpowered, disclosed as a risk in the pre-registration itself given the tension between mechanism
specificity and event frequency). **Gate 2 (dev cost floor): FAIL** — the qualifying subset's own mean outcome
is net NEGATIVE (shorting MNQ the day after a weak 7Y/10Y auction lost money on average over this sample), the
more economically decisive of the two findings. Per the pre-registration, the validation block was correctly
not touched.

## 2. Interpretation

A genuine tension in this result, stated honestly rather than resolved either way: Gate 1's own correlation
*sign* is consistent with the stated mechanism (within the qualifying weak-demand subset, more-extreme weak
demand correlates with a larger short-trade payoff) — but this is not statistically distinguishable from noise
at n=18, and more importantly, the *group's own average outcome* is net negative, meaning the trade as specified
would have lost money on average over this sample regardless of the internal correlation structure. This is
the fourth trial in the broader rates/discount-rate-channel family this session (after FFF/GGG/HHH, all
correctly-signed-but-validation-short) — unlike those three, this one does not even clear its own dev-block
Gate 2, a weaker result within the same family, not a repeat of the same specific near-miss pattern.

**Power honestly disclosed, not used to justify reopening**: 18 dev-block qualifying events is a thin sample —
the same tension between mechanism specificity (10-Year alone, the purest test) and statistical power
(requiring the 7Y+10Y combination just to reach this count) flagged explicitly in the pre-registration itself.
This is a genuine, disclosed limitation of this specific construction, not grounds to retry with a looser
threshold or a different maturity combination on the same look (RESEARCH_RULES.md 0.7).

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen rule. Not chased with a different threshold, maturity combination, or
horizon. Adds a fourth data point to this session's broader "rates/discount-rate channel" family pattern
(FFF/GGG/HHH/OOO), now 4-for-4 NOT SUPPORTED across genuinely distinct constructions (continuous breakeven
composite, raw real-yield level, agreement filter, and now discrete auction-demand events).

## 4. Variant budget

MNQ trial, spending 1 of 4 remaining. **MNQ track: 92 of 95 used, 3 remaining.**
