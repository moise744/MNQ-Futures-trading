# Evidence-Gathering: ICT "Liquidity Sweep" (Modern, Structural Framing) — Statistically Real but Economically Trivial

**Not a pre-registered hypothesis test.** Part of the owner-requested ICT deep-dive. Verified via primary-source
web research before operationalizing (RESEARCH_RULES.md §0.15).

## 1. The claim, and why this is distinct from an already-rejected candidate

A bar that makes a new N-bar swing extreme (sweeping the pool of resting stop/breakout orders that
structurally accumulate there) but closes back inside the prior range (rejecting the breakout) signals a
reversal.

**This is deliberately distinct from `PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog entry 16** (already examined
and rejected: the claim that a market maker can *see* an individual trader's specific resting stop and
deliberately targets it — rejected by a former NYSE floor market maker on structural/regulatory grounds, and
independently consistent with this project's own closed FIFO-matching research). The modern ICT framing tested
here makes no claim about who can see any specific order — it is a structural/statistical claim about where
liquidity concentrates (near recent swing extremes, a fact about common order-placement behavior, not
intent-reading), genuinely different from what catalog entry 16 already closed.

**Mechanism** (§0.6, independently developed — source gives "engineered move to grab liquidity" as pattern
language): resting stop and breakout orders cluster just beyond recent swing extremes. A large participant
needing to fill a big order may trade through that level to access the resulting liquidity pool; once
consumed, if that participant's own directional interest opposes the breakout, price reverses. **Named loser**:
breakout traders who enter on the break, providing exactly the liquidity a large opposite-direction order needs
to fill against.

**Mechanism-timeframe check (§0.16)**: liquidity provision/consumption, seconds to minutes — 1-minute OHLCV,
full 2020-2023 development block, no MBO needed.

**Distinct from closed Hypotheses G/O (§0.22)**: this signal is defined by breaking a specific *price level* (a
recent swing extreme) and closing back inside it — not a statistical return-magnitude threshold (G) or an RSI
extreme (O). Not a re-litigation of either.

## 2. Method

Rolling N-bar high/low (excluding the current bar, no lookahead). Bearish sweep: bar's high exceeds the prior
N-bar high AND its close falls back below that prior high (short entry). Bullish sweep: symmetric on the low
(long entry). Two lookback widths tested together as a stated-in-advance robustness set: N=10 and N=20 bars.
Markout at 5/15/30/60-minute horizons against the same unconditional-baseline convention used throughout.

## 3. Results

| N | Horizon | n | Mean | 95% CI | p | Baseline | Excess |
|---|---|---|---|---|---|---|---|
| 10 | 5m | 193,358 | +0.113 | [+0.048, +0.179] | **0.001** | +0.026 | +0.087 |
| 10 | 15m | 193,358 | +0.048 | [-0.079, +0.171] | 0.468 | +0.076 | -0.029 |
| 10 | 30m | 193,358 | -0.031 | [-0.216, +0.153] | 0.728 | +0.153 | -0.183 |
| 10 | 60m | 193,358 | -0.171 | [-0.430, +0.093] | 0.189 | +0.306 | -0.476 |
| 20 | 5m | 133,140 | +0.114 | [+0.032, +0.195] | **0.005** | +0.026 | +0.089 |
| 20 | 15m | 133,140 | +0.027 | [-0.142, +0.196] | 0.759 | +0.076 | -0.049 |
| 20 | 30m | 133,140 | -0.096 | [-0.359, +0.167] | 0.477 | +0.153 | -0.249 |
| 20 | 60m | 133,140 | -0.143 | [-0.523, +0.221] | 0.466 | +0.306 | -0.449 |

## 4. Interpretation

**Both lookback widths agree**: the 5-minute reversal is real and statistically significant (p=0.001 and
p=0.005, both clearing baseline). But the magnitude — **+0.09 points excess** — is roughly a third of one MNQ
tick's dollar value and nowhere near this project's standing 2.0-point materiality floor (used to screen every
other Phase 5 hypothesis throughout this project, e.g., Hypothesis O's own decision rule), well before even
considering commissions, spread, and slippage, which would very plausibly exceed the entire signal on their
own. At every horizon beyond 5 minutes, the effect is not significant and trends negative — a pattern
consistent with a brief, mechanical microstructure effect (analogous to ordinary bid-ask-bounce mean reversion)
rather than a genuine, durable structural reversal of the kind the ICT claim describes.

**This is Category A-to-B territory (RESEARCH_RULES.md §0.17)**: a small but statistically real edge exists at 5
minutes, but it does not clear the bar to even be assessed for Category C (economically tradable) — it fails
on magnitude alone, before transaction costs are even modeled.

## 5. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Not carried forward
to pre-registration: real but economically trivial at the only horizon where it's significant, and does not
hold up at longer horizons.
