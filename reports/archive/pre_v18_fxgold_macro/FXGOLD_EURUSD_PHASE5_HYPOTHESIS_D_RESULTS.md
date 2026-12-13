# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis D Results: CFTC Leveraged-Fund Positioning Extremity (Contrarian Squeeze/Reversal Channel)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_D_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 significant but WRONG-signed (not a null); Gate 2 flat

## Gate 1 — Development block (2011-01-01 to 2021-12-31), one-week horizon

n=547 weekly observations, r=+0.0785, **p=0.0380** — **statistically significant, but wrong-signed** (predicted
negative; found positive). This is a genuine, decisive finding, not a null: crowded leveraged-fund positioning
in Euro FX futures is followed, on average, by continuation in the *same* direction over the following week
(more net-long positioning → higher subsequent EUR/USD returns), the opposite of the contrarian squeeze/reversal
theory this hypothesis tested.

**Gate 1 FAILS** (wrong-signed, not merely non-significant).

## Gate 2 — Validation block (2022-01-01 to 2024-12-31), reported for transparency

n=157 weekly observations, r=+0.0124, p=0.9992 — essentially exactly flat, wrong-signed but far from
significant. The dev block's own significant continuation effect does not replicate here.

**Gate 2 FAILS.**

## Interpretation — a genuinely informative cross-pair contrast with USD/JPY-G

**This is a materially different, and more decisive, result than USD/JPY-G's own clean null** (r≈0 on both
gates for USD/JPY) — for EUR/USD, the development block shows a real, statistically significant relationship,
just in the opposite direction from the one predicted. Where USD/JPY showed *no* detectable relationship
between crowded positioning and forward returns, EUR/USD shows a **momentum/trend-following relationship**:
crowded positioning is followed by continuation, not reversal, at least in the development block.

**A plausible, disclosed explanation, not established by this single test**: leveraged-fund flows in the
world's most liquid FX pair may themselves be a genuine, if modest, forward-looking signal of institutional
conviction (a "smart money follows through" dynamic) rather than crowded/contrarian positioning — the opposite
mechanism from the one this hypothesis's own theory proposed. This would be consistent with EUR/USD's own much
deeper liquidity and more diverse participant base (central banks, real-money asset managers, corporates)
compared to USD/JPY's own more carry-trade-concentrated leveraged-fund base, where a genuinely different
dynamic (contrarian squeeze potential, absent here) might be more plausible — though this cross-pair
structural explanation is speculative, offered as a hypothesis-generating observation only (RESEARCH_RULES.md 0.15),
not tested or established here.

**Per RESEARCH_RULES.md 0.7's discipline against re-specifying a hypothesis after seeing its own result, this reversed
finding is disclosed as-is and NOT flipped into a new same-session "EUR/USD positioning momentum" SUPPORTED
claim** — the wrong-signed dev-block result does not validate a momentum interpretation any more than it
validates the originally-tested reversal interpretation; both would need their own fresh, independently
pre-registered test to be taken seriously as findings, and the effect's own failure to replicate in the
validation block (Gate 2, essentially flat) further counsels against over-interpreting the dev-block
significance as a robust, tradable pattern. A genuinely fresh, forward-looking "EUR/USD positioning-momentum"
hypothesis (predicting the opposite sign) is named as a legitimate future candidate, not tested in this same
round.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=4`. **EUR/USD variant budget: 4 of 40 used, 36
remaining.**
