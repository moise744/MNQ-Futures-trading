# Evidence-Gathering: Nasdaq-100 Cap-Weighted vs. Equal-Weight Breadth — Clean Null

**Not a pre-registered hypothesis test.** A genuinely new candidate (confirmed via grep, distinct from every
prior cross-asset signal — this compares two weightings of the *same* underlying universe, not an external
market) — market breadth/concentration, using QQQE (equal-weight Nasdaq-100) against MNQ's own cap-weighted
return.

## Results

**Premise/data-integrity check**: QQQE correlates very strongly with MNQ's same-day return (r=+0.889,
p<0.0001) — confirms both track the same underlying basket, as expected.

**Check 1 (single-day breadth spread → forward return)**: nothing significant — 1d p=0.055 (borderline, but
this horizon is close enough to same-day that it isn't a clean forward test), 5d/20d/60d all null.

**Check 2 (5-day accumulated breadth spread)**: the familiar sandwich pattern — 5d p=0.017 (marginal) isolated
between null 1d (p=0.173), 20d (p=0.182), and 60d (p=0.575).

**Check 3 (extreme-narrow-days subset)**: mean 20d forward return elevated (+291 vs. baseline +133) but not
significant, p=0.135.

**Check 4 (year breakdown)**: sign flips — 2020/2021 negative, 2022/2023 positive, only 2023 individually
notable (p=0.034).

## Disposition

**Closed at the Discovery stage.** No variant-budget cost. Same instability signature as nearly every other
candidate tested this session, despite being a structurally different construction (internal index-weighting
comparison, not an external cross-asset signal). New reusable data asset preserved (`data/qqqe/`,
`scripts/build_qqqe_dataset.py`).
