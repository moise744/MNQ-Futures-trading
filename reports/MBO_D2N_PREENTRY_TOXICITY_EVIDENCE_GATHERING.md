# D2N Pre-Entry Order-Flow Toxicity — Does Real MBO Flow Discriminate Winners from Losers?

**Status: NULL, both questions.** Real, aggressor-signed MBO order flow in the 30 minutes immediately before D2N's own entry (09:30–09:59 ET, ahead of the ~10:00 entry) does not meaningfully discriminate D2N's own eventual winning trades from losing ones — neither the *magnitude* of pre-entry order-flow imbalance (a VPIN-style toxicity measure) nor its *direction* (net buying vs. net selling) shows a real split. D2N's own entry/exit rule is entirely unmodified; this is overlay diagnostics only.

Script: `scripts/mbo_d2n_preentry_toxicity_evidence_gathering.py`. Data: `reports/_mbo_cache/d2n_preentry_toxicity.csv` (n=36 of 36 D2N signals, both periods, no missing data).

## 1. What this tests

D2N (`reports/MBO_D2N_2026_OOS_TEST.md`, PROMISING/EXPLORATORY, robustness-swept clean per `reports/MBO_D2N_ROBUSTNESS_SWEEP.md`) is a pure OHLC/close-location rule — never combined with real order-flow information before. This measures, on every one of D2N's own 36 real signal events (both MBO-covered periods): `toxicity = |net aggressor-signed flow| / total traded volume` in the 30 minutes before entry (a magnitude measure of how one-sided pre-entry flow was, direction-agnostic), and the signed net flow itself (buy- vs. sell-leaning), then tests each against D2N's own real outcome.

**Pre-registered, both directions stated with equal seriousness**: HIGH toxicity could mean genuine informed flow working against D2N's own reversal bet (worse outcomes), or climactic/exhausting flow favoring the reversal (better outcomes).

## 2. Results

**Q1 — toxicity magnitude**: LOW tercile (n=12) mean +9.6pt, win 50%, p=0.919. HIGH tercile (n=12) mean +68.1pt, win 58%, p=0.746. Neither clears significance; block-bootstrap correlation across all 36: r=−0.053, p=0.825 — essentially zero.

**Q2 — signed direction**: NET BUYING pre-entry (n=17) mean +86.6pt, win 59%, p=0.066 (a near-miss, not significant). NET SELLING pre-entry (n=19) mean +52.9pt, win 68%, p=0.283 (not significant). Critically, **both subgroups are positive** — this is not a discrimination (a winning bucket vs. a losing one), it's D2N's own already-known overall positive edge showing up in both flow-direction conditions, with a mild, non-significant tilt toward net-buying mornings being somewhat stronger.

## 3. Interpretation

D2N's own edge appears fairly uniform across the order-flow conditions tested here — consistent with a pattern already seen repeatedly elsewhere in this project (e.g. `MNQ_CAA1`'s own five independent, all-failed conditioning attempts): a real base edge doesn't automatically concentrate in an identifiable sub-regime just because a plausible-sounding conditioning variable is tried. This is the third instance within this specific MBO track alone (after Hypothesis Family #1 and the VAL-depth overlay) where real order-flow information failed to add discriminating power over what the OHLC-only construction already captures.

## 4. Classification

**NULL**, both Q1 and Q2 — no meaningful discrimination found. Does not alter D2N's own classification (PROMISING/EXPLORATORY, unconditioned), which stands entirely on its own already-established evidence.

## 5. Limitations, disclosed

- n=36 total — the same small population every test in this track shares; a genuine, honest absence of effect at this sample size is the best read, not a definitive proof of no relationship at any sample size.
- Only the 30-minute pre-entry window was tested; a different window (e.g. the first 5 minutes only, or the prior session's own close) was not swept, to avoid a post-hoc search for a window that happens to show something (Part I §12).
