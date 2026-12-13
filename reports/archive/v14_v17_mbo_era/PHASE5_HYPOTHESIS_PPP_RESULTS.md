# MNQ Phase 5 — Hypothesis PPP Results: NOT SUPPORTED — Correctly Signed, Genuine Near-Miss

**Result: NOT SUPPORTED — correctly signed on both gates, but Gate 1 falls short of significance.** Executed
exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_PPP_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_ppp_jobless_claims.py`.

## 1. Result

Dev block (2020-2023), frozen top-quartile claims-increase threshold (≥5,000):

| Metric | Value |
|---|---|
| Qualifying weeks (of 209 total) | 56 |
| Gate 1 correlation (claims_change vs. long trade return, predicted POSITIVE) | r=+0.1553, p=0.0970 |
| Gate 2 (sequential, n=56) mean edge | +86.5446 pts, p=0.1530, clears the 2.0pt floor |

**Gate 1 (dev correlation, predicted POSITIVE): FAIL — correctly signed, a genuine near-miss (p=0.097), not a
clean rejection.** Gate 2's own mean is large and correctly directioned but likewise not independently
significant (p=0.153). Per the pre-registered rule requiring both gates to independently clear p<0.05, the
hypothesis is NOT SUPPORTED regardless of Gate 2's economically encouraging magnitude. Per the pre-registration,
the validation block was correctly not touched.

## 2. Interpretation

This is the most encouraging-looking near-miss among this session's several fresh macro/sentiment candidates
(MMM, NNN, OOO were each either wrong-signed or a much cleaner null) — the "bad-news-is-good-news" discount-
rate framing predicted the LESS obvious of two possible directions and got it right in sign, with an
economically large mean edge (+86.5pt on qualifying weeks). It simply does not clear this project's own
significance bar at n=56. This joins FFF/GGG/HHH/OOO as a fifth data point in the broader "rates/discount-rate
channel" family, all correctly-signed-or-plausible but none independently significant — a genuinely consistent
pattern across five differently-constructed measurements of the same broad economic idea (bond yields, a bond
auction, and now labor-market data), worth naming as a coherent whole rather than five unrelated near-misses.

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen Gate 1 rule. Not chased with a different threshold, claims measure
(e.g. continuing claims instead of initial), or horizon per RESEARCH_RULES.md 0.7's discipline — a genuine near-miss is
still closed, not re-tried with a loosened rule.

## 4. Variant budget

MNQ trial, spending 1 of 3 remaining. **MNQ track: 93 of 95 used, 2 remaining.**
