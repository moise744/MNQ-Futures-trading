# Resolving the COT Concentration Sign-Flip — Real, But Backwards From the Original Theory

**Not a pre-registered hypothesis test.** Finishes the one thread `COT_CONCENTRATION_EVIDENCE_GATHERING.md` left
genuinely open: a crude, single-predictor residualization had shown the raw positive correlation between
short-side trader concentration and forward volatility flipping to negative once Leveraged Money's own
short-side position size was (crudely) controlled for. This does the controlling properly — a real joint
regression, both predictors entered together, plus an interaction term — rather than leaving the question
unresolved.

## 1. Method

`Conc_Net_LE_4_TDR_Short_All` (concentration among the 4 largest short-side traders) and Leveraged Money's own
short-side %-of-open-interest (level), both standardized, entered together in one OLS regression predicting
forward weekly realized MNQ volatility, n=267 weekly observations. A concentration × level interaction term
tested separately, to check whether concentration's effect depends on how large the aggregate short position
already is.

## 2. Results

**Each alone** (matching the earlier, cruder check): concentration r=+0.244 (p=0.0001), level r=+0.322
(p<0.0001) — both positive.

**Together, in one model** (R²=0.138, F=21.09, p<0.0001 — a real, well-specified joint model, not a degenerate
one):

| Predictor | Coefficient | p |
|---|---|---|
| Level (Lev Money short %OI) | **+0.0053** | **<0.0001** |
| Concentration (4-largest-trader short %) | **−0.0035** | **0.0013** |

**Both are independently significant — but concentration's OWN sign, once level is controlled for, is
negative, not positive.** The interaction term is not significant (p=0.380) — the relationship is a clean,
additive one, not conditional on position size.

## 3. What this actually means

The original crowding/fragility mechanism (`COT_CONCENTRATION_EVIDENCE_GATHERING.md` §1) predicted: more
concentration among a few large short-side traders → more fragile positioning → more forward volatility.
**That prediction is now disconfirmed, cleanly** — not because the effect vanished under scrutiny (like most of
this session's other checks), but because, once properly separated from the level of aggregate short interest,
concentration's own effect runs the opposite direction: for a given amount of aggregate short interest, MORE
of it concentrated in fewer, larger traders predicts LESS forward volatility, not more.

The level effect (more aggregate short interest → more forward volatility) is unsurprising and consistent with
ordinary short-covering/squeeze risk.

**A plausible, honest alternative story for the concentration effect** (stated explicitly as a hypothesis, not
a finding, per the same discipline applied throughout this session): if the same aggregate short position is
held by fewer, larger — plausibly more sophisticated, more risk-disciplined — traders, that may reflect more
deliberate, better-risk-managed positioning than the same aggregate size spread across many smaller traders,
who may be more prone to panic-driven, uncoordinated unwinds. This is speculation, not evidence — it is not
adopted as a new hypothesis on the strength of this same look at the data, per RESEARCH_RULES.md §0.7's discipline
(already applied identically to the VIX-regime and Market Structure Shift findings this session). If pursued,
it needs its own independent motivation and a fresh test, not a repurposing of this one.

## 4. Disposition

**The original crowding/fragility hypothesis is closed — real joint effects exist, but concentration's own
sign is backwards from what was proposed.** This is the same disposition class as this session's Market
Structure Shift finding: not absence of an effect, but a real, statistically significant effect running
opposite to the theory that motivated testing it.

**Still not a trading edge, even taken at face value**: this predicts *volatility*, not direction, using
*weekly* CFTC data with a real reporting lag — nowhere near the resolution needed for an entry signal, and
would require its own Stage 2 development (a real risk-sizing/volatility-conditioning use case) before being
practically useful for anything. No variant-budget cost; Discovery-phase throughout.
