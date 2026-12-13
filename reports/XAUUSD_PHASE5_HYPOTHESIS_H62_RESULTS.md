# XAU/USD Phase 5 — Hypothesis H62 Results: S&P 500 Sell-Off (Forward-Lagged) — NOT SUPPORTED, Wrong-Signed and Weak

**Decision: NOT SUPPORTED — Gate 1 (development) FAILS, wrong-signed and weak.** Executed exactly as
pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H62_PREREGISTRATION.md`; nothing was adjusted after
seeing the result. The self-test passed cleanly on the first run — no implementation bug this trial (the
S&P 500 downloader's own boundary check did catch and require one pre-result fix, disclosed below, before any
correlation was computed).

## One disclosed pre-result data-check fix (RESEARCH_RULES.md 0.7)

The downloader's first boundary-case check compared the fetched series' own global minimum against the
expected 2009 financial-crisis-trough range — this failed (global min ≈$62), because the full fetched history
extends back to 1970, when the S&P 500 traded far lower than its 2009 crisis-era levels. This was a flaw in
the check's own design, not in the fetched data — fixed by restricting the boundary check to a 2009-H1 date
window specifically, which then correctly found the expected ~$676 trough. No result had been computed before
this fix; a legitimate pre-result correction per RESEARCH_RULES.md 0.7.

## Result

**Gate 1 (dev, 2003-05-05 → 2018-12-31, n=3,942 daily pairs — the largest sample of any hypothesis this track
has tested)**: r=+0.0268, p=0.3310, CI=[−0.0278, +0.0792]. **FAIL** — wrong-signed (the predicted, mechanism-
motivated sign was negative — an S&P sell-off predicting a subsequent gold gain) and, on this well-powered
sample, decisively weak rather than merely underpowered. Per the frozen pre-registration, Gate 1's failure
means the validation block is correctly NOT touched — it remains genuinely blind for any future use.

**Overall: NOT SUPPORTED.**

## Interpretation

A one-day-forward-lagged flight-to-safety reallocation from a broad equity sell-off into gold does not appear
in this track's own data — a clean, well-powered null, not a near-miss. This is a genuinely different, more
decisive outcome than H16's own contemporaneous VIX-based test (which itself was also NOT SUPPORTED, per this
project's own memory records, though for a different reason — VIX changes showed a wrong-signed same-day
relationship). Together, the two results suggest gold's own relationship to broad equity-market stress on this
track's own data is, at minimum, not well-captured by either a same-day options-implied-volatility proxy or a
one-day-forward realized-equity-return proxy — a coherent, disclosed, negative picture across two genuinely
distinct constructions of the same broad "flight to safety" mechanism family, rather than two unrelated
failures.

## What does not change

No other hypothesis's own disposition is affected (H16's own frozen disposition, whatever it already was, is
unaffected). The track's own reserved holdout (2023-01-01 → 2026-08-07) remains untouched.

## XAU/USD variant budget

Logged as trial `H62_sp500_selloff_forward_gold_xauusd` (trial_id 64) in
`reports/xauusd_variant_budget_log.jsonl`. **XAU/USD variant budget: 64 of 65 used, 1 remaining — the final
trial under the current ceiling.**
