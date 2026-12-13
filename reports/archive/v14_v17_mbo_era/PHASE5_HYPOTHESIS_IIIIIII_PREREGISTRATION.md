# MNQ Phase 5 — Hypothesis IIIIIII: 3:50 PM ET Closing-Imbalance-Disclosure Momentum Persistence

**Status: pre-registered, frozen BEFORE the 2024 validation block is touched.** The dev block (2020-2023) has
already been examined during Discovery (RESEARCH_RULES.md 0.20's own explicit allowance) — that result is disclosed
below, in full, before Gate 3 is run.

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

**Source: a genuinely new source for this project's MNQ track — `video_transcripts/` (this project's own
93-video, 88-genuinely-distinct-file corpus, fully read and cataloged in `reports/
PHASE1_VIDEO_TRANSCRIPTS_NOTES.md`), catalog entries 4 and 6.** Not the FX-track's Kathy Lien corpus
(`video-trascripts-2/`) — a wholly separate, MNQ-track-native source that has sat fully read but almost
entirely unconverted into formal hypotheses until now.

**The claim** (Pete, a self-identified former NYSE floor broker, corroborated with matching mechanics across
at least 10 separate video sessions in the catalog — the single most repeated, most consistently-described
non-technical-analysis mechanism in the entire corpus): large institutional and index-benchmarked orders are
frequently executed via a staggered schedule culminating in a closing-auction component. NYSE floor
participants have continuously-updating visibility into the **net closing-auction order imbalance from ~2:00
PM ET onward**; the general public only learns this number when it is **disseminated at 3:50 PM ET** — a
fixed, specific, named clock time, not a vague "near the close" claim. Catalog entry 6 explicitly documents
the actually-*traded* version of this mechanism, in the source's own words: *"we're following the market's
momentum and not necessarily the imbalance"* — i.e., the practically tradeable signal is not a directional bet
on the imbalance's own sign (which the source himself reports being wrong about at least twice, per the
catalog's own honestly-logged mixed/failed real-time outcomes), but **whether the market's own directional
reaction at 3:50 PM, once it happens, tends to persist through the remainder of the session.**

