# Investigation — Can the Validated Volatility Forecasts Be Translated Into a Directional, Tradable
Scalping Strategy?

**Not a pre-registered hypothesis test. Discovery-phase groundwork (RESEARCH_RULES.md 0.15/0.20), no variant-
budget cost — MNQ budget remains 172/175 used, 3 remaining, unaffected. Owner-directed: pivot from further
predictor hunting to translating already-validated findings into a practical strategy.**

## What we have (the EDGE layer, per RESEARCH_RULES.md 0.2)

Four independently validated, well-powered raw-edge findings, all predicting the SAME thing — **forward
RTH range (magnitude)**, none predicting direction:

| Hypothesis | Predictor | Dev r | Validation r |
|---|---|---|---|
| H_XXXX | VIX level | +0.41 | +0.42 |
| H_AAAAA | MNQ's own trailing RTH range | +0.49 | +0.23 |
| H_NNNNNN | MNQ's own overnight/Globex range | +0.57 | +0.48 |
| H_PPPPPP | MNQ's own overnight/Globex volume | +0.5575 | +0.5498 |

Joint models (H_OOOOOO, H_QQQQQQ) confirm VIX, overnight range, and overnight volume each carry
genuinely independent information (R² up to 0.41 for the 3-way model). **This is a real, strong, unusually
well-replicated capability: we can identify, before the RTH session even opens, which days are likely to
see an outsized move, with more confidence than almost anything else this project has found.**

## The missing piece: none of this tells us which way

This is the central problem the owner's own request correctly identifies. Investigated three natural ways
to supply direction, all free Discovery-phase checks:

**1. Does the overnight session's own direction predict the RTH session's own direction?** Unconditional:
r=+0.031, p=0.32 (essentially zero). **Conditioned specifically on the top quartile of overnight volume**
(the days we are MOST confident will move a lot): r=−0.023, p=0.71, win rate 50.8% — a coin flip, even on
exactly the subset of days our magnitude forecast is most confident about. **The overnight session's own
direction carries no information about which way the RTH session will go**, regardless of how much
confidence we have that it will move a lot.

**2. Does trading a breakout of the opening range work better on high-predicted-volatility days?** This
was already formally tested (Hypothesis GGGGG, using the weaker single-VIX forecast) and found NOT
SUPPORTED, decisively — "as far from significance as this project's results get." The interpretation
recorded there is directly relevant here: **the classic opening-range-breakout pattern's own staleness
(already arbitraged away) applies uniformly across volatility regimes, not just to "ordinary" days** — a
stronger volatility filter would not be expected to rescue it, because the failure isn't about weak
filtering, it's about the underlying continuation mechanism itself not existing on MNQ's own 1-minute
data, independent of how confidently the day's magnitude is predicted.

**3. Does FADING the opening-range move work better on high-predicted-volatility days** (motivated by this
project's own repeatedly-documented finding that momentum-flavored MNQ signals tend to reverse, not
continue — the VVV/YYY/CCCC/UUUU family)? Checked fresh: unconditional r=+0.040, p=0.20 (weak, wrong-
signed relative to a fade prediction); **conditioned on the top quartile of overnight volume: r=−0.002,
p=0.97, win rate 46.1% — worse than a coin flip.** No signal here either.

## A genuinely encouraging finding buried in the negative results

Before concluding this is a dead end, one property of the data is worth stating clearly, since it
motivates why this is still worth pursuing rather than abandoning: **on high-predicted-volatility days,
the market's own absolute net directional move (not just its range) scales up proportionally with the
forecast.** Comparing the top and bottom quartiles of overnight-volume-predicted days: mean range is 2.07×
larger, and mean |net directional move| is 2.15× larger — essentially the same ratio. This means a
high-predicted-volatility day is not "the same proportion of chop, just bigger" — **the market genuinely
travels further in ONE direction on these days, on average, not just back and forth more.** The problem
is purely that we cannot currently tell in advance which direction that will be — not that there is
nothing directional there to find.

## Honest assessment and the real options from here

Turning a validated magnitude forecast into a directional strategy requires one of two things, and neither
has been found yet with what's been tried:

**(A) An independent directional signal to pair with the magnitude filter.** Every natural "read the early
tape" candidate tried so far (overnight direction, opening-range breakout, opening-range fade) has failed,
including specifically on the subset of days the magnitude forecast is most confident about. This project
currently has no validated, realistically-executable intraday directional signal for MNQ — the CCCCC
family (prior-day level touches) is real as a raw edge but its own realistic-execution version (H_KKKKKK)
came back decisively wrong-signed, and Monday-RTH is once-weekly, not a general intraday signal.

