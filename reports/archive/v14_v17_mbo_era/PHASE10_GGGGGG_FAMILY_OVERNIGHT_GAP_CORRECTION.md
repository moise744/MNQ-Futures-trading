# CRITICAL CORRECTION — H_GGGGGG, H_HHHHHH, and H_IIIIII (the "confirmed touch" and "top-tercile overshoot"
refinements of H_CCCCCC) are, once the same overnight-gap contamination already found in H_FFFFFF is
checked for, overwhelmingly an overnight-gap artifact — not a genuine intraday "rejection vs. acceptance"
phenomenon.

**Context, and why this check was run.** While auditing whether "rejection versus acceptance around
important levels" is a genuinely untested MNQ mechanism (per the owner's own explicit request to check before
spending any of the 3 remaining variant-budget trials), this family — H_CCCCCC (raw prior-day-level touch,
SUPPORTED) → H_GGGGGG (touch CONFIRMED by the same bar's own close ending beyond the level, SUPPORTED,
"strongest raw-edge result this project's entire MNQ Scalping Edge Discovery sub-direction has produced") →
H_HHHHHH (an executed-trade design on GGGGGG's signal, SUPPORTED) → H_IIIIII (the same executed design
restricted to the top tercile of overshoot magnitude, SUPPORTED, explicitly described in RESEARCH_RULES.md as
**"THE LARGEST-MAGNITUDE RESULT this project's entire MNQ track has produced"**) — appeared, on its face,
to already be a fully-validated instance of exactly this mechanism. `reports/PHASE10_FFFFFF_REPLAY_
VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md` (2026-08-27) had already found that H_FFFFFF's own reported edge
was 96.7% driven by overnight-gap "touches" a real, deployed script cannot trade — but GGGGGG, HHHHHH, and
IIIIII were built and closed (RESEARCH_RULES.md v17.351-v17.354) using the **same underlying touch-detection code**
(`find_first_touches`, `prior_day_high_low_reversion_evidence_gathering.py`) and were **never re-checked**
for the identical issue. This gap in due diligence was found and closed here.

## 1. What the contamination is

