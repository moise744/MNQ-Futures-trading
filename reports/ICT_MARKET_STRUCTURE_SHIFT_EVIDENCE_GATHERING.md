# Evidence-Gathering: ICT/SMC "Market Structure Shift" (CHoCH) — Significantly Negative, Not Just Null

**Not a pre-registered hypothesis test.** Last of the owner-requested ICT deep-dive's operationalizable
candidates, built despite the subjectivity concern raised for the full multi-timeframe discretionary practice
— disclosed explicitly, per the owner's request to test it anyway.

## 1. The claim

Market structure is a sequence of swing highs/lows. An uptrend prints Higher Highs and Higher Lows. A Change
of Character/Market Structure Shift (CHoCH/MSS) is when, in an established uptrend, price breaks **below** the
last confirmed swing low (failing to make a Higher Low) — signalling the uptrend may be reversing. Symmetric
for a downtrend broken to the upside.

**Disclosed simplification**: real ICT/SMC practice applies this across multiple timeframes with discretionary
judgment about which swings "count" (internal vs. external structure). This script operationalizes the
standard, textbook, single-timeframe, mechanical version: swing points are the classic K-bar fractal (a local
extremum vs. K bars each side), tested at K=2 (the standard "5-bar fractal") and K=5 together as a
stated-in-advance robustness pair. This is a genuine, disclosed simplification of full discretionary practice
— the same honesty standard already used for every other Phase 5 hypothesis's approximated-entry disclosures
(RESEARCH_RULES.md §0.4).

**Mechanism** (§0.6, independently developed): a Higher-Low sequence reflects buyers consistently stepping in
above the prior low, absorbing selling before it reaches the old extreme — itself evidence of net buying
pressure. A break below the last swing low means that absorption failed to reappear, evidence the buying
pressure sustaining the uptrend has genuinely weakened. **Named loser**: trend-following traders still
positioned in the direction of the ending prior trend, caught as the structural support that had been holding
price up is no longer there.

## 2. Method

Detected causal K-bar fractal swing highs/lows (confirmed only K bars after formation, no lookahead). Tracked
trend state from the last two confirmed swing highs/lows (Higher-High+Higher-Low = up; Lower-High+Lower-Low =
down). Fired an MSS signal once (fresh-crossing discipline, matching Hypotheses L/O) when price closed beyond
the trend-defining swing point in the reversal direction. Markout at 5/15/30/60-minute horizons, betting the
**new (post-shift)** direction, against the standard unconditional baseline.

## 3. Results

| K | Horizon | n | Mean | 95% CI | p | Baseline | Excess |
|---|---|---|---|---|---|---|---|
| 2 | 5m | 60,446 | **-0.269** | [-0.364, -0.172] | **0.000** | +0.026 | -0.294 |
| 2 | 15m | 60,446 | **-0.167** | [-0.318, -0.011] | **0.035** | +0.076 | -0.243 |
| 2 | 30m | 60,446 | -0.129 | [-0.318, +0.066] | 0.197 | +0.153 | -0.281 |
| 2 | 60m | 60,446 | -0.112 | [-0.362, +0.147] | 0.406 | +0.306 | -0.418 |
| 5 | 5m | 31,481 | -0.129 | [-0.274, +0.009] | 0.066 | +0.026 | -0.154 |
| 5 | 15m | 31,481 | **-0.237** | [-0.469, -0.007] | **0.044** | +0.076 | -0.313 |
| 5 | 30m | 31,481 | -0.116 | [-0.431, +0.192] | 0.470 | +0.153 | -0.269 |
| 5 | 60m | 31,481 | -0.132 | [-0.519, +0.269] | 0.496 | +0.306 | -0.437 |

**Both K values agree on direction: negative, not just null, at multiple horizons** (K=2's 5m and 15m and
K=5's 15m clear conventional significance; K=5's 5m is borderline at p=0.066). Betting the "new" direction the
shift implies **loses money on average, beyond the baseline drift** — the opposite sign from the claim.

## 4. Interpretation

This is a materially different disposition from the other three ICT candidates this session (FVG null, Order
Block null, Liquidity Sweep real-but-trivial): here, the literal, mechanical operationalization of the claim
is **significantly wrong-signed**, not merely absent. Two honest readings, both stated because neither can be
ruled out from this check alone:

1. **The claim is simply false as stated** — a "structure break" on its own carries no reversal information,
   and if anything price mildly continues in the prior direction after this specific mechanical trigger.
2. **A mechanism-timeframe mismatch (§0.16)**: K=2/K=5-bar fractals on 1-minute data are extremely
   noise-sensitive — 168,733 swing highs were detected at K=2 alone (roughly 1 every 8 bars), far more
   frequent than the kind of meaningful, visually-obvious "structure" SMC practitioners typically mean when
   applying this concept (usually on 15-minute-to-4-hour charts, filtered by discretion). What this test
   measures may be routine, high-frequency micro-noise wiggles, not genuine structural shifts — a real,
   disclosed limitation of the single-timeframe, small-K, fully mechanical operationalization, not a shield
   against the negative result.

**Per RESEARCH_RULES.md §0.7's explicit discipline (already applied identically to this session's VIX-regime check):
this negative, wrong-signed result is NOT adopted as a new "fade the structure break" candidate on the
strength of this same look at the data.** If a continuation-after-structure-break idea is ever pursued, it
must be independently motivated, mechanism-developed, and tested fresh — not smuggled in as a reinterpretation
of a check that set out to test something else.

## 5. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Not carried
forward to pre-registration in either direction (reversal, as claimed, or continuation, as the data's sign
would suggest) — closed at the Discovery stage with both readings disclosed.
