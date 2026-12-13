# XAU/USD Prior-Day Breakout: Spread-Level Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.192)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

A fresh conditioning of the already-tested prior-day-level breakout (v22.54, NULL — its own apparent validation significance traced to a single unusual year) using the real bid/ask spread channel, motivated directly by this session's own newly-established finding that spread level carries genuine, non-confounded volatility information (v22.188-190). Never used as a conditioning variable for any directional breakout construction on this program before. Not a rescue of v22.54's own closed pooled result (Part I §12) — a genuinely new, independently-motivated dimension.

**Mechanism, named loser, both tested equally**: WIDE-SPREAD/GENUINE-MOVE (a breakout accompanied by elevated spread reflects genuine dealer uncertainty about a real, still-unfolding shift, favoring continuation) vs. NARROW-SPREAD/THIN-BREAKOUT (a breakout during calm, orderly conditions could equally reflect genuine, non-panic participation) — both stated honestly as potentially favoring the *same* direction; both terciles reported regardless of which shows the stronger effect.

## 2. Construction

`scripts/xauusd_prior_day_breakout_spread_conditioning_evidence_gathering.py`. Reuses the identical prior-day-level breakout definition from v22.54 verbatim and the causal spread z-score from v22.156 verbatim. Breakout events split into within-block spread-z terciles at the breakout bar itself.

## 3. Result

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | Wide spread | 268 | +0.000018 (p=0.731) | +0.000033 (p=0.735) | +0.000189 (p=0.151) |
| Development | Narrow spread | 267 | −0.000143 (p=0.0133, SIG) | −0.000097 (p=0.309) | −0.000124 (p=0.223) |
| Validation | Wide spread | 272 | +0.000119 (p=0.0120, SIG) | +0.000129 (p=0.0653) | +0.000123 (p=0.0947) |
| Validation | Narrow spread | 272 | +0.000049 (p=0.907) | +0.000078 (p=0.861) | +0.000061 (p=0.791) |

**Wide-spread group**: all 6 cells lean continuation — no sign flip anywhere — with validation's 5-minute horizon clearing significance and 10m/15m landing at near-misses. **Narrow-spread group**: sign-inconsistent (development leans reversal, with one significant cell; validation leans continuation, not significant) — the development-block significant cell does not replicate.

## 4. Classification

**MARGINAL for the wide-spread subgroup** — a genuinely new, sign-consistent lead (6/6 cells continuation-leaning, one validation cell individually significant) worth noting, though not yet clearing the full two-gate standard (development never individually significant). **NULL for the narrow-spread subgroup** — sign-inconsistent, the one significant cell does not replicate. Does not alter v22.54's own pooled NULL classification for the underlying unconditioned mechanism, which stands unchanged. If this line is pursued further, a year-by-year replication check on the wide-spread subgroup specifically would be the natural next diligence step.

## 5. Addendum: year-by-year replication of the wide-spread subgroup (v22.193)

`scripts/xauusd_prior_day_breakout_wide_spread_replication_by_year.py`, 5-minute horizon:

| Year | n | mean_signed | p | Lean |
|---|---|---|---|---|
| 2020 | 84 | −0.000114 | 0.737 | Reversal |
| 2021 | 91 | +0.000041 | 0.383 | Continuation |
| 2022 | 94 | +0.000084 | 0.556 | Continuation |
| 2023 | 94 | +0.000189 | **0.0000** | Continuation (SIG) |
| 2024 | 91 | +0.000150 | 0.086 | Continuation |
| 2025 | 88 | +0.000045 | 0.438 | Continuation |

**5 of 6 years lean continuation, one dissent (2020, not significant)** — a decent but not decisive replication, weaker than this program's own cleanest 6/6-year candidates (e.g. the range-persistence and overnight-range classifiers). Only 2023 individually clears significance.

## 6. Revised classification

**MARGINAL, unchanged** — the wide-spread subgroup remains a genuinely interesting, mostly-sign-consistent lead (5/6 years, pooled validation clearing significance at the shortest horizon) but does not clear the two-gate standard and has one dissenting year, a meaningfully weaker replication profile than this program's own strongest current candidates. Not escalated to formal registration or further diligence this session. Does not alter v22.54's own pooled NULL classification for the underlying unconditioned mechanism.

## 7. Addendum: realistic-cost check (v22.196) — REJECTED as tradable

`scripts/xauusd_prior_day_breakout_wide_spread_cost_check.py`. Net of the corpus's own real bid/ask spread AT ENTRY (one round-turn crossing, matching the `XAUUSD_ARLB1` cost-realism convention), 5-minute horizon:

| Block | n | mean gross | mean spread cost | mean net | gross p | net p |
|---|---|---|---|---|---|---|
| Development | 268 | +0.0490 | 0.5038 | **−0.4548** | 0.665 (ns) | **0.0160 (SIG, negative)** |
| Validation | 272 | +0.2589 | 0.4941 | **−0.2351** | 0.0267 (SIG) | 0.132 (ns) |

**This is the exact same structural cost mechanism already documented for the spread-spike-direction screen (v22.156)**: the mean spread cost at entry (≈0.50 price units) dwarfs the gross edge (0.05–0.26 units) in both blocks, because the wide-spread selection criterion is *definitionally* an elevated-spread condition — a trader is structurally forced to cross exactly the widened quote that defines the opportunity. Development's own net mean is not merely non-significant but significantly *negative*.

## 8. Final classification

**REJECTED as tradable, decisively** — a structurally different kind of cost-rejection than an exogenous cost happening to exceed a small edge: here the cost is endogenously, mechanically tied to the signal's own existence, so no execution improvement can close the gap (identical structural lesson to v22.156). The underlying statistical-existence lead (§3-6: sign-consistent gross log-return effect) stands as valid but untradable research, exactly as v22.156's own gross reversion effect did. Closes this candidate for near-term pursuit.

## 9. Addendum: a genuinely leading (pre-entry) reformulation (v22.197) — still does not survive costs

`scripts/xauusd_prior_day_breakout_lagged_spread_conditioning_evidence_gathering.py`. Conditions on spread_z measured 5 bars *before* the breakout (a genuinely causal, leading read) instead of at the breakout bar itself, fixing the structural endogeneity found in §7-8. Sanity-verified: mean spread-at-entry for this subgroup (0.43-0.42 price units) is *below* the overall unconditioned mean (0.57) — confirming the fix genuinely works, spreads narrow back down within 5 bars as hypothesized, entry cost is no longer definitionally elevated.

| Block | n | mean gross | mean spread-at-entry | mean net | gross p | net p |
|---|---|---|---|---|---|---|
| Development | 213 | +0.0083 | 0.4336 | −0.4253 | 0.915 (ns) | 0.0127 (SIG, negative) |
| Validation | 215 | +0.2857 | 0.4173 | −0.1317 | **0.0013 (SIG)** | 0.239 (ns) |

**Even with the endogeneity fixed, the edge still does not survive realistic costs in either block.** Development's own gross effect all but vanishes when using the lagged (weaker, noisier) predictor; validation's gross effect actually strengthens (p=0.0013) but the mean spread cost (~0.42) still exceeds it enough that net stays negative, non-significant.

## 10. Final classification, confirmed

**REJECTED as tradable — now decisively confirmed on two independent grounds**: the original contemporaneous-spread version failed due to endogenous cost inflation (§7-8); the fixed, genuinely leading version shows the underlying gross edge is simply too small relative to XAU/USD's own typical spread to be economically material regardless of the entry-cost-timing issue. This closes the spread-conditioned prior-day-breakout line definitively — not an execution/measurement artifact, a genuine economic-materiality shortfall (Part I §6).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
