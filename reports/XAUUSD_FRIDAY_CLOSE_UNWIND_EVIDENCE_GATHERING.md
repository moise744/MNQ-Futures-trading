# XAU/USD — Does the Week's Own Trend Reverse into Friday's NY Close ("Weekend Unwind")?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.71)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_friday_close_unwind_evidence_gathering.py`

## 1. Motivation

A genuinely fresh weekly-cycle construction never tested on this track. Distinct from the already-tested weekend-gap family (MNQ's own v22.43, which tests the GAP itself — Friday close to Sunday reopen): this tests whether the WEEK'S OWN ACCUMULATED TREND (Monday through Thursday) predicts a reversal specifically in Friday's own final NY-session hour — a pre-weekend positioning mechanism, not a post-weekend gap-fill mechanism.

## 2. Mechanism (named loser, Part II §II.6)

**Unwind account**: traders carrying a directional position accumulated over the week may reduce or square it ahead of the weekend to avoid gap risk on the week's own final session — a mechanically reversing flow relative to the week's own prevailing direction, wrong-footing traders who extrapolate the week's trend into Friday's close. **Continuation account**: genuine information driving the week's trend simply continues into Friday's close, no special unwind effect. Both tested with equal seriousness.

## 3. Construction

NY-session-only. Week return = cumulative NY-session return from Monday's own NY-session open through Thursday's own NY-session close (skipping weeks missing a genuine Monday or Thursday). Target = Friday's own final 60 minutes of the NY session, signed onto the week return's own direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n Fridays | mean (signed onto week trend) | p |
|---|---|---|---|
| Dev | 156 | −0.000069 | 0.5553 (reversal-leaning) |
| Val | 156 | +0.000143 | 0.0933 (continuation-leaning) |

## 5. Interpretation

**A clean null.** Neither block is significant, and the sign flips entirely between blocks — not a fade of a real effect, a genuine inconsistency. No detectable "weekend unwind" reversal pattern on XAU/USD's own Friday close.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