**(B) A direction-agnostic execution structure** — trading BOTH sides with a mechanism that only keeps
whichever position turns out to be correct (e.g., an OCO bracket placed on both sides of a reference level
early in a high-predicted-volatility session, filled in whichever direction the market actually moves).
This does not require solving direction at all — it only requires the magnitude forecast (already
validated) to be right that a big move is more likely, so that the eventual winning side's own profit
target is more likely to be reached before time runs out. This is the more promising path given what has
already failed, and is genuinely different in kind from options (1)-(3) above (none of which required an
OCO structure — they each committed to one side based on a specific signal).

## Recommendation

Given only 3 of this project's MNQ variant-budget trials remain, and given the two most natural directional
translations have now both failed (including on the specific subset the magnitude forecast is most
confident about), the honest recommendation is to design and test **(B)** — a direction-agnostic OCO
bracket around a reference level, sized/gated by the now-validated magnitude forecast, entered early in a
high-predicted-volatility session — as the next, and given budget scarcity, likely final, formal trial in
this specific translation effort, rather than trying further variations of a directional read that has now
failed three separate ways. This mirrors a construction already used once before in this project's history, on the FX & XAU/USD
track's own directional-magnitude finding (USD/JPY Hypothesis I, an OCO straddle around FOMC SEP
meetings) — a genuinely analogous "magnitude known, direction unknown" situation there, resolved via an
OCO structure rather than a directional guess — but has never been tried on MNQ, and never using this
track's own overnight-session volatility forecasts as the entry gate.

**Not yet pre-registered or spent** — presented here for the owner's own decision given how scarce the
remaining budget is, rather than committed to unilaterally.

## Follow-up (same day): the OCO-bracket idea itself checked at Discovery — also inconclusive, not
escalated

Rather than spend one of the 3 remaining trials on the recommendation above without any groundwork, built
and tested the simplest version of it for free first: reference = RTH open, bracket half-width = 0.5 x
Hypothesis OOOOOO's own fitted joint-model prediction for that day (VIX's own prior close + that
morning's own already-complete overnight range), OCO stop orders on both sides, stop back at the
reference, target at a fixed R-multiple beyond entry, time exit at RTH close.

**Result: no clear signal in any variant tried.** Unconditioned, no volatility filter, 2:1 risk:reward:
n=756 triggered days (74.3% of the dev block), mean net +2.93pt, p=0.45 — not significant, and unstable
across years (2020 slightly negative, 2021 the strongest at +9.59pt, 2022-2023 near flat). A 1:1
risk:reward variant improved the win rate slightly (54.5% vs 51.1%) but not materiality (p=0.41).
**Restricting to the TOP quartile of predicted volatility — the days the whole idea is supposed to work
best on — actually showed a NEGATIVE mean (−5.45pt)**, while the BOTTOM HALF of predicted-volatility days
showed the closest-to-significant result of anything tried (+6.00pt, p=0.10) — the opposite of the naive
expectation, and not chased further as its own new construction in this same pass (RESEARCH_RULES.md 0.7).

**Honest conclusion**: the simplest, most natural direction-agnostic bracket structure does not obviously
work either, in the handful of variants checked for free. This does not prove no direction-agnostic
structure can work — only that this specific simple version, sized this specific way, does not show a
clear signal on this project's own available data. Not escalated to a formal hypothesis (RESEARCH_RULES.md 0.21)
— spending one of 3 remaining trials on a construction that has already shown no promise in free
groundwork would not be well-motivated.

**Where this leaves the original recommendation, restated honestly**: turning the validated magnitude
forecasts into an actual tradable MNQ scalping strategy remains an open, unsolved problem after this
session's own investigation. Every natural translation tried so far — continuation breakout, reversal
fade, and a direction-agnostic OCO bracket, each in multiple variants — has failed to show a genuine
signal. This is disclosed plainly rather than dressed up, consistent with this project's own standing
communication standard (RESEARCH_RULES.md §6): the magnitude-forecasting research (H_XXXX/AAAAA/NNNNNN/PPPPPP/
OOOOOO/QQQQQQ) remains real, validated, and among this project's strongest findings — but a genuinely new
idea, not a further variant of what's already been tried, is what the remaining 3 trials should be
reserved for.

## A second follow-up (same day): does the bracket favor continuation over fade at all?

