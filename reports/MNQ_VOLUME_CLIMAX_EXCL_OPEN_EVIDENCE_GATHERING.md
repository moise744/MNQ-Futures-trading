# MNQ — Volume-Climax Bar Excluding the Opening 30 Minutes: Isolating a Genuine Intraday Surprise

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.31)
**Status:** Discovery-phase screen, explicitly labeled a lookahead diagnostic (as v22.30). Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_volume_climax_excl_open_evidence_gathering.py`

## 1. Motivation

An independently-motivated refinement of the volume-climax candidate (v22.30, clean NULL). That screen's own report explicitly flagged — *before* seeing what excluding the open would do — that its climax bar was heavily and mechanically concentrated in the RTH open's own first 30 minutes (~53–65% of all events), a well-known structural artifact of the open itself (the day's own largest single influx of new orders/information) rather than a genuine mid-session "surprise" volume spike. This screen tests the identical mechanism, restricted to the day's own single highest-volume bar *excluding* the first 30 minutes — an independently-motivated structural refinement (removing a known confound), not a post-hoc rescue of a promising result (v22.30 was a clean null, not a near-miss needing saving).

## 2. Disclosed lookahead caveat (unchanged from v22.30)

Identifying "the day's own maximum-volume bar" (even restricted to post-09:59:59) still requires knowing no later bar in the same window will have higher volume — an honest, explicitly-labeled lookahead diagnostic, not a live-tradable signal in its tested form.

## 3. Construction

Identical to v22.30 except the climax-bar search is restricted to bars at least 30 minutes after the RTH open. Direction = sign(close − open); forward 5/10/15-minute return signed onto that direction. One observation per trading day; block-bootstrap significance with block_size=5. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) | Median timing (min. since open) |
|---|---|---|---|---|---|
| Dev | 774 (337 bull / 437 bear) | −0.000391 (**0.0007**) | −0.000268 (**0.0320**) | −0.000372 (**0.0447**) | 77.0 |
| Val | 771–772 (296 bull / 476 bear) | −0.000054 (0.6253) | −0.000103 (0.3120) | −0.000169 (0.1487) | 60.0 |

## 5. Interpretation

**A meaningfully stronger result than the unconditioned version.** Removing the mechanical open-of-session confound sharpens the effect considerably: development now clears significance at **all three horizons** (v22.30's own unconditioned version cleared none), with roughly 2× the point-estimate magnitude at 5m (−0.000391 vs. −0.000185). This is a genuine, structurally-motivated improvement — exactly the kind of confound removal §12's own discipline distinguishes from a post-hoc rescue, since the exclusion criterion was stated in advance for a stated reason, not discovered by trying several cutoffs until one worked.

**Validation stays correctly (reversal) signed at every horizon — 6 of 6 cells now, matching the "directional texture" already noted across this cluster of screens (v22.26, v22.29, v22.30) — but does not clear significance anywhere** (best p=0.149 at 15m, a genuine near-miss, not a pass). This is the program's own recurring "real development effect, fails validation" shape, here on a notably cleaner and more internally consistent development signal than the unconditioned version produced.

**Classified MARGINAL** — a real, sign-consistent, structurally-motivated development effect across all three horizons, insufficient for SUPPORTED or PROMISING/EXPLORATORY once validation is honestly checked (Part I §10). Not escalated to a year-by-year replication this session (reserved for gate-passing candidates per established practice) — noted as a reasonable candidate for one if revisited. Still governed by the disclosed lookahead caveat (§2): any further work on this construction would first require a genuinely causal, real-time re-formulation before being treated as more than an existence question.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
