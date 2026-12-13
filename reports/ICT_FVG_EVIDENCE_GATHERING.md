# Evidence-Gathering: ICT "Fair Value Gap" (FVG) — Clean, Well-Powered Null

**Not a pre-registered hypothesis test.** Directly requested by the owner ("ICT concepts... never give up, do
deep research"). Verified via primary-source web research before operationalizing (RESEARCH_RULES.md §0.15's Claims
Extraction Pipeline) — not assumed from memory. Genuinely new to this project: grepped `reports/` for "Fair
Value Gap"/"FVG" before starting — zero prior hits, not a re-litigation of anything closed (RESEARCH_RULES.md §0.22).

## 1. The claim, verified against primary sources

A Fair Value Gap is a 3-candle pattern: an impulsive middle candle moves so forcefully that candle 1's wick and
candle 3's wick do not overlap, leaving an untraded price zone. FVGs "tend to be filled" — price later returns
to trade through that zone — and the dominant modern usage treats the fill as a **continuation entry**: enter
in the original impulse direction when price returns to touch the gap, expecting the impulse to resume.

**Mechanism** (source material gives pattern language only — "market inefficiency"/"imbalance" — not a
structural loser; an independent mechanism was developed per RESEARCH_RULES.md §0.6, the same discipline already used
for Hypotheses E, L, O): a fast, one-directional impulse candle reflects urgent, aggressive market-order-driven
liquidity demand that outpaces resting liquidity at intermediate prices, leaving a zone few/no limit orders
traded through. As the initiating urgency subsides, other participants (institutions working large orders
algorithmically) may still need to trade through that skipped zone, creating a plausible "magnet" back to it.
**Named loser**: momentum-chasing traders who entered right at the impulse's extreme, with no cushion, facing
a brief adverse retracement when later participants' orders work back through the skipped zone.

**Mechanism-timeframe check (§0.16)**: execution-algorithm/liquidity-provision mechanism, natural timeframe
seconds to minutes — 1-minute OHLCV is directly appropriate (a bar-pattern concept, not a queue-position
concept), so this ran on the **full 2020-2023 development block** (1,409,846 bars), not just the MBO-only 2020
year.

**Staleness gate (§0.7), stated in advance**: FVG is one of the most heavily marketed retail trading concepts
of the last several years — a high staleness prior applies, at least as strong as Hypothesis O's RSI(80/20).
Web research found no independent academic/quantitative validation — only practitioner/marketing content
(rank 6, RESEARCH_RULES.md §0.12).

## 2. Method

Causal detection (knowable at candle 3's close, no lookahead): bullish FVG at bar *i* if `low[i+1] > high[i-1]`;
bearish if `high[i+1] < low[i-1]`. For each FVG, scanned forward (causal, capped at 240 bars = 4 hours, a
stated non-tuned limit) for the first bar whose range touches the gap zone. For FVGs touched within the window,
computed the markout of a continuation bet (long for bullish FVGs, short for bearish) from the touch bar's
close, at 5/15/30/60-minute horizons, against the same unconditional-baseline convention used throughout every
other Phase 5 intraday hypothesis (G, L, O).

## 3. Results

**Detection**: 148,162 bullish + 140,090 bearish FVGs (20.45% of all bars — a genuinely common pattern, not a
rare event). Gap size: mean 2.55pts, median 1.25pts, p90 5.75pts.

**Descriptive claim ("FVGs get filled")**: **confirmed, and fast** — 275,386 of 288,252 FVGs (95.5%) were
touched within the 240-bar window; median wait when touched was **2 bars**.

**Tradeable claim (continuation entry at the fill)**:

| Horizon | n | Mean P&L | 95% CI | p | Baseline | Excess |
|---|---|---|---|---|---|---|
| 5m | 275,376 | +0.02 | [-0.02, +0.07] | 0.338 | +0.03 | -0.00 |
| 15m | 275,376 | -0.01 | [-0.08, +0.06] | 0.814 | +0.08 | -0.09 |
| 30m | 275,376 | -0.01 | [-0.10, +0.09] | 0.876 | +0.15 | -0.16 |
| 60m | 275,376 | +0.03 | [-0.11, +0.16] | 0.669 | +0.31 | -0.28 |

**No horizon is statistically significant, and every horizon's mean falls short of the unconditional baseline
drift** (negative excess at every horizon). This is a clean, well-powered null, not an underpowered one:
n=275,376 is the largest sample of any Discovery-phase check run this session.

## 4. Interpretation

The FVG's own headline claim — "gaps get filled" — is descriptively true and confirmed directly on MNQ's own
data. But the actual tradeable inference retail content draws from it (fill = high-quality continuation entry)
shows **no edge at all**, at any of four horizons, with a sample large enough that a real effect of any
meaningful size would very likely have been detectable. The most likely honest explanation: an untraded price
zone reverting quickly (median 2 bars) is close to a mechanical, near-certain outcome of how impulsive moves
happen at all (fast momentum naturally leaves small retracements as normal noise) — not evidence of a special,
exploitable "liquidity magnet." The pattern is real; the edge attributed to it is not.

## 5. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Not carried forward
to pre-registration — a well-powered, clean, unambiguous null, closed at the Discovery stage per the same
discipline already applied to the VIX-regime and leveraged-funds checks earlier this session.
