# Evidence-Gathering: Conditional Overnight-Return → Intraday-Reversal — Clean Disconfirmation

**Not a pre-registered hypothesis test.** The empirical first step of the dedicated RESEARCH_RULES.md §0.22 assessment
`MNQ_MECHANISM_DISCOVERY_DEEP_WEB_SWEEP_2026-08-06.md` §2 deferred. **Result: no support for the reversal
claim in any check; the one statistically significant sub-result goes the opposite direction (continuation)
and is confined to a single, non-representative year.** No variant-budget trial consumed.

## 1. The candidate, and why it is not simply Hypothesis Q re-run

Real, peer-reviewed, cross-asset academic literature (Della Corte & Kosowski, "Overnight-Intraday Reversal
Everywhere"; NY Fed Staff Report 917, "The Overnight Drift"; Akbas et al.) documents a "tug of war" mechanism:
overnight moves happen in thin, noise-trader-dominated liquidity; daytime arbitrageurs in the deeper regular-
session liquidity correct a fraction of that move. **This is a conditional, predictive claim** — does the
sign/magnitude of overnight_return predict that day's intraday_return — **not** the unconditional level
comparison Hypothesis Q already tested (is the mean overnight return different from the mean intraday return;
p=0.807, inconclusive). Q's result does not bear on this claim; the two are different statistical objects.

**Mechanism/named loser**: overnight noise/retail traders (documented as the dominant overnight participant
base in the cited literature) whose moves are not information-driven and get partially corrected once deeper,
informed liquidity returns for the regular session.

## 2. Method

Reused Hypothesis Q's own exact session-boundary construction (09:30-16:00 ET cash session) on the same
2020-2023 development block, for direct methodological consistency. Computed `overnight_return` (today's cash
open minus yesterday's cash close) and `intraday_return` (today's cash close minus today's cash open) for
every usable trading day.

## 3. Results

**Check 1 (the core claim)**: Pearson r(overnight, intraday) = **+0.050**, p=0.110, n=1031 — **positive**
(the opposite of the reversal claim's predicted negative sign), and not statistically significant.

**Check 2 (tradeable version — fade the overnight move)**: mean P&L = **−4.78pts**, p=0.344, n=1030 — the
literal trading rule the claim implies loses money on average, not significantly, but decisively not
supportive.

**Check 3 (regime breakdown)**: 2020 shows a **significant positive** correlation (r=+0.199, p=0.0013,
n=258) — continuation, not reversal, and the opposite sign from the claim. 2021-2023 is flat (r=+0.005,
p=0.898, n=773).

**Check 4 (magnitude-conditioned, testing whether large overnight moves specifically show more correction)**:
top-quartile |overnight_return| days show r=+0.087, p=0.164, n=258 — still not significant, still positive.

## 4. Interpretation

**No check supports the reversal claim.** The only statistically significant result (2020's correlation) goes
in the *opposite* direction — a genuine continuation effect, not the predicted reversal — and is confined to
2020 specifically, the COVID-crash year, whose extreme, one-off volatility regime is not representative of
the broader sample (the same "don't generalize from 2020 alone" caution already applied throughout this
project's regime-diverse corpus work). 2021-2023, the majority of the sample, shows nothing at all.

This is a clean, fairly decisive disconfirmation of the specific, conditional claim — not a near miss, and not
merely re-litigating Hypothesis Q's already-known null on the unconditional level question.

## 5. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Not carried
forward to pre-registration. This closes the "closest miss" candidate the original deep-web-sweep deferred —
with an empirical answer now in hand, rather than left as an open judgment call.
