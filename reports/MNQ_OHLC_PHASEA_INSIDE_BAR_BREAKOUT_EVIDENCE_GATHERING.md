# OHLC-Based Technical Edge Discovery Program — MNQ Phase A, Seventh Screen: Inside-Bar Breakout

**RESEARCH_RULES.md v19.23, Part I §25 Phase A (candle structure). Discovery-phase screen — NOT a pre-registered
hypothesis, no variant budget consumed.** A genuinely fresh construction, deliberately chosen to move away from
further regime-conditioning of the same already-tested extreme-move mechanism (explicitly not recommended in
this session's own prior report). A classic, well-defined candle-structure setup not yet tested this session.

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

An inside bar (its own entire range within the immediately preceding bar's own range) represents a single bar
of contracted range/indecision. **Breakout-continuation**: the eventual break resolves the indecision in the
direction of renewed participation, with range-bound/indecisive positions caught wrong-footed the losing
counterparty. **Breakout-failure/fade**: a single-bar contraction is too short-lived to represent genuine
consolidation, and any break is noise that reverts, with breakout-chasers the losing counterparty.

## Construction

`scripts/mnq_phaseA_inside_bar_breakout_evidence_gathering.py`. RTH-only, pure OHLC. An inside bar is defined
purely relative to the single immediately preceding bar (own high < prior high AND own low > prior low) — no
rolling window, no z-score, genuinely distinct from every prior screen's own multi-bar or magnitude-based
construction. The first subsequent bar whose close breaks the inside bar's own high/low defines the event.
Forward 5/10/15-minute return signed onto the break's own direction. Same dev 2020-2022 / validation 2023-2025
split. A very frequent signal — 40,247 dev breaks, 41,020 validation breaks (inside bars occur often at
1-minute resolution).

## Result — a clean null

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 40,247 | -0.000004 | fade | 0.4960 |
| Dev (2020-2022) | 10m | 40,247 | -0.000011 | fade | 0.2027 |
| Dev (2020-2022) | 15m | 40,247 | -0.000018 | fade | 0.0927 |
| Val (2023-2025) | 5m | 41,019 | -0.000003 | fade | 0.6367 |
| Val (2023-2025) | 10m | 41,018 | +0.000005 | continuation | 0.5280 |
| Val (2023-2025) | 15m | 41,018 | +0.000013 | continuation | 0.1627 |

No cell reaches significance at any horizon in either block (closest: dev 15m, p=0.093). The sign is
inconsistent between blocks at 10m and 15m (development leans fade, validation leans continuation) — a
genuinely patternless result on a large, well-powered sample.

## Classification (Part I §23)

**NULL.** No development-block signal exists to be skeptical about. Not escalated, not re-tested with a
different inside-bar definition (e.g. requiring two consecutive inside bars) in this same session (Part II
§II.7/§15).

## What this adds to the program's own record

A genuinely fresh, well-powered null — the single-bar-relative-to-prior-bar candle-structure family (inside
bars) joins the earlier single-bar wick/body geometry family (rejection candles, also NULL) as showing no
detectable signal in this dataset, in contrast to the multi-bar swing-point and rolling-statistic families,
which at least produced real (if ultimately non-durable) development-block effects.

## Next steps

- This specific construction (single-bar inside-bar definition) is closed for now.
- Continue with further genuinely distinct candidates, or consider the standing recommendation from the
  synthesis and prior reports: the pattern of results across 15+ distinct MNQ OHLC constructions this session
  suggests continued incremental screening has diminishing returns without either (a) a materially different
  research angle (e.g. the XAU/USD track, per the owner's own standing option) or (b) accepting the current,
  well-documented negative/regime-instability conclusion as the honest state of this specific search.
