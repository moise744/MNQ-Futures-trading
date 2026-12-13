# XAU/USD — Does the "Session-Transition Fade" Generalize to London-Range/NY-Open?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.70)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_london_range_ny_breakout_evidence_gathering.py`

## 1. Motivation

A natural generalization test of the program's own strongest recent finding — the Asian-range/London-open breakout fade ("Judas swing," v22.67-69, PROMISING/EXPLORATORY). Rather than mining the same event population further, this asks a genuine scoping question: does the same "fade the next session's own initial break of the prior session's own range" mechanism generalize to a DIFFERENT session pair — the London session's own range broken at the New York open? Either outcome is informative: generalization would strengthen the case for a general session-transition mechanism; non-generalization would sharpen (not weaken) the original finding's own specificity, exactly as the overnight-level/round-number replication tests did for `MNQ_CAA1` (v22.23-24).

## 2. Mechanism (named loser, Part II §II.6)

The London session, while higher-participation than Tokyo, is itself thinner than the New York session specifically in gold (COMEX/NY is the natural home market for USD-denominated gold pricing) — NY's own larger participants may use the initial break of London's own range to sweep resting stops before reversing, the same account already confirmed for the Asian/London pair, applied one session later.

## 3. Construction

Identical to the parent screen's own frozen logic, with the reference range and breakout session swapped: London day's own high/low → NY session's own first close beyond it. Forward return signed onto breakout direction. Standard dev 2020-2022 / validation 2023-2025 split from the first run.

## 4. Results

| Block | Horizon | n | mean signed ret | p |
|---|---|---|---|---|
| Dev | 15m | 953 | +0.000025 | 0.6220 |
| Dev | 30m | 953 | +0.000101 | 0.1593 |
| Dev | 60m | 953 | +0.000093 | 0.3353 |
| Val | 15m | 978 | −0.000006 | 0.8720 |
| Val | 30m | 978 | −0.000010 | 0.9253 |
| Val | 60m | 978 | +0.000027 | 0.7953 |

## 5. Interpretation

**A clean null — the mechanism does NOT generalize to the London/NY session pair.** Development leans weakly continuation (opposite of the Asian/London fade direction), never approaching significance; validation is essentially flat and inconsistently signed. No cell in either block approaches significance, and the two blocks do not even agree on sign.

**This is genuinely informative, not merely a disappointing extra test.** The mechanism appears specific to the ASIAN-TO-LONDON handoff particularly — plausibly because that pair carries the largest liquidity/participation gap of any session transition on gold, the specific condition the named-loser mechanism (a materially thinner session's own range serving as swept stop-liquidity for the next, much larger session) requires. The London-to-NY handoff, by contrast, is a transition between two already high-participation sessions, where the same liquidity-gap precondition is far weaker or absent — consistent with the absence of any effect here.

**Classified NULL for the London-range/NY-breakout generalization.** Does not alter the Asian-range/London-breakout candidate's own classification (PROMISING/EXPLORATORY, v22.67-69), which remains specifically about the Asian-to-London transition — this result bounds what the finding extends to, sharpening rather than casting doubt on it.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
