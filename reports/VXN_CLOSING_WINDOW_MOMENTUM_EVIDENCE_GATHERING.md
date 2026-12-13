# Evidence-Gathering: VXN-Conditioned Closing-Window Momentum — Overlap-Bug Caught Before Trusting a Striking Result

**Not a pre-registered hypothesis test. No variant-budget cost.** A disclosed, self-caught methodological
error, recorded per this project's own established transparency culture (matching the standing lesson: verify
new analytical code via a known null/boundary case before trusting it).

## 1. Motivation

AAAAAAA and BBBBBBB (VXN → opening/closing 30-minute RTH range magnitude, both ★ SUPPORTED ★) define the
opening (09:30-10:00 ET) and closing (15:30-16:00 ET) 30-minute windows as natural, already-validated
scalp-scale reference points. Checked whether a directional breakout FROM those specific windows — the first
few minutes of the closing window predicting the remainder of the window — shows a tradeable continuation,
conditioned on VXN's own predicted-large-range regime.

## 2. The construction bug, caught before trusting the result

**Initial (buggy) construction**: `early_move` = price at 15:35 minus price at 15:30; `final_move` = RTH close
minus price at 15:30. This produced a strikingly strong-looking result: unconditioned r=+0.3836, p=0.0000
(n=997); a "tradeable" rule (enter in the direction of `early_move`, exit at close) showed mean=+11.07pt,
p=0.0000 — far too strong to be plausible on its face.

**Root cause, identified before escalating**: `final_move` is not independent of `early_move` — both are
measured from the SAME starting reference point (the 15:30 price), so `early_move` is mechanically a subset
of `final_move`'s own measured period. A day where price simply drifted flat after 15:35 would still show
`final_move` ≈ `early_move` by construction, producing a large positive correlation with zero genuine
predictive content — a classic overlapping-window measurement artifact, not a real signal.

## 3. Corrected construction and result

**Fix**: `remaining_move` = RTH close minus price at 15:35 (i.e., the genuinely NON-OVERLAPPING period from
where the predictor window ends). This is also the honest tradeable target, since a real position could only
be entered at 15:35, after observing `early_move`.

**Corrected result**: unconditioned r=+0.0485, p=0.1261 (n=997) — a clean, essentially uninformative null.
Conditioned on VXN's own top tercile (large predicted closing range): r=+0.0216, p=0.6944 — also null. The
"tradeable" version (enter at 15:35 in the direction of `early_move`, exit at close): mean=-0.0050pt, p=0.9971
unconditioned; mean=-0.1145pt, p=0.9730 on the top-VXN-tercile subset — both essentially exactly zero.

## 4. Disposition

**No genuine signal exists here.** The initial striking result was entirely a measurement artifact, not a
real predictive relationship — correctly caught and corrected before being escalated to a pre-registration or
formal trial, per this project's own standing "verify before trusting" discipline. Not pursued further.

## 5. What is preserved for future use

A general, reusable lesson: when constructing a "does the early part of a window predict the rest of it"
test, the target must explicitly EXCLUDE the predictor's own measurement period — measuring from where the
predictor window ENDS, never from where it started — to avoid this exact overlap artifact. No variant-budget
cost; **MNQ variant budget unaffected by this entry.**
