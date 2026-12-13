# MNQ Overnight Gap Efficiency Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.187)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

A genuinely fresh conditioning of the already-established overnight gap-fill tendency (v22.26/v22.43, MARGINAL) using a dimension never applied on this program: overnight *efficiency*, Kaufman's classic Efficiency Ratio concept (net directional move ÷ total distance traveled) applied to the overnight session. Not a rescue of a failed idea (Part I §12) — v22.26's own finding is MARGINAL, not NULL, and this tests a genuinely new, independently-motivated dimension.

**Mechanism, named loser, both tested equally**: HIGH-EFFICIENCY (a gap reached via a mostly-direct overnight move reflects genuine, low-noise conviction, less likely to reverse) vs. LOW-EFFICIENCY (a gap reached via a choppy, back-and-forth overnight session reflects noise/indecision, more likely to fill once RTH's own deeper liquidity resolves it).

## 2. Construction

`scripts/mnq_gap_efficiency_conditioning_evidence_gathering.py`. Reuses the overnight-gap infrastructure (v22.26) and overnight-range infrastructure (v22.185) verbatim. Efficiency = |gap| ÷ overnight range (bounded [0,1]); gap events split into within-block efficiency terciles.

## 3. Result

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | High efficiency | 258 | −0.000134 (p=0.501) | −0.000024 (p=0.890) | +0.000151 (p=0.487) |
| Development | Low efficiency | 258 | −0.000355 (p=0.034, SIG) | −0.000226 (p=0.233) | −0.000160 (p=0.384) |
| Validation | High efficiency | 258 | −0.000151 (p=0.331) | −0.000166 (p=0.389) | −0.000020 (p=0.972) |
| Validation | Low efficiency | 258 | +0.000160 (p=0.164) | +0.000009 (p=0.849) | −0.000022 (p=0.917) |

Development's low-efficiency group shows one significant cell (5m, gap-fill-leaning, matching the predicted direction) — but validation's own low-efficiency group does not confirm and even flips sign at 5m/10m (continuation-leaning). The high-efficiency group never leans consistently toward continuation in either block.

## 4. Classification

**NULL for the discrimination hypothesis.** The one development-block significant cell does not replicate in validation, in fact reversing direction for that same group — efficiency does not reliably discriminate the gap-fill tendency's own strength. Does not alter v22.26's own pooled MARGINAL classification for the underlying gap-fill mechanism, which stands unchanged.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
