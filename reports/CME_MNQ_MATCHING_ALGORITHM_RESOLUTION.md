# CME MNQ/NQ Matching Algorithm — Resolution of a Standing Open Question

**Status**: Resolved. **Established fact** (per RESEARCH_RULES.md §6's claim-type taxonomy), verified via two
independent external sources, not a statistical finding and not requiring PSR/DSR or any of this project's
hypothesis-testing machinery.

## The question

Since the Johnson DMA book-reading phase began, five separate passages (Chapter 2 §2's general claim that
"listed derivatives exchanges" commonly use price/pro-rata matching; Chapter 3 §3's stronger, more specific
repetition of the same claim; Chapter 8 §8.3's confirmation that CME specifically uses pro-rata for its
Eurodollar futures; Chapter 8 §8.4's finding that the entire depth-driven-order-aggressiveness literature is
explicitly *conditioned* on price/time vs. pro-rata matching; Chapter 9 §9.2's finding that the layering
tactic's own value likewise depends on which matching rule applies; and Appendix E's Table E-5 showing a
price/time-vs-pro-rata split among U.S. options exchanges) all pointed at the same unresolved question without
ever answering it for MNQ/NQ specifically: **does CME use price/time (FIFO) or price/pro-rata matching for the
Micro E-mini Nasdaq-100 (MNQ) and E-mini Nasdaq-100 (NQ) futures contracts this project actually trades?**

This was flagged throughout as a genuinely open, bounded, low-cost fact-check — not a hypothesis, not
requiring new data or new methodology, just an external lookup this project had not yet performed.

## The answer

**MNQ and NQ both use FIFO (First-In-First-Out, i.e., price/time priority) matching, with no pro-rata
component.**

This was verified via two independent sources:
1. A web search synthesizing CME Group's own public FAQ documentation, which states plainly that Micro E-mini
   futures use "FIFO (First in, first out) algorithm, identical to their E-mini counterparts," and that CME's
   different equity-index products (MES, MNQ) use FIFO specifically, distinct from the pro-rata or hybrid
   models used elsewhere in CME's product suite (e.g., interest-rate products like Eurodollar, already
   confirmed pro-rata by the Johnson book itself).
2. Databento's dedicated technical blog post on CME matching algorithms (a data vendor whose business depends
   on getting this right for institutional clients), which explicitly lists "ES, NQ, ZN, ZF, ZB, CL outrights"
   as FIFO-matched products, accounting for 70.3% of CME volume by this source's own accounting, and states
   plainly: "Aggressing orders match resting orders at the same price level by time priority until filled."
   The source notes MNQ is not separately distinguished from NQ in its own accounting, i.e., both fall under
   the same E-mini-Nasdaq-100 product family and matching regime.

A direct fetch of CME's own "Matching Algorithm Overview" education page timed out and could not be quoted
directly; a fetch of CME's Confluence client-systems wiki page confirmed the *structure* of the claim (pro-rata
is the named exception for specific products, not the default) without independently re-stating the MNQ/NQ
answer. Two independent, mutually corroborating sources — one derived from CME's own FAQ, one from a
specialist data vendor's dedicated technical writeup — is treated as adequate confirmation for a factual,
publicly-documented market-structure claim of this kind (this is a lookup, not a statistical inference; the
usual PSR/DSR/multiple-testing apparatus this project applies to research findings has no bearing here).

## What this does and does not change

**Does not trigger a Phase 5 reopening.** Per `PHASE5_PROGRAM_CLOSING_REPORT.md` §8's four reopening
conditions (new mechanism / new dataset / new methodology / new evidence), this resolution is the *opposite*
of a reopening trigger: it **confirms**, rather than contradicts, the implicit assumption this project's own
closed MBO queue-position work (idea #7, idea #14/H22) was already built on — those designs reasoned about
queue formation, time-priority promotion, and FIFO-style depth dynamics, which is exactly the regime MNQ/NQ
turn out to actually use. There is no discrepancy to resolve and no new mechanism this resolution introduces.
If anything, this *removes* a standing caveat rather than adding one: the closed queue-position work no longer
carries an open "but what if MNQ is actually pro-rata?" asterisk.

**Does retroactively validate why the Johnson DMA book's own order-book-depth/order-placement literature
(Chapter 8 §8.2/§8.4) was correctly treated as corroborating context for the closed MBO queue-position work,
not merely "possibly relevant."** Since MNQ is confirmed FIFO, the entire body of cross-market
depth-driven-aggressiveness research this project logged throughout that reading — which the book itself
explicitly said applies "less" under pro-rata regimes — does apply to MNQ without qualification. This is a
minor, retrospective tightening of already-recorded notes, not a new finding requiring action.

**No engine code, hypothesis, or config assumption needs to change.** Nothing in `engine/` currently encodes
an explicit pro-rata-vs-FIFO assumption that this resolution would contradict; this was a knowledge gap, not
an implementation bug.

## Disposition

This closes the single most concrete, bounded action item to survive the Johnson DMA reading (per
`PHASE1_JOHNSON_DMA_KNOWLEDGE_MAP_AND_MECHANISM_CATALOG.md`'s ranked list, item 1). No further action required
on this specific question. Recorded here as a standalone fact-check resolution, cross-referenced from
`PHASE1_JOHNSON_DMA_NOTES.md` and `config/project_config.yaml`.
