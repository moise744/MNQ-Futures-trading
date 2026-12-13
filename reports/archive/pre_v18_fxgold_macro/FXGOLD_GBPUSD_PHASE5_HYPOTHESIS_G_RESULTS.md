# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis G Results: XAU/USD (Gold) Prior-Day Return as a Leading Indicator via a Shared Dollar-Weakness/Risk-Sentiment Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_G_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — primary horizon weak; a second consecutive unregistered 5-day observation, disclosed exactly as pre-committed not to chase

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=4,349, r=+0.0059, p=0.7344 — correctly signed (predicted positive) but essentially flat.

**Gate 1 FAILS on the pre-registered primary horizon.**

**A second consecutive unregistered observation at the 5-day secondary horizon**, exactly as the
pre-registration (§5) explicitly anticipated might happen and pre-committed not to act on: r=+0.0430,
**p=0.0412**, CI=[+0.0012, +0.0863], entirely above zero. The 10-day horizon is not significant (r=+0.0246,
p=0.1812).

## Gate 2 — Validation block (2022-2024), reported for transparency

n=929, r=+0.0386, p=0.2908 (1-day, moot). 5-day: r=−0.0083, p=0.8020 (essentially flat, does NOT corroborate
the dev-block 5-day near-significance — the opposite pattern from a genuine replication). 10-day: r=−0.0048,
p=0.8920.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen 1-day-primary decision rule stated in advance.

## Interpretation — a genuine cross-pair pattern at the 5-day horizon, disclosed carefully, not acted on

**This is now the SECOND consecutive pair (after EUR/USD-G) to show an independently significant 5-day
development-block gold-lead-lag effect while USD/JPY-K showed none at any horizon.** Cross-pair comparison of
the dev-block 5-day result across all three pairs:

| Pair | 5-day dev r | 5-day dev p | Quoting convention |
|---|---|---|---|
| USD/JPY (K) | −0.0033 | 0.8720 | JPY-per-USD (dollar strength = higher price) |
| EUR/USD (G) | +0.0439 | **0.0132** | USD-per-EUR (dollar strength = lower price) |
| GBP/USD (G) | +0.0430 | **0.0412** | USD-per-GBP (dollar strength = lower price) |

**A genuinely notable pattern**: the two pairs sharing the "USD-per-foreign-currency" quoting convention (EUR,
GBP) both show a real 5-day dev-block effect of remarkably similar magnitude (+0.043-0.044); the one pair with
the opposite convention (USD/JPY) shows none. This raises a legitimate question of whether the effect is
genuinely about EUR/GBP specifically, or is better understood as a "dollar basket" effect that happens to
express more cleanly against EUR and GBP than against JPY specifically (JPY's own well-documented safe-haven/
carry-trade dynamics, already found to behave differently from EUR/GBP on this track's own VIX-hypothesis
family, C, may be adding independent noise or an offsetting mechanism at the 5-day horizon specifically).

**Critically, however, neither pair's own 5-day effect replicates in its own validation block** — EUR/USD's
own 5-day validation result was weak and non-corroborating (p=0.4500); GBP/USD's own 5-day validation result
is not just non-significant but wrong-signed (r=−0.0083). **This is exactly why this project's own pre-
registration discipline treats an unregistered secondary-horizon observation as noise until independently,
prospectively confirmed — not as evidence on its own, however cross-pair-consistent it looks at first
glance.** Per RESEARCH_RULES.md 0.7, this pattern is disclosed here in full, explicitly, but is NOT used to justify a
same-round re-specification of this hypothesis's own primary horizon, nor to elevate the cross-pair
consistency into a claim — a genuinely fresh, independently pre-registered "5-day gold-lead-lag, EUR/GBP
basket" hypothesis, using a design specified in advance of seeing any further data (not derived from this
observation after the fact), is named as a legitimate, well-motivated future candidate.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=7`. **GBP/USD variant budget: 7 of 40 used, 33
remaining.**
