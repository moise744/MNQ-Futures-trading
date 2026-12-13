# Evidence-Gathering: Large-vs-Small Trade-Size-Split Order-Flow Imbalance — Both Clean Nulls, Completes the MBO Order-Flow Arc

**Not a pre-registered hypothesis test.** A genuinely distinct, contested claim from the undifferentiated
full-day OFI already tested (`MBO_ORDER_FLOW_IMBALANCE_EVIDENCE_GATHERING.md`): does splitting order flow by
trade size reveal signal the undifferentiated version misses?

## 1. The claim — tested honestly for both directions

Real literature is genuinely split on this: large trades could reflect informed institutional conviction, or
— per the "stealth trading" literature (Barclay & Warner 1993) — informed traders often deliberately break
large orders into small/medium pieces specifically to avoid detection, in which case small/medium trades
would carry the more informative signal. Threshold: 5+ contracts = "large" (a round, non-fitted split given
MNQ's heavily 1-2-lot-skewed trade-size distribution). Full 2020 MBO corpus, 312 of 314 days (same two
expected holiday-session errors as every other MBO candidate this session).

## 2. Results

**Check 1 (large-trade-only OFI → forward return)**: r=+0.0238, p=0.736, CI=[−0.095, +0.146], n=311 — clean
null.

**Check 2 (small/medium-trade-only OFI → forward return, the "stealth trading" alternative)**: r=+0.0637,
p=0.226, CI=[−0.034, +0.172], n=311 — also clean null, though nominally closer to significance than the
large-trade version (still nowhere near it).

**Check 3 (do the two categories even diverge — a sanity check on whether the split itself is meaningful)**:
76.8% same-sign daily agreement, correlation +0.598 — genuinely distinct (not identical, so the split carries
real information about *something*), but only moderately correlated, confirming this wasn't a redundant
re-test of the same underlying signal twice.

## 3. Disposition — completes the MBO order-flow-imbalance research arc

**Closed. Neither trade-size category predicts forward returns.** This completes **four genuinely distinct
order-flow-imbalance constructions** tested this session: full-day single-day, full-day accumulated 5-day,
first-hour session-windowed, and now large-vs-small trade-size-split — all well-powered (n≈259–311), all
clean nulls. Raw order-flow imbalance, in every reasonable form this session tested, does not predict MNQ
forward returns on the available 2020 MBO corpus. The verified extraction infrastructure remains available
for future work of a genuinely different character (e.g., pairing OFI with a price-level or regime
context, rather than another slicing of the same underlying signal). No variant-budget cost.
