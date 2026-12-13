# XAU/USD Phase 5 — Hypothesis H57 Pre-Registration: "Sell Gold" Google Search Interest — the Mirror Test of H56

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** The direct, mechanism-
motivated mirror of H56 ("buy gold" search interest, NOT SUPPORTED but a genuine near-miss leaning toward the
leading-demand mechanism) — reuses H56's own already-verified construction exactly, changing only the query
and the predicted sign.

## 1. Novelty check (RESEARCH_RULES.md 0.22) and why this predicts a sign, unlike H56's own two-sided design

Genuinely new query, obviously distinct from every prior XAU/USD hypothesis. **Unlike H56, this hypothesis
predicts a specific sign — this is legitimate and not a re-test of H56 (0.7/0.22)**: H56's own pre-
registration named two candidate mechanisms in advance, before any result was seen — (a) contrarian
retail-extreme and (b) genuine leading-demand-flow. H56's own result leaned toward (b). H57 is a NEW,
freshly-registered hypothesis asking whether mechanism (b) — if real — generalizes SYMMETRICALLY to the sell
side (elevated "sell gold" search interest reflecting rising real selling activity, itself weighing on
price) or is asymmetric, a genuinely open, distinct question. The predicted sign below follows directly from
the ALREADY-DISCLOSED mechanism (b), named before H56 was even run — it is not invented after seeing H56's
own result, and this trial does not reopen or re-test H56 itself (which remains frozen exactly as reported).

## 2. Mechanism (RESEARCH_RULES.md 0.6)

If "buy gold" search interest reflects genuine, price-supporting retail buying-demand flow (H56's own leaning
result), the symmetric prediction is that "sell gold" search interest reflects genuine, price-weighing retail
selling-flow — predicting a NEGATIVE relationship with gold's own forward return (elevated sell-interest →
weaker forward returns). **This is explicitly a test of symmetry, not an assumption of it** — behavioral
asymmetries between fear-driven selling and greed-driven buying are well-documented in the literature (e.g.,
volatility and drawdown reactions are typically sharper on the downside), so a genuinely different result
(no relationship, or a weaker one) is a live, informative possibility, not merely evidence of a bug.

**Named loser**: a trader dismissing "sell gold" retail search interest as noise, missing a genuine early
signal of building real selling pressure before it is fully reflected in price — the mirror-image loser to
H56's own.

## 3. Construction — identical to H56, query changed only

Reuses H56's own already-verified `fetch_trends`, `build_daily_ohlc`, and `build_dataset` functions verbatim
(RESEARCH_RULES.md 0.11) — same dev window (2014-01-01 → 2018-12-31, the same native-weekly-resolution-verified
window already established for H56), same validation window (2019-01-01 → 2022-12-31), same holdout
untouched (2023-2026). **Query**: "sell gold" (replacing "buy gold").

## 4. Decision rule (frozen, two-gate, ONE-sided this time)

- **Gate 1 (dev, 2014-01-01 → 2018-12-31)**: correlation must be NEGATIVE AND p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: correlation must be NEGATIVE AND p < 0.05.
- Both gates required for SUPPORTED. If the sign comes back positive or null, that is reported honestly as a
  genuine asymmetry finding (mechanism (b) does not generalize symmetrically), not chased or re-signed in
  this same trial (RESEARCH_RULES.md 0.7).

## 5. Self-test plan

Reuses H56's own already-verified self-test logic directly (identical lag/join construction) — the only
change is the query string, which does not affect the join/lag logic being tested.
