# MNQ Phase 6 (Stage 2 Strategy Engineering) — Does GEX Regime (RRRRRR) Condition the Insider-Flow Directional Signal (TTTTTT)?

**Not a new hypothesis, no variant-budget cost** (the MNQ track's own budget is fully exhausted regardless —
this is Stage 2 engineering exploration on two already-validated findings, RESEARCH_RULES.md 0.14, exempt in any
case).

## Motivation

Hypothesis TTTTTT's own Phase 10 robustness diagnostic (`PHASE10_HYPOTHESIS_TTTTTT_CPCV_ROBUSTNESS.md`)
found its own directional signal strength varies by calendar year, plausibly regime-dependent (stronger in
2020/2022/2024, weaker in 2021/2023). Since Hypothesis RRRRRR (GEX) independently provides a genuine,
validated forward-volatility-REGIME classifier for MNQ (not merely a calendar proxy), this checks directly
whether GEX's own regime — rather than calendar year — explains TTTTTT's own strength variation, and whether
the two findings are usefully complementary (one for direction, one for volatility context) rather than
competing/redundant (they predict genuinely different targets: TTTTTT predicts forward RETURN direction,
RRRRRR predicts forward RANGE magnitude, so this is not an incrementality/multicollinearity check the way the
GEX+VIX joint model was — it is a genuinely different question, whether one can usefully CONDITION the other).

## Result

Splitting the full pooled 2020-2024 panel (n=1,281) by GEX's own median (known as of the prior close, matching
RRRRRR's own frozen convention):

- **Negative/low-GEX regime** (the higher-expected-volatility, "amplifying" dealer regime, n=640): insider
  signal → forward 10-day return, r=+0.2322, p=0.0010.
- **Positive/high-GEX regime** (the lower-expected-volatility, "dampening" dealer regime, n=641): r=+0.1425,
  p=0.0140.

**Both halves remain independently significant** — the insider-flow signal is real in both regimes, not an
artifact confined to one — but it is meaningfully stronger in the negative-GEX (amplifying) regime, consistent
with RRRRRR's own already-established mechanism: when dealers are net short gamma, price moves are mechanically
amplified by forced hedging flows, so a genuine underlying directional signal (insider buying/selling pressure)
would be expected to translate into a larger realized price response — exactly what this split shows.

## Interpretation

This is a genuinely complementary, not redundant, relationship between this session's two new findings — GEX
provides volatility/magnitude context, insider flow provides direction, and the two combine in a mechanistically
sensible way (the same directional signal is stronger when the magnitude-amplification regime is active). This
also offers a more mechanistic, less purely-calendar-based explanation for TTTTTT's own year-to-year strength
variation than the "elevated macro uncertainty" story alone — worth checking directly whether GEX regime
explains MORE of the year-to-year variation than calendar year alone in a future session, not done here.

**A natural, well-motivated future Stage 2/Phase 9 candidate, not built here**: an actual combined strategy
using TTTTTT's own insider-flow signal for direction, filtered or sized using RRRRRR's own GEX-based magnitude/
regime forecast — the first genuine opportunity this project's MNQ track has had to combine a validated
DIRECTIONAL signal with a validated MAGNITUDE signal into one coherent design, since every prior magnitude
finding (H_XXXX/AAAAA/BBBBB/NNNNNN/OOOOOO/PPPPPP) had no validated directional partner to pair with.

## What does not change

Neither TTTTTT's nor RRRRRR's own frozen SUPPORTED dispositions are affected. Not logged against the variant
budget. **MNQ variant budget unchanged: 175 of 175 used, 0 remaining.**
