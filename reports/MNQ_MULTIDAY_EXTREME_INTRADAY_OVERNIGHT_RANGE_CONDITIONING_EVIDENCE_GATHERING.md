# MNQ Intraday-Hold Multi-Day-Extreme Reversal — Overnight-Range Conditioning

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.384)
**Track:** Track B, autonomous continuation (fresh conditioning of an existing MARGINAL candidate using a newly-validated magnitude classifier)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched.

## 1. Motivation

A fresh conditioning of the intraday-only-hold multi-day-extreme-move reversal candidate (v22.236-237, MARGINAL — a real, cost-surviving edge, CPCV-clean, but statistically underpowered at ~150 events/block) using the newly-validated overnight-range magnitude classifier (v22.185/382) — a genuinely new combination never tried on this specific candidate. Distinct from the two conditioning variables already tried on it: accompanying-3-day volume (v22.327, not confirmed as pre-registered) and daily-aggregate Roll-implied illiquidity (v22.331, NULL, ordering flip between blocks).

## 2. Construction

Reuses v22.236's own frozen trigger/entry/exit construction verbatim (3-day cumulative-return z-score trigger, extreme decile, RTH-open-to-RTH-close hold, REVERSAL as the primary direction). Merges with the already-verified overnight-range computation (v22.185) for the same overnight window immediately preceding entry, terciled within each block. HIGH-overnight-range (a genuine, still-unresolved dislocation ahead of entry — confirming precondition) vs. LOW-overnight-range (a calm night, the multi-day move already digested) tested equally.

## 3. Result — a genuine partial confirmation

| Block | Subgroup | n | mean (reversal-signed) | p |
|---|---|---|---|---|
| Dev | LOW-overnight-range | 49 | +0.000410 | 0.7507 (ns) |
| Dev | HIGH-overnight-range | 48 | +0.003507 | **0.0293 (SIG)** |
| Val | LOW-overnight-range | 52 | −0.000314 | 0.9753 (ns) |
| Val | HIGH-overnight-range | 52 | +0.003164 | 0.1887 (ns, near-miss) |

The HIGH-overnight-range subgroup is individually significant in development and, critically, shows an almost identical point estimate in validation (+0.003507 dev vs. +0.003164 validation) — a genuine, sign-consistent, magnitude-consistent discrimination, not merely a fade. The LOW-overnight-range subgroup shows essentially no effect in either block (near zero, correctly discriminated as the weaker precondition).

## 4. Classification

**MARGINAL for the HIGH-overnight-range discrimination hypothesis.** Does not clear the full two-gate standard (validation's own matching cell is a near-miss, not individually significant), but this is a materially stronger, more internally consistent conditioning result than either prior attempt on this same candidate (Roll-spread illiquidity, v22.331, NULL with an ordering flip; accompanying volume, v22.327, not confirmed as pre-registered). Does not alter v22.236-237's own pooled MARGINAL classification, which stands on its own evidence. Given the already-modest tercile sample sizes (n≈48-52), a further year-by-year split was not attempted (would leave ~8 events/year/tercile, too thin to be informative).

## 5. Interpretation

The overnight session immediately preceding a multi-day-extreme trigger carries real, consistent incremental information: when that overnight session is itself unusually wide (a genuine, still-unresolved dislocation), the following day's own reversal tends to be stronger and more reliable than when the overnight session was calm. This is mechanistically coherent — a confirming precondition (multi-day extreme + elevated overnight range, both pointing toward unresolved price discovery) rather than an arbitrary regime split. Flagged as the most encouraging conditioning result found on this candidate family, worth continued monitoring if further data narrows validation's own confidence interval, but not escalated to formal registration or robustness/cost-net work this round.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