`find_first_touches` scans only RTH (post-09:30) bars for the first bar whose own high/low reaches yesterday's
RTH high or low — but it does not distinguish a bar that reaches the level from **within** the session from
a bar whose own **open is already past the level**, because the level was crossed overnight (Globex session,
09:30 open itself). The latter is registered as "touch_bar = 0" (the day's very first RTH bar) and is, in
substance, an **overnight gap**, not an intraday market reaction to the level. This is exactly the mechanism
already diagnosed for H_FFFFFF.

## 2. Result — H_GGGGGG's own "confirmed touch" population

| Block | Subset | n | % of total | Mean continuation move | p |
|---|---|---|---|---|---|
| Dev (2020-2023) | Full (as reported) | 672 | 100% | +42.7478pt | 0.0000 |
| Dev | **Bar-0 (overnight gap)** | 399 | **59.4%** | +72.3321pt | 0.0000 |
| Dev | **Intraday-only (touch_bar>0)** | 273 | **40.6%** | **−0.4908pt** | **0.8892** |
| Validation (2024) | Full (as reported) | 167 | 100% | +55.6392pt | 0.0000 |
| Validation | **Bar-0 (overnight gap)** | 102 | **61.1%** | +92.5539pt | 0.0000 |
| Validation | **Intraday-only (touch_bar>0)** | 65 | **38.9%** | **−2.2885pt** | **0.6973** |

**The genuinely intraday-only population — touches that occur during the RTH session itself, not at the
overnight-gapped opening bar — shows essentially exactly zero effect in both blocks**, not merely a weaker
version of the reported edge. GGGGGG's own headline "strongest raw-edge result this project has produced" is
overwhelmingly (59-61% of its own population, and effectively 100% of its own statistical significance)
driven by the overnight-gap subset alone.

## 3. Result — H_IIIIII's own "top-tercile overshoot" population (the project's stated largest-magnitude finding)

Verified against IIIIII's own exact `top_tercile_touches`/`base_build_trades` functions, reproducing its own
published n=331 (dev) / n=75 (validation) executed-trade counts exactly (frozen threshold 17.00pt, matching
IIIIII's own published figure):

| Block | Subset | n | % of executed trades | Mean net trade return | p |
|---|---|---|---|---|---|
| Dev | Full (as reported) | 331 | 100% | +82.2621pt | 0.0000 |
| Dev | Bar-0 (overnight gap) | **323** | **97.6%** | +83.5294pt | 0.0000 |
| Dev | Intraday-only | **8** | **2.4%** | +31.0938pt | 0.0175 (n=8, unreliable) |
| Validation | Full (as reported) | 75 | 100% | +114.5133pt | 0.0000 |
| Validation | Bar-0 (overnight gap) | **72** | **96.0%** | +119.4861pt | 0.0000 |
| Validation | Intraday-only | **3** | **4.0%** | (n=3, far too few to test) | — |

**IIIIII's own "top tercile of overshoot magnitude" — this project's own stated single largest-magnitude
result — is 97.6% (dev) and 96.0% (validation) overnight-gap-driven.** This is not a dilution of a real
effect by gap contamination — restricting to the largest overshoots essentially selects *for* overnight
gaps specifically (a gap can jump the price a large distance in one tick; a genuine intraday touch-and-
close-beyond within one 1-minute bar during active RTH trading rarely overshoots by anywhere near as much).
The magnitude filter that IIIIII itself credited with finding "the largest-magnitude result this project's
entire MNQ track has produced" was, in substance, overwhelmingly a filter for overnight gaps. The tiny
surviving intraday subset (n=8 dev, n=3 validation) is far too thin to draw any conclusion from — it is
disclosed here for completeness, not treated as evidence either way.

**H_HHHHHH's own executed-trade population (verified precisely, matching its own published n=660/155
exactly)** tells a more nuanced story than GGGGGG's raw-signal check above, and it is the single most
important finding in this whole correction:

| Block | Subset | n | % of total | Mean net trade return | p |
|---|---|---|---|---|---|
| Dev | Full (as reported) | 660 | 100% | +44.3648pt | 0.0000 |
| Dev | Bar-0 (overnight gap) | 388 | 58.8% | +71.2101pt | 0.0000 |
| Dev | **Intraday-only (touch_bar>0)** | **272** | **41.2%** | **+6.0708pt** | **0.0030** |
| Validation | Full (as reported) | 155 | 100% | +60.4677pt | 0.0000 |
| Validation | Bar-0 (overnight gap) | 93 | 60.0% | +93.9167pt | 0.0000 |
| Validation | **Intraday-only (touch_bar>0)** | **62** | **40.0%** | **+10.2944pt** | **0.0267** |

**HHHHHH's own headline figure is still overwhelmingly gap-driven** — the bar-0 subset alone (+71.21pt dev /
+93.92pt validation) is far larger than the intraday-only subset — but unlike GGGGGG's own raw signal
(which collapsed to an exact null once gaps were excluded), **HHHHHH's own execution design (entry at
touch_price, a 0.5×ATR(20) stop, a 10-minute time exit) leaves a small, statistically significant,
correctly-signed, materiality-clearing residual in the genuinely intraday-only population, independently in
BOTH blocks** (dev: +6.07pt, comfortably above the 2.0pt floor, p=0.003; validation: +10.29pt, also above
the floor and LARGER than dev, p=0.027 — matching the pattern seen throughout this entire signal family
where the validation-block effect exceeds the dev-block one). This is a genuinely new Discovery-phase
observation, not previously computed by any prior trial in this family, and is treated as exactly that below
— not escalated on the strength of this same look, per RESEARCH_RULES.md 0.7's discipline (see §7).

## 4. What this means for "rejection vs. acceptance around important levels" as a candidate mechanism

This directly and materially changes the answer to whether "rejection versus acceptance around important
levels" is an already-tested MNQ mechanism. Before this check, GGGGGG/HHHHHH/IIIIII appeared to be a strong,
validated instance of exactly this idea (a bar's own close ending beyond a level, i.e. "acceptance," versus
closing back at/inside it, i.e. "rejection," on the SAME bar). **Once the overnight-gap contamination is
removed, the genuinely intraday version of this exact classification is a clean, uninformative null in both
blocks** (dev: n=273, mean=−0.49pt, p=0.89; validation: n=65, mean=−2.29pt, p=0.70) — not a near-miss, not a
weaker-but-real effect, a null indistinguishable from chance. **"Rejection versus acceptance" at prior-day
RTH levels, properly isolated from overnight gaps, has therefore NOT been shown to work on MNQ** — it was
previously believed to be a solved, validated mechanism; it is now more accurately described as tested and
found null.

This is a materially different, and more sobering, answer than "already extensively validated" — it belongs
in the same honest ledger as the ICT liquidity-sweep (real but economically trivial and not durable beyond 5
minutes), the ICT market-structure-shift/CHoCH (significantly wrong-signed), the opening-box reentry-vs-hold
regime (correctly-signed-in-aggregate but not significant and year-unstable), and the ~10 free directional
checks already closed in `MNQ_VOLATILITY_TO_DIRECTION_TRANSLATION_INVESTIGATION_2026-08-28.md` — **every
concrete "rejection/acceptance/sweep/failed-breakout" construction this project has tried, at every scale
tested (1-minute microstructure fractals, the 30-minute opening range, and now the prior-day RTH high/low),
comes back null, trivial, unstable, or (as shown here) an artifact once corrected for realistic entry.**

