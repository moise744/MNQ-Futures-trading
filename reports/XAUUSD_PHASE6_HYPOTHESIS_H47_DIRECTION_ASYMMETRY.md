# XAU/USD Phase 6 — H47 Direction Asymmetry: Does the Effect Concentrate in Rising or Falling Breakeven Moves?

**Status: pre-registered, frozen before any result is computed.** A genuinely new, undirected question not
yet asked of this candidate: H43-H47 always pooled both directions (rising breakeven → long gold, falling
breakeven → short gold) into one signed-return series. Gold's safe-haven/inflation-hedge demand could
plausibly respond asymmetrically — a rising inflation expectation prompting more consistent hedging demand
than a falling one prompts unwind/selling — a real, stated mechanism hypothesis, not assumed in either
direction.

## 1. Construction, fixed in advance

- **Signal**: H47's own frozen construction (`|breakeven_change| ≥ 0.0300`), split into two groups by the
  SIGN of `breakeven_change` — rising (long gold) vs. falling (short gold).
- **Data**: full combined 2008-2022 period (for power) AND, separately, H47's own exact validation-block
  subset (2019-2022) for direct comparability with the already-reported headline figure.
- **What is reported**: for each direction separately — n, mean signed return, block-bootstrap p-value,
  Sharpe. No new SUPPORTED/NOT SUPPORTED framing for the pooled candidate (already settled) — this is a
  decomposition/robustness question about where the already-established effect lives, exactly like H_S's own
  regime-decomposition work on the MNQ track.

## 2. Decision rule

Descriptive, not a new gate: if one direction is materially stronger (a large, consistent gap that survives
in both the full-period and validation-block cuts), that is a genuine, informative mechanism finding — worth
reporting and considering for execution design (e.g., a direction-only signal). If both directions are
roughly comparable, that supports pooling as the current design already does.

## 3. Variant budget

Not logged against the variant budget — a decomposition/robustness check on an already-validated candidate,
matching every other diagnostic this session.
