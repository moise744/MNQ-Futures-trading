# MNQ Phase 5 — Hypothesis VVV Results: NOT SUPPORTED — Decisively WRONG-SIGNED, Not a Null

**Result: NOT SUPPORTED — and not a null result. The predicted continuation direction is cleanly, decisively
falsified, with the OPPOSITE sign holding at very high significance.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_VVV_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_vvv_consecutive_bar_momentum.py`.

## 1. Result

Dev block (2020-2023), full 4-year RTH sample (no threshold to freeze — this is a binary signal):

| Metric | Value |
|---|---|
| Qualifying (sequential, non-overlapping) trades | **25,218** — by far the largest sample of any trial this session |
| Gate (mean, predicted POSITIVE) | **mean=−0.7314 pts, p=0.0000** |
| Stop-hit rate | 41.0% |
| Long/short split | 12,874 long, 12,344 short (roughly balanced) |

**The predicted continuation claim is FAILED — decisively, not marginally.** The mean trade return is negative
and the p-value is effectively zero at this enormous sample size. Per the pre-registration, the validation
block was correctly not touched (Gate 1 already failed on sign and significance both).

## 2. This is a genuine, high-confidence finding — just the opposite of what was predicted

Unlike SSS (essentially exact zero, n=3,349) or TTT/UUU (weak, non-significant), **this result is not
uninformative — it is a highly significant finding in the reverse direction**: three consecutive same-direction
1-minute bars, at n=25,218, predict a small but statistically overwhelming **reversal**, not continuation. This
is mechanistically plausible on its own terms (a brief run of same-direction bars could reflect a temporary
order-flow imbalance that liquidity providers/market-makers fade, rather than a genuine trend forming) — but
**per RESEARCH_RULES.md 0.7's explicit discipline against re-specifying a hypothesis with the opposite sign after
seeing the result**, this trial's own decision rule is exactly as pre-registered (predicted positive), and it
is NOT SUPPORTED under that rule. The reversed sign is disclosed here as a real, notable finding — it does
**not** retroactively become a SUPPORTED claim about reversion.

## 3. Why the reversal cannot currently be cleanly re-tested — an honest, disclosed limitation, not a workaround

A proper test of "3-consecutive-bar streaks predict REVERSION" would need its own fresh pre-registration and
its own genuinely un-peeked-at data. **This project's entire available MNQ OHLCV corpus has already been
examined by this exact underlying construction**: the dev block (2020-2023) is the very data that revealed the
reversed sign; the validation block (2024) and the one-shot holdout (2025, already permanently spent on
Monday-RTH) are the only other slices, and re-using either for a "does it reverse" test would not be a genuine
blind test — the direction to test would be chosen *because* the dev-block sign is already known, which is
precisely the after-the-fact bias RESEARCH_RULES.md 0.7 exists to prevent. **Checked directly, not assumed**: this
project's OHLCV corpus (`load_continuous_front_month`) does not extend past 2025-12 — the MBO corpus's own 2026
(Jan-May) data has no corresponding general OHLCV feed available to this project, so it cannot substitute as
fresh price data for this specific purpose. **This is a genuine, disclosed research-capacity limitation**, not
a choice: a reversal-direction version of this hypothesis cannot currently be validly tested on any data this
project owns. It is recorded here as a strong, well-motivated candidate for a future session, contingent on new
MNQ OHLCV data becoming available (e.g., 2026 data, once/if acquired).

## 4. Disposition

Closed, NOT SUPPORTED per its own frozen (continuation) rule. The reversed-sign finding is disclosed, not
acted on. Not eligible to be silently reinterpreted as a validated reversion strategy.

## 5. Variant budget

MNQ trial, spending 1 of 7 remaining. **MNQ track: 99 of 105 used, 6 remaining.**
