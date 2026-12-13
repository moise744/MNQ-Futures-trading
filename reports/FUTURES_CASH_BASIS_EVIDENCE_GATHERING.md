# Evidence-Gathering: Futures-Cash Basis Mean Reversion — Real Data Bug Caught, Then a Clean Null

**Not a pre-registered hypothesis test.** A real, documented academic finding (the futures-cash basis
negatively predicts subsequent futures returns, stock-index-futures mean-reversion literature) genuinely
distinct from the already-tested calendar spread (between two futures contract months, not between futures and
the underlying cash index). Includes an important data-construction catch worth documenting clearly.

## 1. The catch: `load_continuous_front_month`'s roll_adjust default

First-pass basis (MNQ close minus NDX spot close) came back with an implausible mean of **861 points** — far
too large for a cost-of-carry basis on a Nasdaq-100 futures contract (which should be tens, not hundreds, of
points). Investigated rather than accepted: `engine.corpus.load_continuous_front_month` defaults to
`roll_adjust=True` (back-adjusted), which deliberately shifts historical absolute price levels to preserve
return continuity across contract rolls — exactly the pitfall the function's own docstring warns against for
absolute-level comparisons against an independently-sourced series ("do not compare raw price levels... never
on absolute price levels compared *across* separately-loaded windows"; the same principle applies just as
directly to comparing against any external series, not only another call to the same function). **Corrected**
with `roll_adjust=False` (the true, actually-traded price at each point in time): mean basis dropped to a
plausible **28.06 points** (std 68.59).

## 2. Corrected result: clean null

**Check 1**: nothing significant at any horizon — 1d p=0.402, 5d p=0.800, 20d p=0.712.

**Check 2 (extreme deviations, top/bottom decile — should show the strongest reversion if real)**: neither
significant — high-deviation p=0.578, low-deviation p=0.306.

**Check 3 (regime breakdown)**: inconsistent sign across years, none individually significant.

## 3. Disposition

**Closed at the Discovery stage.** No variant-budget cost. The roll_adjust catch is the reusable lesson here —
**any future candidate comparing MNQ's absolute price level against an external, independently-sourced series
must explicitly pass `roll_adjust=False`**, since the default is tuned for return-based work, not level
comparisons. New reusable data asset preserved (`data/ndx_spot/`, `scripts/build_ndx_spot_dataset.py`).
