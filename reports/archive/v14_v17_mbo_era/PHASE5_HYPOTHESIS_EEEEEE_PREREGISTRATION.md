# Phase 5 — Hypothesis EEEEEE Pre-Registration: H_DDDDDD's Own Design, With a Genuinely Tight (0.5×ATR) Stop

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 3 (validation) is run (RESEARCH_RULES.md 0.7/0.20). MNQ variant budget before this trial: 159
of 175 used, 16 remaining.

## 0. Why this trial, and why now

H_DDDDDD (H_CCCCCC's own signal, executed with a 1.5×ATR(20) stop and a 30-minute exit) is ★ SUPPORTED ★ on
both gates — but its own stop-hit rate was **0.0% in both dev and validation**, disclosed explicitly in
`reports/PHASE5_HYPOTHESIS_DDDDDD_RESULTS.md` as meaning that trial is **not informative about how a
genuinely tight, scalp-appropriate stop would perform** — the 1.5×ATR(20) stop, reused for consistency with
H_AAAAAA/H_BBBBBB, is comfortably oversized relative to H_CCCCCC's own already-characterized MAE profile.
This trial isolates the stop-width variable alone — everything else in H_DDDDDD's own already-validated
design (entry at the touch price, direction, the 30-minute exit) is held fixed — a single-variable isolation
matching this project's own established WWW→XXX precedent exactly (which isolated a stop-width change in the
opposite direction, tight-to-wide; this trial goes wide-to-tight).

**How the tighter multiple was chosen, and why it is NOT reverse-engineered from H_CCCCCC's/H_DDDDDD's own
MAE table**: per RESEARCH_RULES.md 0.7's discipline against deriving an execution parameter from the very data it will
be tested on, this trial does **not** pick a fixed point value read off the already-published MAE
distribution (e.g., "use 14pt because that was the median MAE" would be exactly this violation). Instead it
reuses **0.5× ATR(20)** — a smaller, but still principled and ATR-scaled (hence adaptive to prevailing
volatility, not a fixed number), multiple already used elsewhere in this project's own history
(`scripts/phase5_hypothesis_l_test.py`'s own `ATR_MULTIPLE = 0.5`) for an unrelated construction. Reusing an
already-established, independently-motivated multiple — rather than inventing a new one calibrated to this
specific signal's own MAE table — keeps this trial's own stop choice principled rather than fit to the
result it is meant to test.

## 1. Mechanism (RESEARCH_RULES.md 0.6, inherited from H_CCCCCC/H_DDDDDD unchanged)

Unchanged (0.6): resting STOP orders cluster just beyond the prior trading day's own RTH high/low; triggering
them mechanically fuels continuation through the level. This trial does not test a new mechanism — it tests
whether the ALREADY-VALIDATED mechanism, captured with a materially tighter risk budget, remains net
profitable — directly relevant to whether the underlying edge can support a genuinely scalp-sized stop, not
merely a consistency-preserving wide one.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 164 prior entries). Genuinely distinct from every prior
trial: H_DDDDDD's own stop distance (1.5×ATR(20)) has never been isolated and reduced on this specific
signal. This is a legitimate new hypothesis variant (RESEARCH_RULES.md 0.19 — a stop-width change is explicitly named
there as a new variant, not a parameter tweak requiring no logging), not a re-specification of H_DDDDDD,
which remains untouched and independently SUPPORTED.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

Identical to H_DDDDDD's own already-frozen construction in every respect **except the stop multiple**:

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31, validation block
  2024-01-01 → 2024-12-31 (genuinely blind, untouched until Gate 3).
- **Base signal**: H_CCCCCC's own frozen construction, reused byte-for-byte — first touch each session of the
  prior trading day's own RTH high (resistance) or low (support).
- **Entry**: at the touch price itself.
- **Direction**: LONG on a resistance touch, SHORT on a support touch — unchanged.
- **Stop**: **0.5× ATR(20)** (changed from H_DDDDDD's own 1.5×), same causal, RTH-session-bounded daily
  true-range construction (`build_daily_atr`, reused verbatim).
- **Exit**: 30 minutes after the touch bar, or the stop, whichever comes first — unchanged.
- **Same-day overlap-skip logic**: unchanged, reused verbatim from H_DDDDDD's own `build_trades`
  implementation (only the `ATR_MULT` constant changes).
- **Statistical test**: `block_bootstrap_mean` (block_size=1, n_bootstrap=2000, seed=0) — unchanged.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** — unchanged.
- **Materiality floor: 2.0 points** — unchanged.
- **Gate 1 (dev block)**: mean trade return `> 0` **AND** `p < 0.05`.
- **Gate 2 (dev block)**: mean trade return `> 2.0pt`.
- **Gate 3 (validation block, genuinely blind — run ONLY if Gates 1 AND 2 both pass)**: mean trade return
  `> 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if Gates 1, 2, and 3 all pass.**
- **Explicitly disclosed in advance**: a tighter stop is expected, mechanically, to (a) increase the stop-hit
  rate materially above H_DDDDDD's own 0.0%, and (b) plausibly reduce the mean trade return versus H_DDDDDD's
  own +28.88pt (dev) / +40.90pt (validation), since some trades that would have recovered under the wider
  stop will now be cut short at a loss. Whether the net result still clears both gates is the genuine, open
  question this trial answers — a lower mean than H_DDDDDD's own is not itself a failure signal, only falling
  short of the frozen decision rule above is.

## 5. Variant budget

To be logged as `H_EEEEEE_dddddd_tight_atr_stop_mnq` once run. MNQ variant budget before this trial: 159 of
175 used, 16 remaining.