## 5. What does not change

**H_CCCCCC's own frozen disposition is unaffected.** CCCCCC's own raw-edge measurement (touch_price → the
30-minute-forward CLOSE, an idealized measurement explicitly disclosed as "no entry-fill assumption... not
yet a trading strategy," RESEARCH_RULES.md 0.2) is a different, narrower claim than GGGGGG/HHHHHH/IIIIII's own
executed-trade or confirmation-filtered claims — this correction does not re-examine or reopen CCCCCC's own
disposition (RESEARCH_RULES.md 0.7/0.22), only the downstream refinements built on top of it. H_DDDDDD's and
H_EEEEEE's own dispositions (already flagged, per `strategies/README.md`, as sharing FFFFFF's own
construction and therefore presumed similarly affected) are likewise unaffected in disposition, only in how
much weight their own already-flagged-as-affected results should carry.

**Every other validation standard (0.5, 0.6, 0.7, 0.8, 0.19, 0.20, 0.22) is unaffected in substance.** No
variant-budget trial is spent — this corrects the interpretation of already-logged, already-closed results,
exactly matching the precedent and scope of the FFFFFF correction itself, which was likewise not logged as a
new trial. **MNQ variant budget: 172 of 175 used, 3 remaining — unaffected by this entry.**

## 6. What this changes for the ongoing "can we find a genuinely new directional mechanism" audit

None of GGGGGG/HHHHHH/IIIIII were ever promoted to `strategies/` (only FFFFFF was, already corrected there
2026-08-27) — so no live deployment recommendation is affected. IIIIII's own top-tercile-magnitude refinement
is now closed off as a candidate for anything further — it is, in substance, almost entirely a gap-detection
filter, not a genuine intraday phenomenon, and the interaction-with-volatility-regime idea explicitly
considered before this correction would have been built on that same collapsed foundation.

**§2's HHHHHH finding is different, genuinely interesting, and honestly cannot be formally validated from
this project's own currently-owned MNQ data — stated plainly, not glossed over.** The genuinely intraday-only
subset of HHHHHH's own already-validated confirmed-touch execution design (touch_bar>0, excluding every
overnight-gap touch) shows a small but statistically real, materiality-clearing, correctly-signed effect
independently in BOTH the dev block (n=272, +6.07pt, p=0.003) and the validation block (n=62, +10.29pt,
p=0.027, larger than dev) — a genuinely new observation, never previously isolated by any trial in this
family, and a substantively more modest, more credible claim than HHHHHH's own headline (gap-inflated)
figure.

**Why this is NOT proposed as a fresh, formally pre-registered Phase 5 trial, and why no variant-budget
trial should be spent trying to confirm it right now**: computing this finding required examining BOTH the
dev block AND the validation block together, in the same diagnostic pass, to separate the gap-driven and
intraday-only subsets in each. This is fundamentally different from this project's own established, permitted
pattern of Discovery-phase peeking at dev-block-ONLY data before a formal pre-registration (RESEARCH_RULES.md 0.20) —
here, the validation block's own result is already known, not merely the development block's. A "formal"
re-registration and re-run of this exact construction on the identical 2020-2023/2024 split would not be a
genuinely blind test; it would simply reproduce a result already seen. And no further genuinely out-of-sample
MNQ data exists to test it against instead: the project's own one-shot 2025 holdout is already permanently
spent (on the unrelated Monday-RTH strategy, per `reports/MNQ_VOLATILITY_TO_DIRECTION_TRANSLATION_
INVESTIGATION_2026-08-28.md` and project memory), and manufacturing a new, never-before-used split (e.g. a
different year boundary) specifically because the existing one is already "used up" would itself be exactly
the kind of post-hoc, result-driven re-specification RESEARCH_RULES.md 0.7 exists to prevent.

**Honest disposition**: this is a genuine, disclosed Discovery-phase-only finding — real by every measure
available (correctly signed, materiality-clearing, p<0.05, in a genuine chronological walk-forward
structure, on an already-independently-validated execution design), but **not independently confirmed**, and
not eligible to be labeled SUPPORTED or spent as a formal trial under this project's own standards. It is
recorded here as a well-motivated candidate for the future — if new MNQ data beyond 2025 becomes available,
or if the owner decides a different validation approach is warranted — not adopted or acted on now. No trial
is spent on it (RESEARCH_RULES.md 0.7/0.20).
