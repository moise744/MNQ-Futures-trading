# Evidence-Gathering: MBO Order-Flow Imbalance — First MBO-Based Candidate This Session, Real Side-Mapping Bug Caught, Clean Well-Powered Null on the Predictive Claim

**Not a pre-registered hypothesis test.** The first candidate this session using MBO (market-by-order) data
rather than OHLCV — every one of the prior 53 candidates used only the OHLCV corpus. **Two passes**: an
initial tractable every-5th-trading-day sample (~63 days) to verify the extraction and side-mapping cheaply,
then a full consecutive-day run (312 of 314 available 2020 days) once the infrastructure was verified,
giving genuine next-trading-day frequency and much stronger statistical power.

## 1. The claim and construction

Mechanism (0.6): buy-aggressor volume (trades lifting the ask) minus sell-aggressor volume (trades hitting
the bid), normalized — the literature-standard order-flow-imbalance measure (Kyle 1985's own framework,
already used elsewhere in this project's MBO stack for Q23/lambda work). A day with strongly imbalanced
aggressive buying should reflect genuine directional information, predicting continuation. Named loser:
participants not monitoring a session's own order-flow composition.

**Extraction approach**: a lightweight, direct TRADE-record scan preserving the `side` field, bypassing the
heavier full canonical-event/book-reconstruction pipeline (unnecessary for a simple volume tally) — mirrors
`extract_trade_tape`'s own pattern, reusing `compute_trade_volume_by_instrument` and the existing outright-vs-
spread front-month selection already established in `test_lambda_realtime_lag.py`.

## 2. A real methodology catch: the side-mapping was backwards on the first pass

The first boundary check only confirmed trades were extracted and OFI fell in the valid [−1, 1] range — it did
**not** verify the semantic direction of the side mapping. The first pass's same-day premise check (does
buy-dominant OFI correlate with the same day's own return — should be strongly positive almost by construction
at daily granularity) came back **strongly, cleanly wrong-signed**: r=−0.326, p=0.0000. This was the tell:
Databento's `side` field on a Trade record is the resting order's side, and the first pass had the buy/sell
assignment inverted. Corrected (swapped which side counts as buy vs. sell volume) and **re-verified
empirically**: the corrected mapping produces the theoretically sensible r=+0.326, p=0.0000 same-day
relationship — confirming the fix, not just asserting it. This is exactly the "verify via boundary case"
discipline this project has needed repeatedly; the difference here is the first boundary check wasn't strong
enough (checked structure, not semantics), and a second, sharper check (the premise/sanity correlation)
caught what the first one missed.

## 3. Results — first pass (weekly-sampled, ~63 days, tractability check)

**Check 2 (OFI predicting forward return)**: r=+0.127, p=0.369, CI=[−0.13, +0.44] — null, but with an honest
caveat: sampling every 5th trading day made "forward" mean roughly a week ahead, not the next trading day —
a coarser test than ideal, and a modest sample (n=62).

## 4. Results — second pass (full consecutive-day run, 312 of 314 available 2020 days)

Once the extraction and corrected side-mapping were verified cheaply in the first pass, ran the full
available 2020 MBO corpus consecutively — genuine next-trading-day frequency, far more statistical power.
Two days (2020-04-10 Good Friday, 2020-12-25 Christmas) errored on an empty dominant-instrument lookup
(thin/closed holiday sessions) — an expected, minor edge case, not investigated further.

**Premise check holds at full scale**: same-day OFI vs. same-day return, r=+0.328, p=0.0000, n=311 —
essentially identical to the smaller sample, confirming the corrected mapping and extraction are sound across
the whole year, not an artifact of the smaller check.

**Predictive claim, now well-powered**: r=**+0.0481**, p=**0.354**, CI=[−0.050, +0.153], n=311. A clean,
tight, decisive null — the CI is now narrow enough to rule out anything but a very small effect, not just
"maybe underpowered." This properly resolves the first pass's own honest caveat.

## 5. Results — accumulated (multi-day) order-flow imbalance

A genuinely distinct construction from Check 2 (single most-recent day only): does *sustained* imbalance
(5-day rolling sum of daily OFI, lagged) carry more signal than one noisy day — the standard framing in the
order-flow literature.

**Check 3 (accumulated OFI vs. forward return)**: r=−0.0055, p=0.884, CI=[−0.141, +0.121], n=306 — clean
null, even weaker than the single-day version.

**Check 4 (extreme accumulated-OFI subset, top decile)**: n=31, mean=−29.35pt vs. baseline +13.20pt, p=0.396
— not significant, no artifact requiring further scrutiny (unlike several OHLCV-based extreme-subset "hits"
this session, nothing here even reaches a level worth chasing down).

## 6. Disposition

**Closed, comprehensively. Neither single-day nor accumulated multi-day order-flow imbalance predicts
forward MNQ returns on the full 2020 MBO corpus** — two genuinely distinct, well-powered constructions, both
clean nulls. The real lasting deliverable is verified, reusable MBO order-flow-imbalance extraction
infrastructure (`mbo_order_flow_imbalance_evidence_gathering.py`), now available for future variants (e.g.,
OFI computed only in specific session windows, or paired with a regime filter) without needing to re-derive
or re-verify the side-mapping semantics from scratch. This is a genuinely fresh data dimension for this
project — every other candidate this session was OHLCV-only. No variant-budget cost (MBO 2020 remains
discovery/falsification-only per RESEARCH_RULES.md §0.8, never calibration).
