# XAU/USD Phase 5 — Hypothesis H4 Results: Large-Move Reversion — FALSIFIED (wrong-signed, with a disclosed pre-registration gap)

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H4_PREREGISTRATION.md`, frozen before this test ran.

## Result — the honest reading, not just the literal gate output

| Horizon | n | mean markout | 95% CI | p | two-sided significant? |
|---|---|---|---|---|---|
| **5min (primary)** | 165,196 | **−0.0032** | [−0.0057, −0.0006] | **0.014** | Yes |
| 15min | 165,194 | −0.0043 | [−0.0083, −0.0003] | 0.036 | Yes |
| 30min | 165,191 | −0.0047 | [−0.0097, +0.0003] | 0.071 | No |
| 60min | 165,186 | −0.0032 | [−0.0101, +0.0034] | 0.389 | No |

The primary-horizon result is statistically significant (p=0.014) — but the mean markout is **negative**, not positive. The pre-registered mechanism (Section 2) specifically predicted a **positive** contrarian markout (price reverting toward the pre-move level). A significant *negative* contrarian markout is **wrong-signed relative to that mechanism**: it does not support reversion — if anything it very weakly supports the opposite (a small continuation effect, contrarian betting *against* the recent move slightly loses, meaning betting *with* it would have slightly won). This is not a result that confirms H4's stated mechanism, and it must not be reported as if it did.

## A disclosed gap in this hypothesis's own pre-registration — caught and corrected here, not glossed over

Section 8's Gate 1 used a **two-sided** significance test (`block_bootstrap_mean`, p<0.05 against null=0) without an explicit requirement that the sign match the mechanism's own directional prediction. That was an adequate specification for H2 (which explicitly stated it was agnostic to sign in advance, Section 2 of that pre-registration) but an **inadequate one for H4**, whose mechanism (Section 2) makes a specific directional claim (contrarian reversion should be *positive*). A two-sided gate can technically "pass" on a significant result of either sign, silently converting "the mechanism is real" into "some effect of either sign is real" — precisely the kind of gap this project's own "verify via boundary case" and "purge/embargo actually applied, not just described" discipline exists to catch, applied here to my own test design rather than to the corpus. Caught before the decision was finalized, not after: the correct verdict is determined by whether the *directionally-predicted* effect is present, not merely whether any two-sided deviation from zero is present.

**Corrected verdict: FALSIFIED.** The mechanism as stated — that a large 1-minute move partially reverts — is not supported. The data show the opposite sign (a small, borderline-significant tendency for the move to continue, not revert), which is a **different, unregistered claim** this pre-registration did not test and does not license reporting as a finding. Pursuing "large-move continuation" as its own hypothesis would require a fresh, separately pre-registered, correctly-constructed test (side = *with* the move, not contrarian to it) — not a retroactive reinterpretation of this one (RESEARCH_RULES.md 0.19, 0.20: a material change after seeing results is a new hypothesis, never a live edit).

**Standing methodology note for this track's future spike/reversion-style pre-registrations**: whenever a mechanism makes a directional prediction (as H1 and H4 both did, unlike H2's explicitly agnostic design), Gate 1 must require *both* significance *and* the mechanism-predicted sign to "pass" — not significance alone. H1 did not expose this gap only because its result happened to come out positive-signed and null overall; H4 exposed it because the result was negative-signed and (by the two-sided test alone) marginally "significant." Future pre-registrations in this track should state this explicitly rather than rely on it working out by chance.

## Event funnel

4,959,360 bars (2008–2018); 868,688 raw large-move bars (|1-min log return| ≥ 4× trailing 60-minute std); 165,196 independent bets survived after bet-independence enforcement (703,492 — 81% — dropped as overlapping within the 5-minute primary horizon, consistent with large moves clustering during active/volatile stretches, similar in kind to H1's clustering finding though a different underlying signal).

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A)** — the mechanism as pre-registered (positive contrarian reversion) is not supported by the data, regardless of the two-sided gate's literal pass. Not cost-net relevant, since the directional claim itself fails. A genuinely distinct "large-move continuation" hypothesis is a candidate for a fresh, separate pre-registration (0.19) if the queue prioritizes it later — not claimed as a finding here.

## Variant budget

Trial logged: `hypothesis_id="XAU_H4_large_move_reversion"`, trial_id 4, phase 5. **Cumulative XAU/USD trial count: 4 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #5 — **gold vs. nominal yield curve** — is next. That candidate needs external data (US Treasury yields, FRED) not yet acquired — the first XAU/USD hypothesis requiring a data-acquisition step before testing.
