# MNQ Phase 5 — Hypothesis III Results: NOT SUPPORTED — Clean Null, No Reversion Effect Found

**Result: NOT SUPPORTED — a clean falsification on the dev block, not a near-miss.** VIX spikes (top decile
of daily % change, threshold frozen at the dev block's own 90th percentile = +8.62%) show no next-day
reversion in MNQ at all — the mean next-day return is actually slightly negative and nowhere near
significance. Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_III_PREREGISTRATION.md`.
Script: `scripts/phase5_hypothesis_iii_vix_spike_reversion_mnq.py`.

## 1. Result

Dev block (2020-2023), n=102 qualifying VIX-spike days:

| Metric | Value |
|---|---|
| Mean next-day MNQ return | −3.83 pts |
| p-value | 0.8450 |
| Sharpe | −0.0189 |
| vs. 2.0pt materiality floor | Short (and wrong-signed) |

**Gate 1 (dev mean > 0, significant): FAIL. Gate 2 (dev cost floor): FAIL.** Per the pre-registration, the
validation block was correctly not touched (avoiding wasting a look at 2024 data on an already-dead
candidate).

## 2. Interpretation

No evidence whatsoever of a next-day "fear exhaustion" reversion following a VIX spike, at this specific
threshold/horizon. This is a genuinely different failure mode from the rates-channel family's near-misses
(FFF/GGG/HHH all showed correctly-signed, dev-significant effects that just didn't confirm cleanly OOS) — here
there was no dev-block signal to lose in the first place. Consistent with, though not proof of, the
possibility that "buy the VIX spike" reversion — a fairly well-known practitioner heuristic — is either
already priced/arbitraged away, or requires a different specific construction (a different horizon, a
different spike definition, or conditioning on the spike's own context) than the one tested here.

## 3. Disposition

Closed, not chased with a different threshold or horizon per RESEARCH_RULES.md 0.7's discipline. This specific
construction (1-day-ahead, 90th-percentile VIX-%-change spike, unconditional) is falsified; this does not
rule out every possible operationalization of "volatility-spike reversion" as a category, only this one.

## 4. Variant budget

MNQ trial, spending 1 of 10 newly-available trials. **MNQ track: 86 of 95 used, 9 remaining.**
