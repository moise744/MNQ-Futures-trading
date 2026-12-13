# Evidence-Gathering: VWAP-Deviation Reversion (Hypothesis L), Conditioned on GEX Regime — A Real But Fragile, Not Robust Enough to Escalate

**Not a pre-registered hypothesis test — Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20), budget-free,
dev block only.** Reuses the already-verified infrastructure from the closed Hypothesis L (`session_vwap`,
`bar_markout`, 0.5×ATR(20) threshold, 30-minute markout — RESEARCH_RULES.md 0.11), never previously conditioned by
GEX regime (GEX was discovered after L was already closed).

## Mechanism

Hypothesis L's own unconditioned VWAP-deviation-reversion signal was closed NOT SUPPORTED. A mechanistically
distinct, genuinely fresh reason to expect it might work conditionally: in GEX's positive/dampening regime,
dealers are long gamma and actively trade AGAINST extended moves (selling rallies, buying dips) — real
mechanical pressure toward reversion. In the negative/amplifying regime, dealers reinforce the move instead,
working against reversion. Predicted: reversion should show up specifically in the dampening regime, not the
amplifying one.

## Result

| Regime | n | Mean (30m markout) | p |
|---|---|---|---|
| Positive/dampening | 1,428 | +2.43pt | **0.0440** |
| Negative/amplifying | 2,094 | −1.06pt | 0.5653 |
| Unconditioned (matches L's own original null) | 3,522 | +0.35pt | 0.6940 |

The split matches the predicted mechanism exactly in direction — real reversion in the dampening regime,
none (if anything wrong-signed) in the amplifying regime.

## Why this is NOT escalated to a formal trial, despite the nominal significance

**Year-by-year breakdown of the dampening-regime result reveals real fragility**: 2020 mean −1.13pt (p=0.686,
wrong-signed); 2021 mean +3.34pt (p=0.027, genuinely significant); 2022 mean −1.44pt (p=0.992, wrong-signed);
2023 mean +5.01pt (p=0.067, a near-miss). **The pooled p=0.044 is substantially driven by 2021 alone** — two of
four years (2020, 2022) point the wrong way entirely. This is not a broadly-distributed, year-general effect.

**Cost sensitivity confirms the edge is economically thin**: at LOW cost (0.5pt), net mean +1.93pt (p=0.170,
not significant); at MEDIUM (1.0pt), +1.43pt (p=0.291); at HIGH (2.0pt), only +0.43pt (p=0.720, essentially
nothing). The edge does not survive realistic transaction costs with any statistical confidence at the tiers
this project uses.

## Conclusion

A real, mechanistically coherent, directionally-correct split — but too fragile (year-concentrated) and too
thin (cost-sensitive) to justify spending one of the now-scarce 5 remaining MNQ trials on it; a formal
dev(2020-2023)/validation(2024) two-gate test would very likely fail Gate 1 on the same grounds a fresh sample
draw could easily land unfavorably. Disclosed as a genuinely interesting mechanistic confirmation (GEX regime
does condition reversion in the theoretically correct direction) without being independently actionable.

## What does not change

Hypothesis L's own frozen NOT SUPPORTED disposition is unaffected. Not a hypothesis test; no variant-budget
cost. **MNQ variant budget unchanged: 180 of 185 used, 5 remaining.**
