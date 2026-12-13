# Phase 5 Results — Hypothesis AAAAAAA (VXN level → next day's opening 30-minute RANGE)

**Disposition: ★ SUPPORTED ★ — decisively, with a validation-block point estimate essentially identical to
development.** All three gates pass cleanly. This is a genuinely new, validated MNQ finding using a data
source (CBOE Nasdaq-100 Volatility Index, VXN) never before used on this track.

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev correlation) | r, p, n | +0.4739, p<0.000001, n=1005 | r>0, p<0.05 | **PASS** |
| 2 (dev materiality, top tercile VXN) | mean opening range, p, n | 127.24pt, p<0.000001, n=335 | ≥2.0pt AND p<0.05 | **PASS** |
| 3 (validation 2024, blind) | r, p, n | +0.4748, p<0.000001, n=251 | r>0, p<0.05 | **PASS** |

**Overall: ★ SUPPORTED ★.**

## Interpretation — an exceptionally stable, well-validated relationship

**The validation-block correlation (+0.4748) is essentially identical to the development-block correlation
(+0.4739)** — a difference of 0.0009, the tightest dev-to-validation gap this project has produced for any
volatility-forecasting construction, including the already-celebrated Hypothesis XXXX (VIX vs. full RTH range,
dev r=+0.409 → validation r=+0.420) and Hypothesis RRRRRR (GEX, this session's other strong magnitude
finding). This is the clean, reassuring signature of a genuine, regime-general relationship, not a dev-block
artifact.

**Year-by-year context (disclosed from the pre-registration's own Discovery-phase check)**: all four
development years (2020-2023) are independently significant (p=0.0000 throughout) and correctly signed, with
a mild, gradual decay in raw magnitude (2020 r=+0.62 → 2023 r=+0.28) that the essentially-unchanged pooled
validation figure (+0.4748) suggests did not continue into 2024 — the relationship appears to have stabilized
rather than continuing to weaken.

**Mechanism, and why this specific target matters**: VXN reflects the market's own priced NDX-specific
volatility expectation, known the prior evening. The opening 30 minutes of an RTH session is where the largest
share of a day's own price discovery concentrates — this finding shows that an independently-sourced,
forward-looking options-market measure can predict that specific window's own magnitude with real precision.
**Explicitly scoped per RESEARCH_RULES.md 0.2: a raw EDGE-layer magnitude finding, not a trading signal** — it says
nothing about direction, only that the opening window's own range will be large or small. Unlike Hypothesis
XXXX's own full-day target, this specific target (a 30-minute window) is directly and immediately useful for
sizing a genuinely scalp-shaped position or stop at the exact point in the session a scalp trade would be
taken — a natural complement to this project's own ongoing search for execution-native mechanisms (RESEARCH_RULES.md
§0.25).

## A disclosed, related, currently-unconfirmable Discovery finding

A closely related construction — VXN's own level predicting the FULL next-day RTH range (mirroring Hypothesis
XXXX's own exact target) — was also found to correlate strongly (dev r=+0.4646, validation r=+0.4625) during
the same Discovery pass that motivated this hypothesis, but because both blocks were examined together for
that specific construction, it cannot be formally, blindly tested on this data and is recorded separately as
an honest, unconfirmable finding (`VXN_FULLRANGE_DISCOVERY_UNCONFIRMABLE_DISCLOSURE.md`) — not logged as a
trial, not claimed as validated. This hypothesis (the opening-30-minute-range target) was deliberately checked
ONLY on the development block before this document was written, keeping Gate 3 genuinely blind — the two
findings should not be conflated.

## Natural next steps, not pursued in this trial

Per RESEARCH_RULES.md 0.7/0.20, no threshold or window is adjusted in response to this strong result. Legitimate,
distinct future candidates: a joint model combining VXN with the already-SUPPORTED Hypothesis SSSSS (opening
range predicts rest-of-day range) to test whether VXN adds incremental same-day-forecasting value; a
cross-instrument replication on already-owned XAU/USD data; and — directly connecting to this session's own
ongoing scalp-translation search (RESEARCH_RULES.md §0.25) — using this validated opening-window magnitude forecast to
size or filter an entry specifically within that same 30-minute window, a genuinely different application from
every full-day magnitude forecast already explored this session.

## MNQ variant budget

Logged as trial `AAAAAAA_vxn_opening_range_mnq` in `reports/variant_budget_log.jsonl`. **MNQ variant budget:
182 of 185 used, 3 remaining.**
