# XAU/USD Phase 5 — Hypothesis H51 Results: Gold's Own Realized Range Predicts Its Own Forward Range

**Decision: ★ SUPPORTED ★** — both gates pass decisively, at this track's own largest development-block
sample size to date (n=4,902, the full established dev block, no data-availability restriction unlike H50).
Self-test passed cleanly on the first run — no bug. Executed exactly as pre-registered in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H51_PREREGISTRATION.md`; nothing was adjusted after seeing either result.

## Result

**Gate 1 (dev, 2003-05-05 → 2018-12-31, n=4,902 consecutive trading-day pairs)**: r=+0.4184, p=0.0000,
CI=[+0.3520, +0.4731]. **PASS.**

**Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind, n=1,251)**: r=+0.3443, p=0.0000,
CI=[+0.1988, +0.4509]. **PASS.**

**Overall: ★ SUPPORTED ★.** Both gates clear α=0.05 decisively. **Disclosed honestly, not glossed over**:
unlike H50's own validation-stronger-than-dev pattern, this relationship attenuates somewhat from dev to
validation (r=+0.42 → +0.34) — a real, if genuinely moderate, weakening rather than a stable-or-strengthening
signature. Still comfortably significant and well-powered in both blocks (n=1,251 in validation alone).

## What the finding is

Volatility clustering — the classic, textbook ARCH/GARCH-literature stylized fact — is genuinely, decisively
present in XAU/USD's own daily realized range: a wide-range trading day is followed, on average, by another
wide-range day; a narrow-range day by another narrow one. This is the "own history" half of the pattern that,
on the MNQ track, combined with VIX (Hypothesis AAAAA → BBBBB) to produce one of that track's strongest joint
models. Genuinely novel for this track (confirmed via §1 of the pre-registration): no prior XAU/USD hypothesis
tested range/volatility persistence in gold's own price history.

## Relationship to H50 — genuinely incremental, or redundant? Not yet established

H50 (GVZ level → forward range) and H51 (gold's own trailing range → forward range) are both now individually
SUPPORTED. Whether they carry independent information, or whether one substantially subsumes the other (e.g.,
GVZ's own pricing may already reflect recent realized volatility, making the two correlated with each other as
predictors, not merely with the shared target) is an open, distinct, not-yet-answered question — exactly the
same open question the MNQ track's own AAAAA/XXXX pair faced before BBBBB's own joint-regression check
resolved it. **Not assumed here in either direction** — a dedicated joint-model hypothesis is the appropriate
next step (RESEARCH_RULES.md 0.19), not performed in this same trial.

## What does not change

No prior hypothesis's own disposition is affected — H50's own frozen SUPPORTED disposition is unaffected;
this is a new, additive finding, not a re-test (RESEARCH_RULES.md 0.7/0.22). The track's own reserved holdout
(2023-01-01 → 2026-08-07) remains untouched.

## XAU/USD variant budget

Logged as trial `H51_own_range_persistence_xauusd` (trial_id 53) in `reports/xauusd_variant_budget_log.jsonl`.
**XAU/USD variant budget: 52 of 65 used, 13 remaining.**
