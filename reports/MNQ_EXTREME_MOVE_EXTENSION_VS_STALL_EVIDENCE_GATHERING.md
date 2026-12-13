# MNQ — Extreme-Move Extension vs. Stall: Does a Genuine Price-Only Stall Concentrate the Reversal Lean?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.27)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_extreme_move_extension_vs_stall_evidence_gathering.py`

## 1. Motivation

A momentum/exhaustion refinement of the extreme-move-reversal base candidate (v19.1, MARGINAL) — a genuinely fresh, PRICE-ONLY construction distinct from the already-tested v21.5 "exhaustion after extreme move" screen (NULL), which required a volume drop-off jointly with no further price progress and only ever examined that single "stalled" subset in isolation. This screen instead splits the *full* extreme-move population into EXTENDING vs. STALLED subsets using price action alone, and compares both subsets' own forward return head-to-head — the kind of controlled refinement of an already-independently-interesting component Part I §25 (Phase F) calls for.

## 2. Pre-registered hypothesis

Stated before any result was seen: a STALLED move (no further price extension over the next 3 bars) is more consistent with a genuine exhaustion/reversal account — the initial move ran out of the order flow needed to sustain itself, and the reversal lean already present in the base construction (v19.1) should concentrate here. An EXTENDING move (fresh progress continues) is more consistent with sustained directional pressure and should show a *weaker* reversal lean (or even continuation) than the stalled subset. Both subsets are reported in full regardless of outcome (Part I §12).

## 3. Construction

Reuses v19.1's own frozen extreme-move detection verbatim (5-minute return z-scored against a causal trailing 20-day realized-volatility estimate, top/bottom decile per block). For each event, checks whether the following 3 bars make any further high/low progress beyond the event bar's own close in the move's own direction (EXTENDING) or not (STALLED). Forward 5/10/15-minute return measured from the confirmation point (3 bars after the event, a later and more conservative entry than v19.1's own original test), signed onto the *original* move's own direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Subset | n | 5m (p) | 10m (p) | 15m (p) |
|---|---|---|---|---|---|
| Dev | EXTENDING | 58,097 | −0.000037 (**0.0127**) | −0.000053 (**0.0247**) | −0.000050 (0.0860) |
| Dev | STALLED | 1,468 | +0.000006 (0.8400) | +0.000040 (0.5173) | +0.000006 (0.8360) |
| Val | EXTENDING | 58,285 | −0.000008 (0.4927) | +0.000004 (0.8327) | −0.000002 (0.9520) |
| Val | STALLED | 1,136 | +0.000015 (0.7933) | +0.000048 (0.4007) | +0.000062 (0.3287) |

## 5. Interpretation

**The pre-registered hypothesis is not supported — if anything, the point estimate points the opposite way.** The STALLED subset (only ~2.5% of all extreme-move events; a genuine price-only stall over just 3 bars is rare) leans *continuation*, not reversal, in **both** blocks, consistently, though never close to significance (best p=0.33) — a real, disclosed power limitation given the small subset size (n=1,136–1,468). This is the opposite direction from what the exhaustion account predicted.

The EXTENDING subset, comprising ~98% of the population, essentially reproduces the base v19.1 finding at a very slightly diluted magnitude: development significant reversal-leaning at 5m/10m (p=0.013, 0.025), not quite at 15m (p=0.086); validation shows no significant cell and small, inconsistently-signed point estimates — the same "real dev effect, fails validation" shape already extensively documented for this base candidate.

**Classified NULL for the extension-vs-stall discrimination hypothesis** — a genuine price-only stall does not concentrate this candidate's own reversal lean; the small stalled subset instead leans (non-significantly) the other way in both blocks. Does not alter v19.1's own MARGINAL classification of the underlying extreme-move-reversal candidate, which stands unchanged (the EXTENDING subset here is effectively the base population restated).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
