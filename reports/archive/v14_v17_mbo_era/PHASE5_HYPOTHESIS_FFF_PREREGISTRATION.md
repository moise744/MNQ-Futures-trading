# MNQ Phase 5 — Hypothesis FFF: Breakeven-Inflation Effect, Tested Fresh on MNQ

**Status: pre-registered, frozen before any result beyond the already-disclosed diagnostic is computed.**
Mechanism precedent borrowed from the XAU/USD track's own H43-H47 (breakeven-inflation candidate), tested
fresh on MNQ per RESEARCH_RULES.md 0.12's non-transfer principle — mirrors the exact precedent already used for
Hypothesis U (Asian/London reversion, borrowed from XAU/USD's H2). A diagnostic run on the full,
non-split 2020-2025 MNQ sample (not logged against budget, not a formal trial) found a striking result
(r=+0.2259, p=0.0000, n=430, Sharpe=+0.2226) that survived one honest check (an "always long, ignore
direction" baseline was negative — ruling out simple beta capture from MNQ's own uptrend). This
pre-registration exists to test it properly: dev/validation split, a stated mechanism, and a frozen decision
rule, before drawing any conclusion.

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

**Primary hypothesis**: breakeven inflation = nominal 10-year yield (DGS10) − real 10-year yield (DFII10). On
a day where breakeven rises sharply without a correspondingly large move in nominal yields, most of that
rise mechanically reflects a **fall in real yields**. Falling real yields lower the discount rate applied to
long-duration growth-stock cash flows — a standard, well-documented equity-valuation channel, distinct from
(and more conventional than) a pure "inflation-hedge" story. Since the Nasdaq-100 (MNQ's underlying) is
unusually concentrated in long-duration growth names, this predicts MNQ should be MORE sensitive to this
real-yield channel than a broader index — a stated, falsifiable, economically distinct reason to expect an
effect here, not an assumption that "it worked for gold, so it might work here too."

**Named loser, honestly stated with its own limitation**: traders/systems that are slow to reprice long-
duration equity valuations in response to a same-day real-yield move — a timing-based edge, not a forced-
seller mechanism. This is a weaker "loser" story than this project's strongest MNQ findings (e.g., the
liquidity-vacuum mechanism behind Monday-RTH or H_S) and is disclosed as such, not overstated.

**Competing, equally plausible explanation, disclosed in advance**: both breakeven and MNQ may simply be
reacting to the same same-day macro catalyst (Fed commentary, growth/inflation data surprises) — a
"reflation/risk-on" co-movement rather than a genuine causal or anticipatory relationship. This mirrors the
data-timing caveat already disclosed for H47's own gold version. This hypothesis does not resolve which
explanation is correct; it only tests whether the pattern itself replicates out-of-sample.

## 2. Construction, fixed in advance

- **Threshold**: `|breakeven_change| >= 0.0300` — H47's own frozen value, from XAU/USD's 2008-2018 dev block.
  **Deliberately NOT re-derived on MNQ data** — testing the identical, already-frozen signal construction on a
  new instrument, avoiding a fresh round of threshold search that would make any result adaptive rather than
  a clean transfer test.
- **Direction**: `sign(breakeven_change)` — long MNQ on rising breakeven, short on falling — identical
  convention to H47.
- **Data**: MNQ continuous front-month daily bars (`engine.corpus.load_continuous_front_month`,
  roll_adjust=True, appropriate here since only returns are used, never absolute price levels — see this
  project's own roll_adjust=False guidance, which applies to absolute-level comparisons only, not this case).
- **Split**: matches this track's own existing corpus convention (RESEARCH_RULES.md 0.8) — **development block
  2020-01 through 2023-12**, **validation block 2024-01 through 2024-12**. The 2025 one-shot holdout remains
  untouched.
- **Hold**: 1 trading day (matching H47's own confirmed-optimal design — not re-tested here, since re-testing
  every execution-layer question fresh on MNQ before the entry signal itself is confirmed would be premature
  per RESEARCH_RULES.md 0.2's own raw-edge-first sequencing).

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(breakeven_change, mnq_return), n from the dev block only.
Must be positive and p<0.05 to proceed.

**Gate 2 (dev block)**: mean signed edge (points) vs. this track's own established materiality floor (2.0 pt
round-trip, per the H_S cost-viability precedent already used for Hypothesis U — commissions are negligible
relative to this floor).

**Gate 3 (validation block, the real test)**: if Gates 1-2 both pass on the dev block, test the SAME
construction fresh on the untouched 2024 validation block. SUPPORTED only if the validation-block correlation
is also positive and significant. This is the single most important gate — a dev-block-only result is not
sufficient given how the diagnostic was originally surfaced (a mixed 2020-2025 sample, not a clean split).

## 4. Variant budget

**MNQ trial, spending 1 of the 3 held-in-reserve trials — explicitly authorized by the owner** ("then research
on it... lets research on it then"). MNQ track: 82/85 used before this trial: 83/85 after, 2 remaining.
