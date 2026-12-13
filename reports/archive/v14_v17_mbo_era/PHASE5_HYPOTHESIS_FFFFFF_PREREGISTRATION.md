# Phase 5 — Hypothesis FFFFFF Pre-Registration: H_EEEEEE's Own Design, With a Genuinely Shorter (10-Minute) Hold

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 3 (validation) is run (RESEARCH_RULES.md 0.7/0.20). MNQ variant budget before this trial: 160
of 175 used, 15 remaining.

## 0. Why this trial, and why now

Two consecutive stop-width isolations (H_DDDDDD at 1.5×ATR, H_EEEEEE at 0.5×ATR) both cleared every gate with
nearly identical results, and further stop-tightening along that specific axis was deliberately paused
(`reports/PHASE5_HYPOTHESIS_EEEEEE_RESULTS.md`) to avoid searching a single threshold indefinitely. This
trial isolates a **different** variable — **holding time** — left untouched by either prior trial (both used
the same 30-minute exit, the exact horizon H_CCCCCC's own raw edge was originally validated at).

**Directly motivated by the already-published characterization** (`scripts/characterize_cccccc_execution_design.py`):
the continuation move materializes almost immediately after the touch — mean aligned move is already
+32.35pt by +5 minutes and +32.91pt by +10 minutes, both already close to the full +33.6pt measured at the
already-validated +30-minute horizon. This raises a direct, well-motivated question this project has not yet
asked: does a materially SHORTER hold — closer to a genuine scalp, per RESEARCH_RULES.md §0.25's own "short holding
periods" execution mandate — still clear both gates, or does cutting the hold short give up enough of the
edge (or introduce enough added noise from an earlier, less-settled exit point) to fail?

**Chosen exit time, and why 10 minutes specifically, not a number reverse-engineered from the characterization's
own most-favorable-looking checkpoint**: the characterization table reports checkpoints at 5, 10, 15, 20, 25,
and 30 minutes, all showing broadly similar values (+32.3 to +33.7pt) — no single checkpoint stands out as
obviously "best," so there is no risk of cherry-picking the strongest-looking value. 10 minutes is chosen as a
round, natural, one-third-of-the-original-horizon reduction — genuinely shorter (directly addressing the
scalping-mandate question) while still comfortably past the earliest checkpoint measured, avoiding the
opposite risk of selecting the single most extreme (shortest) value tested only because the table happens to
include it.

**Stop retained at H_EEEEEE's own already-validated 0.5×ATR(20)** (not H_DDDDDD's wider 1.5×), since two
consecutive trials have now shown this tighter stop performs identically to the wider one — building on the
more scalp-compatible, already-confirmed base rather than reintroducing the wider stop for no reason.

## 1. Mechanism (RESEARCH_RULES.md 0.6, inherited from H_CCCCCC unchanged)

Unchanged (0.6): resting STOP orders cluster just beyond the prior trading day's own RTH high/low; triggering
them mechanically fuels continuation through the level. This trial tests whether that mechanism's own effect
is realized quickly enough to be captured on a genuinely short (10-minute) hold, not a new mechanism.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 165 prior entries). Genuinely distinct from every
prior trial: neither H_DDDDDD nor H_EEEEEE tested any exit horizon other than 30 minutes. This is a
legitimate new hypothesis variant (RESEARCH_RULES.md 0.19 — a holding-period change is explicitly a new variant, not
a parameter tweak), isolating the hold-time dimension exactly as H_EEEEEE isolated the stop-width dimension —
not a re-specification of either prior trial, both of which remain untouched and independently SUPPORTED.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

Identical to H_EEEEEE's own already-frozen construction in every respect **except the hold time**:

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31, validation block
  2024-01-01 → 2024-12-31 (genuinely blind, untouched until Gate 3).
- **Base signal**: H_CCCCCC's own frozen construction, reused byte-for-byte — first touch each session of the
  prior trading day's own RTH high (resistance) or low (support).
- **Entry**: at the touch price itself. **Direction**: LONG on a resistance touch, SHORT on a support touch.
- **Stop**: 0.5× ATR(20) — unchanged from H_EEEEEE.
- **Exit**: **10 minutes** after the touch bar (changed from H_DDDDDD's/H_EEEEEE's own 30 minutes), or the
  stop, whichever comes first.
- **Same-day overlap-skip logic**: unchanged, reused verbatim.
- **Statistical test**: `block_bootstrap_mean` (block_size=1, n_bootstrap=2000, seed=0) — unchanged.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** — unchanged. **Materiality floor: 2.0 points** — unchanged.
- **Gate 1 (dev block)**: mean trade return `> 0` **AND** `p < 0.05`.
- **Gate 2 (dev block)**: mean trade return `> 2.0pt`.
- **Gate 3 (validation block, genuinely blind — run ONLY if Gates 1 AND 2 both pass)**: mean trade return
  `> 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if Gates 1, 2, and 3 all pass.**
- **Explicitly disclosed in advance**: the mean trade return is expected to be somewhat lower than
  H_EEEEEE's own (since less of the edge's own full +33.6pt-by-30min value is captured by 10 minutes,
  per the characterization's own +32.91pt-by-10min figure) — a materially lower mean than H_EEEEEE's is not
  itself a failure signal, only falling short of the frozen decision rule above is.

## 5. Variant budget

To be logged as `H_FFFFFF_eeeeee_short_10min_hold_mnq` once run. MNQ variant budget before this trial: 160
of 175 used, 15 remaining.
