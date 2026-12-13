# MNQ Single Doji — Next-Bar Resolution — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.345+)
**Status:** Track B, an eighth fresh BASE mechanism this session. Budget-free Discovery-phase, no variant budget consumed. **NULL, decisively.**

## 1. Motivation

Tests a SINGLE, isolated Doji bar (body ≤15% of its own range, the same threshold already used for the Doji cluster screens, v22.273/282/293, MARGINAL) followed by the immediately next bar's own directional resolution — genuinely distinct from the cluster screens (3+ consecutive Dojis, a far rarer event) and from the already-tested rejection candle (v19.3, NULL, a wick geometry, not a small-body one).

**CONTINUATION account:** the Doji reflects a genuine pause, and the next bar's own directional resolution reveals which side won the standoff, favoring continuation. **REVERSAL account:** a single bar of indecision this brief is noise, and the following bar's direction is more likely a random continuation of pre-Doji pressure, due to revert. Both tested equally.

## 2. Construction

`scripts/mnq_single_doji_next_bar_evidence_gathering.py`. RTH-only, pure OHLC. A single-Doji event requires the prior bar to NOT itself be a Doji (isolating a genuinely single pause). The event fires at the bar immediately after the Doji whose own close differs from its own open — fully causal.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=37,595) | ns at all 3, leans reversal (10m p=0.052 near-miss) | mirror image |
| Validation (n=38,330) | ns at all 3, essentially zero effect at every horizon | mirror image |

No cell approaches significance in either block on a very large, well-powered sample. Development's own weak reversal lean fades to essentially exactly zero in validation — a fade, not a sign flip.

## 4. Classification

**NULL, decisively** — a genuinely large sample (~38,000/block) showing no detectable directional tendency in either direction.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
