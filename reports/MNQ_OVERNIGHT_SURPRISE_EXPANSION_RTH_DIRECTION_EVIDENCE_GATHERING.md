# MNQ Overnight Surprise Range Expansion — RTH Direction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.383)
**Track:** Track B, autonomous continuation (fresh directional construction, built on the newly-validated overnight range/persistence classifiers)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched.

## 1. Motivation

A genuinely fresh Question B (direction) construction built on the just-validated overnight range and range-persistence classifiers (v22.185, v22.382): does a "surprise" overnight range expansion — a night whose own range is unusually large specifically AFTER a run of unusually narrow nights (a genuine break from an established compressed regime) — predict RTH's own direction, either continuing or reversing the overnight session's own net (open-to-close) move? Distinct from the already-tested v22.168 (surprise expansion after compression, built on the 30-minute intraday range-persistence classifier, NULL) — this operates at the overnight-session timescale and uses the overnight session's own net direction as the signal, a pairing never tested before.

## 2. Construction

Merges the already-verified overnight-session daily panel (`overnight_ret`, `rth_ret`, from v22.372's own `build_daily()`) with the already-verified `overnight_range` computation (v22.185) by trade date. "Surprise expansion" = `overnight_range` above the 90th percentile of a trailing 20-day causal (shifted) distribution AND the immediately preceding night's own `overnight_range` was below the trailing 33rd percentile of that same window — a genuine break from an established narrow-range regime, not merely a large range in isolation. CONTINUATION vs. EXHAUSTION/REVERSAL tested with equal seriousness. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | n events | mean(signed RTH ret) | p |
|---|---|---|---|
| Dev | 19 | −0.002967 | 0.5420 (not significant) |
| Val | 34 | −0.002947 | 0.0953 (not significant, near-miss) |

Both blocks lean the same direction (EXHAUSTION/REVERSAL — a surprise breakout from a compressed overnight regime tends to be followed by RTH correcting it), no sign flip anywhere, and the two point estimates are remarkably close in magnitude (−0.002967 vs −0.002947). Neither block clears significance.

## 4. Classification

**NULL, with an explicit power caveat.** The double-condition requirement (top-decile range AND immediately-prior bottom-tercile range) is genuinely rare — only 19 development events, a real constraint on this specific test, not concluded as a real effect. Per this program's own established precedent (e.g. v22.44), a candidate does not clear the MARGINAL bar without at least one block showing a real, individually-detectable effect; development here shows none. The full sign consistency and closely-matched point estimates are disclosed honestly but not escalated into a stronger classification — a candidate for a future, independently-motivated test if the event population can be made less restrictive without post-hoc rescue (Part I §12).

## 5. Interpretation

Directionally sensible (a surprise breakout on thin overnight liquidity more plausibly overshoots than reflects durable new information) but statistically inconclusive at the current event count. Does not supply the independent directional edge Track B is searching for.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