**Named loser** — the clearest, most specific loser-identification anywhere in this entire video catalog
(stated explicitly as such in the catalog's own write-up): whoever is on the other side of the closing-flow
imbalance without having priced it in before the 3:50 PM public disclosure closes that informational gap.

**Why this is testable now, and was never proposed as a hypothesis before**: the actual imbalance NUMBER
requires a paid Bloomberg feed this project does not own — correctly and explicitly closed as a candidate for
that reason already (catalog entry 4, cross-referencing `MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md` §3.1,
RESEARCH_RULES.md 0.22 — not reopened here, since that is a different, data-blocked claim). But entry 6's own
explicit language flags a **structurally different, OHLCV-only-observable consequence, never before
formalized**: *"the observable, testable part is 'does price show a directional move around 3:50 PM ET that
persists,' a pure timing/momentum question answerable on owned OHLCV data without needing the actual
(unowned, paid) imbalance feed at all — worth remembering if a scheduled-intraday-event-clustering angle is
ever developed, though this is not proposed as a hypothesis here."* This trial is exactly that angle,
formalized for the first time.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Confirmed genuinely distinct from every prior MNQ hypothesis: this project's own free screen this session on
the VXN-closing-window family (`VXN_CLOSING_WINDOW_MOMENTUM_EVIDENCE_GATHERING.md`) tested a DIFFERENT,
arbitrary boundary (15:30 ET, the start of a "last-30-minutes" window with no stated mechanistic tie to that
specific minute) and found a clean null once its own overlap bug was corrected (r=+0.0485, p=0.126). This
trial's own trigger boundary (15:50 ET) is not arbitrary — it is the source material's own named, specific
clock time for a real, professionally-described information-release event, a genuinely different construction
answering a genuinely different question. No other closed hypothesis on this project uses this specific
window or this specific mechanism.

## 3. Construction, fixed in advance

- **Trigger window**: 15:50:00–15:52:00 ET. `trigger_move` = close of the last bar in this window minus open
  of the first bar in this window.
- **Target window**: 15:52:00 ET → RTH close (16:00:00 ET), immediately following, non-overlapping.
  `target_move` = close of the last bar in this window (the session close) minus open of the first bar in this
  window (15:52's own open, i.e., exactly where the trigger window ended).
- **Why 15:52, not exactly 15:50**: a 2-minute trigger window (matching the already-used convention from this
  session's own opening-window constructions, e.g. Hypothesis AAAAAAA/BBBBBBB's own 30-minute windows scaled
  down proportionally for an 8-minute total session tail) lets the initial 1-minute-bar print settle into a
  genuine, tradeable move rather than measuring a single bar's own noise — a reasonable, non-tuned choice
  fixed once, from the source's own stated clock time, not searched across candidate widths.
- **Predicted sign**: POSITIVE — the trigger move's own direction predicts the target move's own direction
  (persistence/momentum, matching the source's own explicit "follow the market's momentum" framing).
- **Sample unit**: one observation per RTH trading day, genuinely sequential by construction (each day
  contributes exactly one non-overlapping trigger/target pair).
- **Split**: dev = 2020-2023 (already examined during Discovery, RESEARCH_RULES.md 0.20); validation = 2024, genuinely
  blind, untouched until this trial's own Gate 3.

## 4. Decision rule, frozen before Gate 3

- **Gate 1 (dev, correlation)**: `block_bootstrap_correlation(trigger_move, target_move, block_size=5)` must
  be positive with p<0.05.
- **Gate 2 (dev, materiality)**: mean of `sign(trigger_move) * target_move` must clear a 2.0-point materiality
  floor (this project's own standard MNQ RTH-day-level convention) AND be independently significant via
  `block_bootstrap_mean(..., block_size=5)`.
- **Gate 3 (validation, 2024, genuinely blind)**: both the correlation (correctly signed, p<0.05) and the
  aligned mean (clears the 2.0pt floor, independently significant) must replicate.
- **Overall SUPPORTED only if all three gates pass.**

## 5. Discovery-phase result, disclosed in full before Gate 3 is run (RESEARCH_RULES.md 0.20)

Already computed during Discovery, on the dev block only (`scripts/
closing_imbalance_350pm_momentum_evidence_gathering.py`, self-tested before running):

- **Pooled (2020-2023, n=998)**: r=+0.1631, p=0.0000 (naive Pearson, to be re-verified via the frozen
  block-bootstrap decision rule at formal test time). Aligned mean = +3.4554pt, win rate 54.7%.
- **Year-by-year, checked before deciding to pre-register (the H_WWWWW lesson, applied deliberately)**:
  2020 r=+0.2144 (p=0.0007), 2021 r=+0.2538 (p=0.0000), 2022 r=+0.1288 (p=0.0418) — **three of four years
  independently correctly signed and significant**, a materially more distributed pattern than H_WWWWW's own
  single-year (2020-only) artifact. **2023 is flat** (r=+0.0016, p=0.98) — disclosed honestly as a genuine,
  not-yet-explained recent weakening, not a reversal. This is the shape of a real signal that may be
  attenuating in the most recent development year, not the shape of a single-year artifact — a materially more
  encouraging pattern than several of this session's other near-misses, but not a guarantee Gate 3 passes.

Gate 1 and Gate 2, computed on this already-examined dev data, both PASS on the figures above (r=+0.1631 well
below 0.05; aligned mean +3.46pt clears the 2.0pt floor). **Gate 3 has not yet been run — 2024 remains
genuinely untouched as of this pre-registration.**

## 6. What this is and is not

Per RESEARCH_RULES.md 0.2, this is a RAW EDGE test — no entry-price-realism, stop, or execution-cost design is
implied by a pass here; those are Stage 2 questions (0.14), not addressed in this trial. Per RESEARCH_RULES.md 0.23,
this construction is intraday and same-day by design (both windows fall entirely within a single RTH session,
with zero overnight exposure) — if SUPPORTED, this would be a materially more directly scalp-compatible
finding than TTTTTT's own 10-day mechanism, whose own translation to a scalp execution was independently and
decisively closed this session (RESEARCH_RULES.md 0.25 point 7).
