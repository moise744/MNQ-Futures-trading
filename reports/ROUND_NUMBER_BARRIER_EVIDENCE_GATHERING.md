# Evidence-Gathering: Round-Number Psychological Price Barriers — Small Real "Magnet" Effect, Fails Every Cost Tier

**Not a pre-registered hypothesis test.** Genuinely new to this project (confirmed via grep) — a real,
well-established academic mechanism (Donaldson & Kim found DJIA levels at multiples of 100 act as psychological
support/resistance; Osler found analogous round-number effects in FX; the broader price-clustering literature
extends this to index futures). Tested honestly for BOTH directions (repulsion/barrier vs. magnet/attraction)
rather than assuming the classic barrier story.

## 1. A critical construction detail, applied correctly from the start

Round-number psychological levels are only meaningful against the **actual traded price** a participant sees
on screen, not this project's back-adjusted continuous series (where a "round number" doesn't correspond to a
real round number in live trading). `load_continuous_front_month` was called with **`roll_adjust=False`**
explicitly — the same lesson already captured in this session's `feedback_roll_adjust_for_absolute_levels`
memory from the futures-cash-basis candidate, applied proactively here rather than caught after a bug.

## 2. Construction and results

Tested two grids (multiples of 50 and 100 points), proximity band ±10pt, forward returns at 5/15/30/60min,
via the sign of the correlation between signed distance-from-nearest-round-level and forward return (positive
= repulsion/barrier, negative = magnet/attraction) — not assuming a direction in advance.

**50-point grid**: clean null at every horizon (p=0.23–0.73), weakly negative but never significant.

**100-point grid**: **negative (magnet) and significant at 3 of 4 horizons** — 5m p=0.013, 15m p=0.038, 30m
p=0.046, 60m p=0.43 (not significant). This says the opposite of the classic Donaldson & Kim barrier story:
price tends to continue *toward/through* round 100-point levels rather than bouncing off them.

**Follow-up (was this specific to proximity, or a generic property of price dynamics?)**: a direct
near-vs-far comparison at the 30m horizon showed the near-level subset's effect (r=−0.0073, p=0.046) is
roughly double the far-subset's (r=−0.0036, p=0.369, not significant) — suggestive that proximity matters,
though the far subset isn't a clean zero either, and the baseline (all bars) check was itself borderline
(p=0.033), so this is not a fully decisive separation.

**Economic-significance check** (the deciding factor, near-subset, 30m horizon, this project's standard cost
tiers): gross edge = **+0.2173pt/trade, marginally significant (p=0.031)** — but flips to a significant loss
at even the cheapest realistic cost: LOW (0.5pt RT) = **−0.2827pt/trade, p=0.004**; MEDIUM/HIGH both decisively
negative.

## 3. Interpretation

A small, real, statistically detectable "magnet" (not barrier) effect exists at 100-point round levels — the
huge sample size (n=284,244) makes even a tiny effect statistically visible, exactly the same signature
already seen in this session's 1-minute bar-autocorrelation candidate. But the gross edge doesn't clear even
half of the cheapest realistic round-trip cost, so it is not economically tradeable at any cost tier this
project considers plausible. Interesting as a genuine microstructure fact (round numbers appear to act as
mild magnets rather than barriers on MNQ, contrary to the classical academic story derived from the DJIA), but
not a usable edge.

## 4. Disposition

**Closed. Real but untradeable — the same "statistically genuine, economically negligible" pattern as the
1-minute bar-autocorrelation candidate.** No variant-budget cost (Discovery-phase, no decision rule applied).
