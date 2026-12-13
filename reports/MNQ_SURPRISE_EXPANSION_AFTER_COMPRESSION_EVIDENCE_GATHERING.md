# MNQ Surprise Expansion After Compression: Directional Sequence Test

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.168)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

Continuing the fourth-independent-directional-edge search, building on the just-validated range-persistence classifier (v22.166) but asking a genuinely fresh, sequence-based DIRECTIONAL question — not another regime-conditioning test of an existing candidate (a family already tried repeatedly on this program, e.g. v22.2/v22.19/v22.21/v22.74, all NULL/contradicted).

**MARKET STATE** → compressed 30-minute block (v22.166's own definition). **EVENT** → persistence *fails*: the immediately following block's own range is a "surprise expansion" (top tercile of the compression population's own forward-range distribution). **QUESTION** → does the direction of that surprise-expansion block predict continuation or reversal in the block immediately after it?

**Mechanism, named loser**: a surprise expansion after a quiet period reflects either genuine, newly-arrived information (CONTINUATION — early fade is disadvantaged) or an overreaction on thin, still-repricing liquidity emerging from a quiet regime (REVERSAL — chasing it as informed is disadvantaged). Both tested equally.

## 2. Construction

`scripts/mnq_surprise_expansion_after_compression_evidence_gathering.py`. Reuses v22.166's own frozen compression-event definition verbatim. Surprise-expansion threshold computed causally within each evaluation block separately. Target = the third block's own close-to-close return, signed onto the surprise-expansion block's own direction.

## 3. Result

| Block | n sequences | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 322 | +0.000209 | 0.1047 | continuation (ns) |
| Validation (2023-2025) | 333 | +0.000059 | 0.3920 | continuation (ns) |

Sign-consistent (both continuation-leaning, no flip) but neither block clears significance — development is a near-miss, validation is not close.

## 4. Classification

**NULL.** A mild, sign-consistent lean is disclosed honestly but does not clear this program's own bar for MARGINAL (which requires at least one block to actually reach significance). Not escalated by adjusting the surprise threshold or horizon after seeing the result.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
