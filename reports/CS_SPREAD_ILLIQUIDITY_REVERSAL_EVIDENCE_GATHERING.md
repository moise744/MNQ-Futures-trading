# Evidence-Gathering: Corwin-Schultz Illiquidity-Spike Reversal — Result Was Entirely a Look-Ahead Artifact

**Not a pre-registered hypothesis test.** The most important finding here is methodological, not statistical:
this candidate initially produced the cleanest, strongest-looking result of this entire session — and it was
completely fake, caused by a subtle but serious look-ahead bug. Documented in full because catching it is more
valuable than the (false) result itself would have been.

## 1. The claim and the first-pass result

Reused `engine/features/corwin_schultz.py` (already-built project infrastructure). Mechanism: unusually wide
estimated bid-ask spread reflects acute liquidity stress; the Amihud illiquidity-premium literature suggests
price moves during such moments should partly revert once liquidity normalizes. Tested at 5/15/30/60-minute
horizons.

**First-pass result**: significant at every single horizon (p<0.0001), reversion direction exactly as
predicted, strengthening in the extreme-percentile subset (−15.8 pts vs. an unconditional −9.0 to −9.3 pts),
and — most suspiciously — consistent in sign and magnitude across all four years (2020 through 2023). This is
a cleaner, more internally consistent result than anything else produced this entire session, including
Hypothesis S itself at the Discovery stage.

## 2. Why that was treated as a red flag, not good news

Per this project's own standing discipline (an unusually clean result gets *more* scrutiny, not less — the
same instinct that caught Hypothesis R's bet-independence flaw), a control check was run before writing
anything up: trigger the identical markout methodology on raw 1-minute **true range** (high−low) instead of the
CS-spread estimate. If large-range bars mechanically revert regardless of which specific measure flags them,
the CS-spread result would just be a generic large-bar-reversion artifact, not a distinct signal.

**The control came back essentially null** (p between 0.23 and 0.64, tiny point estimates) — ruling out the
simplest artifact explanation. Only 26.2% of CS-spread spikes even overlapped with true-range spikes, so
CS-spread was flagging something genuinely different. This initially looked like it *strengthened* the case for
a real signal.

## 3. The actual bug, found on closer inspection of the estimator itself

Reading `corwin_schultz_spread`'s own implementation: the value returned at index *i* is computed from bar *i*
**and bar i+1** (`high.shift(-1)`, `low.shift(-1)`) — by design, and correctly documented as estimating the
spread for the *pair* (t, t+1). This is entirely appropriate for its stated descriptive purpose (estimating a
spread between two already-observed historical bars) — but the evidence-gathering script used `cs_spread[i]`
directly as an "as of bar i" trigger, then measured forward returns starting from bar i's own close. **Bar
i+1's data — already baked into the trigger signal — sat inside every single tested forward-return window.**
This is unambiguous look-ahead contamination: the "reversion" being measured was partly the CS-spread
estimator already having seen the future bar it was then being scored against.

## 4. Corrected result: nothing survives

Re-run with the signal properly lagged (`cs_spread.shift(1)`, so the value used at bar i is the (i-1, i) pair
estimate, fully known by bar i's own close):

| Horizon | Original (bugged) | Corrected (causal) |
|---|---|---|
| 5m | −8.98 pts, p<0.0001 | +0.10 pts, p=0.698 |
| 15m | −9.12 pts, p<0.0001 | +0.19 pts, p=0.614 |
| 30m | −9.29 pts, p<0.0001 | +1.07 pts, p=0.052 |
| 60m | −9.26 pts, p<0.0001 | +1.39 pts, p=0.077 |

**The entire effect vanishes.** What survives (30m/60m) doesn't even clear significance, and where it leans at
all, it's in the *opposite* direction (mild continuation, not reversion) from the original claim. Extreme
subset and year-by-year regime checks are similarly null/inconsistent once corrected.

## 5. Disposition

**Closed at the Discovery stage — a clean null once measured correctly.** `engine/features/corwin_schultz.py`
has been updated with an explicit look-ahead warning and the required `.shift(1)` correction for any future
caller, so this specific mistake cannot recur silently. This is treated as a genuine, valuable outcome of the
session's discipline, not a wasted detour: an unusually strong, clean-looking result was caught and traced to
its actual cause — a subtle indexing bug in shared infrastructure — before it was ever reported as a finding,
exactly the standard this project holds every result to.