Given the OCO-bracket construction commits to CONTINUATION (buy on an upside trigger, sell on a downside
trigger), and this project's own repeatedly-documented finding is that short-horizon MNQ momentum tends to
REVERSE rather than continue, checked the mirror-opposite construction directly: identical trigger levels
and identical entry prices, but FADE the trigger instead (short on an upside trigger, long on a downside
trigger, targeting a reversion back toward the reference).

**Result: fade is actively worse, not merely unhelpful.** At a 1:1 risk:reward, fade shows mean net
−4.84pt (p=0.16); **at a 2:1 risk:reward, fade is significantly NEGATIVE: mean −8.73pt, p=0.0264, win
rate 39.2%.** This is a genuine, decisive rejection of the fade direction at this specific trigger
construction — not merely a null.

**Read together, an honest, disclosed asymmetry emerges**: continuation (the original OCO construction)
was weakly positive in every variant tried (p ranging 0.10-0.99 depending on the specific R:R and
volatility-subset combination checked); fade of the identical triggers is significantly negative. This
suggests that IF this specific magnitude-scaled breakout level carries any real directional information at
all, it modestly favors continuation over fade — consistent with, not contradicting, this project's own
already-closed Hypothesis GGGGG (a materially different, opening-range-specific breakout construction,
also found continuation-favoring-but-decisively-null there).

**Explicitly NOT escalated to a formal hypothesis, for a specific, disclosed methodological reason**: over
the course of this free Discovery-phase investigation, six or more distinct variants were checked
(continuation vs. fade × two risk:reward ratios × several volatility-subset restrictions). The single
closest-to-significant individual result (continuation, bottom-half predicted volatility, 1:1 risk:reward,
p=0.10) was found only because it was the least-bad result among this whole informal sweep — treating it
now as if it were a single, pre-specified, a priori hypothesis would be exactly the kind of post-hoc
selection-after-seeing-many-results this project's own standards (RESEARCH_RULES.md 0.7, 0.19) exist to prevent,
even though every individual check was technically "free." **Spending one of the 3 remaining trials on
this specific combination would not be well-motivated** — it would be testing the winner of an
unstructured search, not a genuinely independent hypothesis.

## Updated recommendation

Given six-plus variants of this specific idea have now been checked, with only a weak, statistically
inconclusive continuation-over-fade asymmetry to show for it, this specific translation avenue (a
magnitude-scaled bracket at the RTH open) is reasonably set aside for now (RESEARCH_RULES.md 0.21) — not because
it is proven impossible, but because further variation-hunting within this same construction would not be
well-motivated. The remaining 3 trials are best reserved for a genuinely different construction — a
different reference point (not the RTH open), a different trigger mechanism (not a fixed-width bracket),
or a materially different mechanism entirely — rather than a further parameter of this same idea.

## A third follow-up (same day): a genuinely different reference — the overnight session's own realized
high/low, not a computed width

Tried one materially different construction before concluding: instead of a symmetric, regression-derived
width around the RTH open, use the overnight session's own ACTUAL realized high and low as the OCO trigger
levels — real, already-formed levels a genuine resting-stop-order mechanism could plausibly form around
(the same logic that made H_CCCCC's prior-day-level construction work as a raw edge), rather than an
arbitrary computed distance. Restricted to days where the RTH open itself falls inside the overnight
range (a genuine breakout, not an already-past-the-level gap).

**Result: also a clean, weak null in both directions.** Continuation: n=960, mean net +0.91pt, p=0.77, win
rate 42.5%. Fade: n=960, mean net −1.34pt, p=0.68, win rate 37.8%. Neither shows a signal — this
construction does not replicate H_CCCCC's own success (which used the PRIOR DAY's RTH high/low
specifically, not the overnight session's own range), suggesting the specific reference period matters
more than the general "breakout of a real level" concept.

## Where this leaves the investigation, stated plainly

Across this session's own translation effort: two reference points (RTH open with a computed width;
overnight session's own actual high/low), two directions (continuation, fade) each, multiple risk:reward
ratios, and multiple volatility-conditioning subsets — roughly ten distinct free checks in total, none
producing a clean, defensible, pre-specifiable signal. This is disclosed honestly rather than continuing
to search for a better-looking cut, which would risk exactly the kind of post-hoc data-dredging this
project's own standards exist to prevent. **The magnitude-forecasting research itself remains this
project's strongest work; converting it into a directional MNQ scalping strategy is a genuinely hard,
still-unsolved problem** — not for lack of trying, but because the natural translation ideas checked so
far do not show real signal. Continuing to invent further bracket/breakout variants without new input is
unlikely to be more productive than it has been; the owner's own specific trading intuitions, or a
genuinely different mechanism family entirely, are more likely paths forward than further automated
searching within this same idea space.

