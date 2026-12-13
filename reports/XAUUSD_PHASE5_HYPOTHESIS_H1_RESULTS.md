# XAU/USD Phase 5 — Hypothesis H1 Results: Spread-Spike Reversion — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H1_PREREGISTRATION.md`, frozen before this test ran. **Decision rule:** applied exactly as pre-registered, no post-hoc adjustment (RESEARCH_RULES.md 0.20).

## Result

**FALSIFIED.** Primary horizon (30 minutes), development block 2008–2018: mean signed markout = **+0.1073 points**, 95% block-bootstrap CI **[−0.0690, +0.2811]**, **p = 0.237** (two-sided, block size 5, n=2000 bootstrap resamples, seed=0) — not significant at the pre-registered p<0.05 threshold. Per Section 8 of the pre-registration, this is decisive: the hypothesis is falsified, full stop, regardless of the secondary-horizon color below.

| Horizon | n (bets) | Mean markout | 95% CI | p |
|---|---|---|---|---|
| 5min | 1,247 | +0.0607 | [−0.0876, +0.2062] | 0.422 |
| 15min | 1,247 | +0.1389 | [−0.0177, +0.2978] | 0.091 |
| **30min (primary)** | **1,247** | **+0.1073** | **[−0.0690, +0.2811]** | **0.237** |
| 60min | 1,247 | +0.1034 | [−0.1198, +0.3135] | 0.349 |

None of the four horizons reach significance (15min comes closest at p=0.091, still short). This is not a borderline call obscured by the pre-registered primary-horizon choice — even the best-looking horizon fails the same bar the primary horizon fails.

**Not that it changes the decision, but stated for completeness**: even a hypothetically significant result at this event set would not have cleared Category B into Category C — the mean best-case round-trip spread cost across these 1,247 bets is 2.22 points and the worst-case bracket is 4.43 points, both roughly 20–40× larger than the observed markout of ~0.11 points. The effect, such as it is, is not merely statistically insignificant — it is also two orders of magnitude too small to survive real transaction costs even if it were real.

## Event funnel (transparency on what was excluded and why)

- 4,959,360 bars loaded (2008–2018).
- 32,601 raw spike bars (spread ≥ 3.0× trailing 60-minute median).
- 8,817 of those had a non-flat directional move on the spike bar itself (usable candidates).
- **1,247 independent bets survived after bet-independence enforcement** — 7,570 candidates (86%) were dropped as overlapping with an already-accepted event within the 30-minute primary horizon. This confirms spread-spike events cluster heavily in time (widening spreads tend to persist across many consecutive minutes, not occur as isolated bars) — exactly why the pre-registration's overlap-removal step mattered: without it, the raw 8,817-candidate count would have overstated the effective sample size by roughly 7×, and a naive significance test on the un-deduplicated set would risk exactly the overlapping-bet inflation this project's own MNQ-track history (Hypothesis H_R) already caught once.

## Disposition

**Closed as falsified, per the pre-registration's own frozen rule.** This is Phase 5's first XAU/USD result and the expected, honest baseline outcome — most candidates in a disciplined research program are null, on both tracks (54 of 56 MNQ candidates were null/closed). **Category A** (RESEARCH_RULES.md 0.17): no statistical edge survives.

**What this does and does not say**: it says the specific rule as pre-registered (3× spread-spike threshold, 60-minute causal baseline, 30-minute primary horizon, 2008–2018 development block) shows no reversion signal. It does **not** say liquidity-vacuum reversion is impossible on XAU/USD in every form — a different multiplier, baseline window, or horizon would be a new, separately-logged variant (0.19), not a reopening of this result, and per 0.22 would need its own justification (a materially different, independently-motivated reason to test it, not merely "try other numbers until one works").

## Variant budget

Trial logged: `hypothesis_id="XAU_H1_spread_spike_reversion"`, phase 5, `reports/xauusd_variant_budget_log.jsonl`. **Cumulative XAU/USD trial count: 1 of 50 declared.**

## Next step

Per the Phase 4 queue (`reports/XAUUSD_PHASE4_PRIORITIZED_RESEARCH_QUEUE.md`), candidate #2 — **session/time-of-day effects** — is next.
