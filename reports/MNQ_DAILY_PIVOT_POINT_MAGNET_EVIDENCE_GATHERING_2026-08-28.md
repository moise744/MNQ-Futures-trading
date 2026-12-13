# Evidence-Gathering — Daily Pivot Point as a Same-Day "Magnet" for MNQ

**Not a pre-registered hypothesis test. Closed entirely at the Discovery stage (RESEARCH_RULES.md 0.15/0.20). No
variant-budget cost — MNQ budget remains 168/175 used, 7 remaining, unaffected.**

## Why this was checked

The FX & XAU/USD track tested a **monthly** pivot-point "magnet" mechanism (Kathy Lien seed #158, Rob
Booker) across all three FX pairs (Hypotheses Y/X on USD/JPY, EUR/USD, GBP/USD) — none supported, no
pair showing anything resembling a real effect. This exact construction, at the classic **daily**
resolution most commonly used for day-trading (not monthly), had never been checked against MNQ —
confirmed via search, zero prior hits. Daily pivots are a much more natural fit for this track's own
scalping/intraday execution mandate (RESEARCH_RULES.md 0.25) than the FX track's own monthly framing.

**Mechanism**: `pivot = (prior day's high + low + close) / 3`, a classic day-trading reference level.
The "magnet" claim: price that opens far from the pivot on a given day is drawn back toward it over the
course of that session (mean reversion of the day's own open-to-close return, conditioned on the open's
own distance from the pivot).

## Method and result

Computed daily RTH OHLC for MNQ, dev block only (2020-2023), pivot from the prior day's own H+L+C,
`open_dist_from_pivot = open - pivot`, target = that day's own close-to-open return, predicted sign
negative (reversion toward the pivot).

**Result: an essentially exact, well-powered null.** r=-0.0059, p=0.8504, n=1,031 — as decisive a null
as this project has produced for any raw-edge test. Year-by-year: 2020 wrong-signed (r=+0.05), 2021/
2022/2023 correctly signed but each individually far from significant (r=-0.02 to -0.04, p>0.5 every
year).

## Disposition

**Closed at the Discovery stage, decisively.** Not escalated to a formal hypothesis — there is no hint
of a real effect anywhere in this data to build a case for spending one of this project's scarce
remaining trials. This mirrors the FX track's own finding at monthly resolution: the classic pivot-
point "magnet" claim shows no real effect on either instrument at either timescale checked so far.

## What does not change

No prior hypothesis's own disposition is affected. MNQ variant budget: 168 of 175 used, 7 remaining,
unaffected.
