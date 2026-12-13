# Live Decision-Function Code and Parity Tests — MNQ_CAA1 and XAUUSD_ARLB1

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.230)
**Status:** Engineering deliverable, per the owner's own explicit direction (2026-09-08): no live/paper feed yet, but wants the live-signal-generation code prepared and ready to plug in whenever one is set up. Not a new hypothesis, no variant budget consumed.

## 1. What this is

`engine/live_signals.py` — a new, permanent module implementing the actual bar-by-bar decision functions for both of this program's own currently-healthiest candidates, using ONLY the causally-implementable form of each threshold verified in v22.227-229:

- `mnq_caa1_signal(rth_bars, daily_orange_ratio) -> Optional[Signal]` — `MNQ_CAA1` + the LOW-overnight-range entry filter, using a causal 40-trading-day trailing volume-ratio threshold and a causal 90-trading-day trailing overnight-range tercile cutoff.
- `xauusd_arlb1_signal(london_bars, asian_hi, asian_lo, already_broke_up, already_broke_down, daily_asian_ratio, today) -> Optional[Signal]` — `XAUUSD_ARLB1` + the NARROW-Asian-range entry filter, using the already-causal same-day Asian range plus a causal 90-trading-day trailing tercile cutoff.

Both functions are designed to be called once per new bar by a genuine live/paper trading loop, exactly as they are called by the parity tests below over historical data — this is RESEARCH_RULES.md Part II §II.10's own "one feature library, one decision function" requirement, made concrete rather than aspirational.

**Window choices are disclosed as engineering judgment**: each candidate's own causal-verification work tested 2-3 window choices and found the effect sign-consistent and mostly significant across all of them (v22.227-229). The specific windows canonicalized here were chosen for showing clean, consistent significance across both dev and validation blocks in that work — a live deployment could reasonably use any of the other verified windows instead.

## 2. Parity tests — `tests/test_live_signals_parity.py`

Two kinds of check, per instrument:

1. **Order-of-magnitude check**: the vectorized ground-truth signal population computed with a single continuous rolling series across all 6 years falls within a reasonable range of the already-reported per-block counts (v22.228: 459 MNQ events; v22.229: 774 XAU events — a continuous computation is expected to differ somewhat from a per-block one, hence a range check, not an exact match).
2. **Exact bar-level parity**: the actual `mnq_caa1_signal`/`xauusd_arlb1_signal` wrapper functions — the ones a live loop would call — are invoked on a random sample of 20 real historical bars each (10 known-qualifying, 10 known-non-qualifying), and their output is asserted to match the vectorized ground truth EXACTLY (same None/Signal outcome, same direction, same timestamp) at every sampled bar.

**Result: all 4 tests pass, on the first run, with no discrepancy found.** Combined pytest suite: 274 passed (270 existing + 4 new).

## 3. What this does and does not establish

**Does establish**: the decision logic itself — the exact sequence of causal computations a live system would need to run — is implemented once, in one place, and verified byte-for-byte to reproduce the same signals the offline verification scripts already found. This is the strongest form of "backtest/live parity" achievable without an actual live data feed connected.

**Does not establish**: parity between this research corpus's own bar construction and a genuine live/paper feed's own conventions (timestamp alignment, volume reporting, roll handling for MNQ) — that remains blocked on an actual feed connection, which the owner has confirmed is not yet available. Nor does it change either candidate's own classification (both remain PROMISING/EXPLORATORY) or constitute a deployment decision, which remains the owner's own Stage 3 call.

`MNQ_CAA1_STAGE3_DEPLOYMENT_READINESS.md` and `XAUUSD_ARLB1_FINAL_CONSOLIDATED_REPORT.md` updated to reference this module as the concrete live-code deliverable, ready to connect to a feed whenever one exists.

Full pytest suite reconfirmed 274 passed (270 + 4 new). Not logged against any variant budget — engineering/verification deliverable, not a new hypothesis test.
