# Evidence-Gathering: GEX-Conditioned Opening-Range Breakout (Continuation and Fade) — Decisive Dead End, Extending the Already-Closed VIX-Conditioned Version

**Not a pre-registered hypothesis test — Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20), budget-free,
dev block only.** `scripts/gex_orb_continuation_evidence_gathering.py`.

## Motivation

The already-closed Hypothesis GGGGG (VIX-conditioned opening-range breakout continuation) was decisively NOT
SUPPORTED, with the recorded interpretation that "a stronger volatility filter would not rescue it, because
the failure isn't about weak filtering, it's about the underlying continuation mechanism itself not existing
on MNQ's own 1-minute data." That interpretation was drawn using VIX (a pure magnitude/fear proxy with no
directional mechanism). GEX is mechanistically different: dealers short gamma are mechanically forced to trade
*with* price direction (buying rallies, selling declines), a genuine, specific reason to expect amplified
continuation — not merely "more volatility." Worth checking directly whether this materially different
mechanism rescues the construction where VIX could not.

## Construction

Reuses Hypothesis GGGGG's own exact signal/stop/hold logic verbatim (RESEARCH_RULES.md 0.11) — 15-minute opening
range, 1-minute-bar breakout, 1.5×ATR(20-minute) stop, 30-minute hold — substituting GEX's own already-
established regime split (RRRRRR's dev-block-frozen median) for VIX's magnitude filter.

## Result

| Construction | Regime | n | Mean | p | Stop rate |
|---|---|---|---|---|---|
| Continuation | Negative/amplifying GEX | 509 | −0.78pt | 0.679 | 59.3% |
| Continuation | Positive/dampening GEX | 519 | −0.69pt | 0.608 | 58.8% |
| Fade (mirror) | Negative/amplifying GEX | 509 | +0.78pt | 0.679 | — |
| Fade (mirror) | Positive/dampening GEX | 519 | +0.69pt | 0.608 | — |

**All four variants are clean, decisive, essentially negligible nulls** — the two GEX regimes produce
virtually identical (non-)results to each other, in both directions. GEX-conditioning does not rescue this
construction any more than VIX-conditioning did.

## A further, more targeted check: TTTTTT's own same-day return, split by GEX regime

Separately, revisited the already-closed Discovery finding that TTTTTT's own same-day (open-to-close) return
shows no standalone edge (mean +9.29pt, p=0.204, n=437 pooled). Since GEX regime is already known to condition
TTTTTT's own 10-day edge strength (`reports/PHASE6_TTTTTT_RRRRRR_REGIME_INTERACTION.md`), split this same-day
figure by GEX regime — a genuinely new cut, never previously computed:

| GEX regime | n | Mean same-day return | p | Win rate |
|---|---|---|---|---|
| Negative/amplifying | 250 | +16.87pt | 0.139 | 56.0% |
| Positive/dampening | 187 | −0.84pt | 0.798 | 56.1% |

**A genuine, disclosed near-miss in the amplifying regime specifically (p=0.139) — not a clean pass.** Per
RESEARCH_RULES.md 0.7's discipline against acting on an unregistered dev-block near-miss immediately, and per this
project's own established precedent (e.g. the GEX+VIX 2-way joint-model near-miss deliberately not spent a
trial on), this does **not** clear the bar this project requires (dev-block Gate 1 itself needs p<0.05 before
validation is even touched) — spending one of the now-scarce 5 remaining MNQ trials on a construction whose
own dev-block evidence is already a p=0.139 near-miss would very likely just reproduce a NOT SUPPORTED outcome.
Named as a genuinely interesting, disclosed lead for a future session with fresh budget or a larger sample —
not escalated here.

## Conclusion

The opening-range-breakout construction itself — in either direction, under either of the two independently-
validated volatility/regime filters now tried (VIX, GEX) — is a decisively closed dead end for MNQ's 1-minute
data. This closes the specific reference-level/trigger type (opening-range breakout), not the broader
"scalp a validated higher-timeframe edge" objective. The same-day×GEX-regime cut on TTTTTT is a real, disclosed,
marginal lead, not yet actionable.

## What does not change

No hypothesis's own disposition is affected — GGGGG's own frozen disposition is unrelated. Not a hypothesis
test; no variant-budget cost. **MNQ variant budget unchanged: 180 of 185 used, 5 remaining.**
