# Evidence-Gathering: Bar-to-Bar Return Autocorrelation Across Conventional and Unconventional Bar Lengths — No Tradeable Edge Anywhere

**Owner-directed candidate**, second pass on the unconventional-timeframe idea, applied to a fresh, distinct
mechanism from yesterday's ORB/first-last-momentum sweep: **within-session, bar-to-bar (lag-1) return
autocorrelation**, tested across 16 bar lengths (8 unconventional: 2/7/13/22/37/47/67/90min; 8 conventional
control: 1/5/10/15/20/30/45/60min). Real academic grounding (0.6): classic microstructure territory (Lo &
MacKinlay 1988 and descendants) — very short bars typically show autocorrelation from bid-ask bounce/order-
flow persistence, which can behave differently as bars lengthen. **Not a pre-registered hypothesis test.**
Multiple-testing risk stated up front: naive Bonferroni bar for 16 tries is p < 0.0031.

## 1. Results — full sweep

| Bar | Type | n | r | p |
|---|---|---|---|---|
| 1min | conventional | 396,071 | +0.0197 | **0.0000** |
| 2min | unconventional | 197,017 | −0.0002 | 0.9933 |
| 5min | conventional | 78,186 | −0.0074 | 0.2347 |
| 7min | unconventional | 54,840 | −0.0133 | 0.0973 |
| 10min | conventional | 38,571 | −0.0082 | 0.3213 |
| 13min | unconventional | 29,430 | +0.0111 | 0.2860 |
| 15min | conventional | 25,371 | +0.0232 | **0.0133** |
| 20min | conventional | 18,256 | +0.0125 | 0.2367 |
| 22min | unconventional | 16,232 | +0.0055 | 0.6360 |
| 30min | conventional | 12,163 | +0.0222 | 0.1167 |
| 37min | unconventional | 9,115 | −0.0079 | 0.6173 |
| 45min | conventional | 7,087 | −0.0106 | 0.5093 |
| 47min | unconventional | 7,081 | +0.0106 | 0.5500 |
| 60min | conventional | 5,053 | −0.0075 | 0.7153 |
| 67min | unconventional | 4,055 | −0.0088 | 0.7073 |
| 90min | unconventional | 2,993 | +0.0243 | 0.3287 |

**Only two windows cross p<0.05 — both are conventional (1min, 15min), not unconventional.** Every single
unconventional window is a clean null. No support whatsoever for the "unconventional windows are less
crowded/reveal more" theory in this mechanism either — the pattern from yesterday's sweep repeats exactly.

## 2. The 1-minute "hit," investigated properly rather than dismissed or reported at face value

The 1-minute result (p=0.0000, n=396,071) deserved a real look — that combination (tiny p-value, enormous
sample) is the classic signature of statistical significance driven by sample size rather than a meaningful
effect, and needed a cost check before any conclusion, per RESEARCH_RULES.md 0.4.

**Trading-rule check** (sign of bar t's return predicts bar t+1): gross mean = **+0.100pt/bar**, still
p=0.0000 given the huge n.

**Cost-realism check**, using this project's own standard round-trip cost tiers (LOW/MEDIUM/HIGH = 0.5/1.0/
2.0pt, from `phase7_hypothesis_s_cost_viability.py`):

| Cost tier | Net mean | p |
|---|---|---|
| Gross | +0.1003pt/bar | 0.0000 |
| LOW (0.5pt RT) | **−0.3997pt/bar** | 0.0000 |
| MEDIUM (1.0pt RT) | −0.8997pt/bar | 0.0000 |
| HIGH (2.0pt RT) | −1.8997pt/bar | 0.0000 |

**Even at this project's own most optimistic cost assumption, the edge flips to a decisively significant
loss.** The gross +0.10pt/bar edge doesn't cover even half of the cheapest realistic round-trip cost
(0.5pt) — this is a real, statistically genuine microstructure artifact (not noise — the effect itself is
there), but not remotely economically tradeable, exactly the well-documented pattern the source literature
predicts for very-short-bar autocorrelation (bid-ask bounce/microstructure noise, not a retail-accessible
signal).

The 15-minute hit (p=0.0133) does not clear the Bonferroni bar for 16 tries (p<0.0031) and its own trading
rule was already only marginal (p=0.0500) before any cost was applied — not pursued further.

## 3. Disposition

**Closed. No tradeable edge at any bar length, conventional or unconventional.** This is the second sweep in
a row (after yesterday's ORB/first-last-momentum test) to find that unconventional window lengths behave
identically to conventional ones — both null, with occasional non-generalizing statistical noise. The one
technically-real result (1-minute autocorrelation) is a textbook case of statistical-significance-without-
economic-significance, closed properly with a cost check rather than either oversold or ignored. No
variant-budget cost.
