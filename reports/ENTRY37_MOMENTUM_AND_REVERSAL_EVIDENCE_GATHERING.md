# Evidence-Gathering: Kevin Davey's Entry #37 "New High With Consecutive Highs" — Both Directions Tested, Both Lose

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `books/entry-and-exit-
confessions-of-a-champion-trader-...pdf` (Kevin J. Davey), Entry #37, extracted from the book's own precise
TradeStation code (p.141) — already logged as candidate #138 in `reports/PHASE1_ENTRYEXIT_NOTES.md` (this
project's own original Phase 1 book-reading cycle, never formally tested until now), with the author's own
explicit, above-average-confidence targeted guidance: *"I have used it in currencies and metals. The reverse
might work really well in stocks and stock indices."*

## Construction, extracted verbatim from the source

`xbars=10` (the book's own default). Long-momentum signal (all 4 conditions on the close): (1) close > highest
high of the last 10 bars as of the prior bar, (2) close > previous close, (3) close > close 3 bars ago, (4)
previous close > close 2 bars ago. Short-momentum signal: mirror image. Entry at the OPEN of the next bar
(the book's own stated timing). Stop/target: a bar-derived stop from the signal bar's own opposite extreme
(this project's own established small-stop-family convention), paired with a symmetric 1:1 target — the book
itself pairs any Entry with any of 11 generic Exit techniques, none specific to this one, so a neutral,
non-tuned exit was used rather than inventing one.

## Both directions tested — the reversal first (the author's own specific suggestion), then the original
momentum direction as a natural, already-planned second test (both are explicitly stated hypotheses in the
source material, not a same-session p-hack of a failed result)

**Reversal (the author's own suggested fade)**: `scripts/entry37_reversal_evidence_gathering.py`, self-tested.
Dev block 2020-2023: **n=34,824 trades — the largest sample this entire session has produced.** Mean=**-0.36pt**,
**p=0.0000**, win rate 38.3%. **Decisively WRONG-signed** — fading this signal loses money, clearly and
consistently (all 4 years individually significant at p=0.0000).

**Original momentum direction** (the book's own primary Entry #37, not a reversal): n=30,632. Mean=**-0.25pt**,
p=0.0012, win rate 48.0% — **also wrong-signed relative to its own prediction** (following the signal loses
too, though less severely than fading it), with 3 of 4 years individually significant.

## Interpretation

**Neither direction works with this exit design.** Since BOTH the original signal and its author-suggested
reversal lose money, the most parsimonious reading is that the tight, bar-derived 1:1 stop/target is simply
poorly matched to this signal's own typical noise level (getting whipsawed both ways), rather than a clean
resolution of "which direction is correct" — a genuinely different, wider-stop version (mirroring this
project's own established WWW→XXX precedent) is a legitimate, distinct future candidate, not tested here.
The author's own specific "reverse works well in stocks/indices" hint does NOT hold on MNQ at this
construction, disclosed plainly rather than softened.

## Disposition

Not escalated — a clean, decisive, well-powered double-negative. Closes this candidate from the Kevin Davey
book. **MNQ variant budget unaffected: 190 of 205 used, 15 remaining.**
