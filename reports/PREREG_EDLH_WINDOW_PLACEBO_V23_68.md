# EDLH: is 15:00 special? Window placebo, two-era (pre-registered 2026-10-02, before computing)

**For each window start T ∈ {13:30, 14:00, 14:30, 15:00}:**
- move = open → close(T);
- the event is the causal top decile of |move| / its 20-day mean (prior 250 days);
- continuation = sign(move) × close(T) → close(T + 30 min), in bp (gross).

**Predictions:**
- **Bond-close/15:00-specific:** the T=15:00 window >> the others in both eras.
- **Generic extreme-day momentum:** all windows similar.

**Reported:** by window × sub-period (2012-15, 2016-19, 2020-22, 2023-25). No adoption from this test; it is a mechanism diagnostic.


## RESULT (2026-10-02, `scripts/edlh_window_placebo.py`): 15:00 IS special
- Continuation on extreme-move days, bp (all eras): 13:30 +0.32, 14:00 -0.26, 14:30 +1.09, **15:00 +5.09**.
- Only the 15:00 window is positive in all 4 sub-periods (+3.0 / +2.1 / +11.1 / +7.1). The others are mixed around 0.
- **Reading:** EDLH is not generic extreme-day momentum. It is tied to the 15:00 ET clock. Candidate explanations (a reasonable hypothesis, untested): the 15:00 ET Treasury cash/futures close and settlement, or afternoon institutional execution starting at 15:00. This strengthens EDLH's specificity (a placebo-type pass), but the mechanism is still UNRESOLVED.
