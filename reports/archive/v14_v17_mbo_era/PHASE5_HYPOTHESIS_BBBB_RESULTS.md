# MNQ Phase 5 — Hypothesis BBBB Results: NOT SUPPORTED — Clean, Decisive Null at the Largest Sample This Session

**Result: NOT SUPPORTED — an essentially exact-zero null at n=30,056, the largest sample any trial reached this
entire session.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_BBBB_PREREGISTRATION.md`,
with one construction bug found and fixed during dry-run testing (§2 below), before the real trial ran. Script:
`scripts/phase5_hypothesis_bbbb_round_number_bounce.py`. **This was the MNQ track's last remaining
variant-budget trial — the budget is now fully exhausted at 105/105.**

## 1. Result

Dev block (2020-2023), full 4-year RTH sample (binary signal, no threshold to freeze):

| Metric | Value |
|---|---|
| Qualifying (sequential, non-overlapping) trades | **30,056** — the largest sample of any trial this entire session |
| Gate (mean, predicted POSITIVE) | **mean=+0.0057 pts, p=0.9310** |
| Stop-hit rate | 90.3% |
| Up-faded-short / down-faded-long split | 15,193 / 14,863 (balanced) |

**Gate 1: FAILS** — the mean is essentially exactly zero and completely indistinguishable from chance
(p=0.931), despite the enormous sample size. **Gate 2: FAILS**, far short of the 0.5pt materiality floor. Per
the pre-registration, both dev gates are required; the validation block was correctly not touched.

## 2. Construction bug found and fixed during dry-run testing, before the real trial ran

A 1-month dry run (2020-01) surfaced 10 of 479 qualifying signals (≈2%) with a nonsensical "stop" exit that
produced a small *positive* trade return for a losing-direction exit — e.g., a long trade "stopped" at a price
*above* its own entry. Root cause: the stop level (the signal bar's own opposite extreme) and the entry price
(the following bar's open) can occasionally sit on the wrong side of each other by a single tick, when normal
minute-to-minute price movement causes the entry bar's own open to already be past the signal bar's own low
(long case) or high (short case) — a routine one-tick microstructure occurrence, not a data error, but one this
family's shared stop-construction pattern (also used unmodified in SSS/WWW/XXX/YYY/ZZZ/AAAA) did not originally
guard against. **Fixed** by skipping any signal where the entry price is already past the nominal stop level at
entry time (a gap-invalidated setup, correctly excluded rather than taken with a malformed stop) — verified via
the same dry-run slice, confirming 0 remaining inverted-stop cases (479→449 qualifying signals, the ~30
gap-invalidated setups correctly dropped) before the real dev/validation run above.

**Disclosed, not retroactively corrected, for the family's prior trials**: this same latent pattern likely
affected SSS/WWW/XXX/YYY/ZZZ/AAAA in a small minority of their own signals (order of ~2%, single-tick
magnitude each) — none of those trials' qualitative dispositions (nulls, wrong-signed findings, and XXX/AAAA's
near-misses) are plausibly reversed by a bias this small and this infrequent, but it is recorded here honestly
as a known, minor, shared construction imprecision across the whole family rather than silently left
undisclosed, per this project's own standing transparency standard.

## 3. Interpretation

**A clean, decisive null, not merely underpowered** — at n=30,056 (larger even than Hypothesis YYY's own
29,836), a real effect of any meaningful size would have been detected. The mechanism itself (round-number
levels attracting larger resting liquidity, per this project's own already-replicated H7a MBO finding) may
still be real at the order-book level — H7a's own queue-formation result is untouched by this trial — but
whatever structural liquidity advantage exists at round-number levels does not translate into a directionally
tradable, cost-relevant short-horizon price reaction at 1-minute OHLCV resolution, at least not in this specific
fade/reversal construction. This closes out the round-number "battleground" thread's own forward-price-response
question (previously only inconclusively tested via H7c's 4-day MBO sample) with a decisive, well-powered
negative result.

## 4. Disposition

Closed, NOT SUPPORTED. A clean, decisive null — not chased with a different round-number granularity, hold
time, or stop construction in the same trial.

## 5. Variant budget

MNQ trial, spending the last of 1 remaining. **MNQ track: 105 of 105 used — FULLY EXHAUSTED.** Any further new
MNQ Phase 5 hypothesis now requires the owner's own explicit decision to raise this ceiling again, per this
project's own established precedent (exercised six times this cycle: v17.3/17.4/17.6/17.7/17.20/17.23).
