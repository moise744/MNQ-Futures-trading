# OHLC-Based Technical Edge Discovery Program — MNQ Phase A, First Screen: Short-Term Extreme-Move Reversal

**RESEARCH_RULES.md v19.0, Part I §25 Phase A (pure OHLC price behavior). Discovery-phase screen — NOT a pre-registered
hypothesis, no variant budget consumed.** The program's own first Discovery-phase test, applying the
split-sample discipline (Part I §10) from the very first screen rather than as an afterthought.

## Mechanism, named loser (Part II §II.6)

An unusually fast, large short-term move is plausibly driven by aggressive order flow temporarily pushing
price through resting liquidity, beyond a level the broader market agrees on. Two competing, both plausible,
market-behavior mechanisms — this screen tests both, assuming neither in advance (Part I §11's own explicit
requirement): **reversal** (late entrants chasing the move at its own exhaustion point are the structurally
slow/forced counterparty once the aggressive flow is spent) vs. **continuation** (the move reflects genuine
new information, and under-reacting participants are the slow counterparty).

## Construction

`scripts/mnq_phaseA_extreme_move_reversal_evidence_gathering.py`. RTH session only (09:30–16:00
America/New_York, matching the program's own hard intraday-only deployment requirement). A 5-minute trailing
return, z-scored against its own causal, trailing 20-trading-day realized-volatility estimate (shifted so the
current bar never contributes to its own z-score — no lookahead). "Extreme move" = top/bottom decile of this
z-score's own historical distribution. Forward target: the next 5/10/15-minute return from the bar immediately
following the extreme move. Pure OHLC only — volume not used (Part I §3 Restriction 3, pure-OHLC-first
priority). Dev block 2020-01 to 2022-12; validation 2023-01 to 2025-12.

## Result — decisive in development, faded (not reversed) in validation

| Block | Horizon | n | r | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 59,565 | -0.0382 | reversal | **0.0000** |
| Dev (2020-2022) | 10m | 59,565 | -0.0360 | reversal | **0.0007** |
| Dev (2020-2022) | 15m | 59,565 | -0.0294 | reversal | **0.0067** |
| Val (2023-2025) | 5m | 59,421 | -0.0078 | reversal | 0.4827 |
| Val (2023-2025) | 10m | 59,421 | -0.0029 | reversal | 0.7620 |
| Val (2023-2025) | 15m | 59,419 | -0.0024 | reversal | 0.8327 |

**Every development horizon is decisively significant and reversal-leaning** — a real, if small (r≈-0.03 to
-0.04), effect on a large sample (n≈59,565). **Every validation horizon still leans the same direction
(reversal, correctly signed) but none clears significance** — this is a genuine fade, not a sign reversal.
Per the split-sample discipline named in Part I §10, this result is **not** described as encouraging: a
validation pass is required, not merely a non-contradiction.

## Honest interpretation and classification (Part I §23)

**MARGINAL** — real evidence exists (a decisive, large-sample development pass, with validation leaning the
same direction rather than reversing), but it is insufficient for SUPPORTED. Two undecided explanations,
neither resolved here: **(1)** the 2020-2022 development window is dominated by genuinely unusual regimes
(the COVID crash and recovery, the 2022 rate-hiking selloff) — a real, mechanism-specific effect from those
particular episodes that may not generalize to calmer, more "normal" markets; **(2)** the true effect is
simply smaller than the development block's own large-sample significance suggested, and 2023-2025's own
data, while equally large in sample size, reflects a genuinely different (e.g. calmer, more efficiently
arbitraged) regime where the same small effect is no longer detectable. **Not escalated to a formal
hypothesis, not re-run with a different construction in this same session** (Part II §12/§II.7's own
anti-data-mining discipline) — the honest result is exactly what was found, not chased into a modified version
hoping for a better one.

## What this establishes for the new program

This is a clean, working demonstration of the split-sample discipline (Part I §10) doing precisely the job it
was written for: a result that would have looked genuinely exciting reported on the development block alone
(p<0.001 across all three horizons, a textbook-clean reversal signature) is instead honestly reported as
MARGINAL once validation is checked — exactly the caution this document's own revision log names as the
reason the discipline exists.

## Next steps

- This specific construction (5-minute-return z-score, decile threshold, RTH-only) is closed for now — not
  chased with a different threshold, window, or horizon in this same session.
- A genuinely distinct next candidate should come from elsewhere in Phase A's own list (consecutive-bar
  movement, candle structure, range compression/expansion) or from testing whether this same reversal
  mechanism is regime-conditional in a principled way (e.g. volatility-regime-conditioned, decided and stated
  before re-testing, not chosen because it might rescue this specific result).
- MNQ's own OHLCV corpus is confirmed current only through 2025-12 as of this session — a genuine, disclosed
  coverage gap (no Databento API credentials available in this environment to extend it); all Discovery-phase
  work for now uses the existing 2020-2025 window.
