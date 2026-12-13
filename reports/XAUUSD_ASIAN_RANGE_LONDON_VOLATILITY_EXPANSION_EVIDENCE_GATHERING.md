# XAU/USD — Does a Narrow Asian Range Predict a Larger London Range ("Coiled Spring")?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.73)
**Status:** Discovery-phase screen, Question A (magnitude) only (RESEARCH_RULES.md §6). Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_asian_range_london_volatility_expansion.py`

## 1. Motivation

A genuinely fresh, MAGNITUDE-ONLY construction distinct from both (a) the already-tested generic rolling-window range-compression screen (v20.15, a directional question, clean NULL after a data-quality fix) and (b) the established Asian-range/London-breakout DIRECTION finding (v22.67-69, which uses the Asian range as a reference level, not a magnitude predictor). Tests a session-specific "coiled spring" account: does a narrower-than-usual Asian/Tokyo session range predict a LARGER subsequent London-session realized range or volatility? Grounded in the same near-critical-clustering account already used successfully as a magnitude predictor on MNQ (v22.1, PROMISING/EXPLORATORY).

## 2. Mechanism (Question A only — no directional claim, RESEARCH_RULES.md §6)

A narrow Asian range reflects genuine, unresolved uncertainty/low activity pending London's own much larger participation — the book's own near-critical-Hawkes/clustering account (Bouchaud et al. 2018) predicts a quieter, lower-activity precursor period is associated with LARGER, not smaller, forward volatility once activity resumes.

## 3. Construction

Asian range = high−low of that UTC date's own "tokyo"-labeled bars; London realized range/volatility = high−low and std of 1-minute log returns of that same date's own "london"-labeled bars. Asian range split into terciles within each block (a within-block simplification, disclosed as such — a live version would use a trailing rolling percentile). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Measure | narrow mean | wide mean | diff (narrow−wide) | p |
|---|---|---|---|---|---|
| Dev | London range | 9.488 | 9.519 | −0.031 | 0.7853 |
| Dev | London vol (1m log-ret std) | 0.000210 | 0.000206 | +0.000004 | 0.9953 |
| Val | London range | 11.989 | 15.273 | −3.285 | 0.1167 |
| Val | London vol (1m log-ret std) | 0.000184 | 0.000170 | +0.000014 | 0.9520 |

## 5. Interpretation

**A clean null on both magnitude measures.** Neither the range measure nor the volatility measure shows a significant difference between narrow- and wide-Asian-range days in either block. The two measures are not even internally consistent with each other: the range measure leans toward narrow-Asian-range days having a SMALLER (not larger) subsequent London range in both blocks — weakly contradicting the coiled-spring account — while the volatility measure leans (very weakly, and only in validation) toward narrow-Asian-range days having slightly LARGER subsequent volatility, consistent with the coiled-spring account. Given neither cell approaches significance and the two measures disagree on direction, this reads as noise rather than a genuine, if small, effect being diluted.

**Classified NULL for the coiled-spring magnitude hypothesis.** Unlike MNQ's own clustering-ratio classifier (v22.1), which found a decisive, well-replicated magnitude relationship using a continuous, rolling Fano-factor construction, this simpler cross-sectional (Asian-range-tercile) framing shows no detectable relationship on XAU/USD's own session structure. Does not rule out a more carefully constructed rolling clustering-ratio analogue for XAU/USD — not pursued here to avoid post-hoc re-specification (Part I §12).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
