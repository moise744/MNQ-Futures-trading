# Evidence-Gathering: Double-Top/Bottom (Three-Touch Fade) — A Self-Caught Lookahead Bug, Then a Clean Null

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `reports/
PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` (video_transcripts/, video 20 addendum): a level tested exactly twice (a
"double" top/bottom), then a third test fails — fade it. Precise, explicit validity criteria for the first two
touches: (a) ≥10 points retrace away from the first extreme before the second approach, (b) ≥30 minutes
between the first and second touch.

## A real lookahead bug, caught before trusting the result

**First construction attempt** used the same centered-window swing-point detector (a bar's high/low must be
the unique extreme within a ±3-bar window, needing 3 FUTURE bars to confirm) for all three touches, including
touch 3 — the actual entry trigger. **Result looked suspiciously strong**: n=5,390, mean=+5.94pt, p=0.0000,
win rate 69.6%, consistent across both directions and all 4 years independently at p=0.0000 — the cleanest,
strongest result this entire session's free-screening work has produced. **This strength was itself the red
flag** (matching this project's own repeated "verify before trusting an unusually clean number" discipline).
Diagnosed directly: requiring the ENTRY bar to be a confirmed swing extreme means every recorded trade already
provably held for 3 bars before being logged as a signal at all — a real, mechanical lookahead bias, not a
genuine edge. **Fixed**: touches 1 and 2 legitimately keep the swing-point definition (they are historical
reference levels, already fully resolved by the time touch 3 can occur, ≥30 minutes later — no leakage into
the actual decision). Touch 3 itself is now detected purely causally — the first bar whose high/low simply
reaches the established level, with no future-bar confirmation requirement.

## Corrected result

`scripts/double_top_bottom_evidence_gathering.py`. Dev block 2020-2023, genuinely sequential, within-day
patterns: n=10,302 trades, mean=**-0.1830pt** (not significant, p=0.205), win rate 48.8% — essentially a coin
flip. Both kinds weak (high fade -0.40pt/48.0%, low fade +0.03pt/49.6%). Year-by-year unstable: 2020 and 2022
lean negative and individually significant (p=0.025, p=0.019), 2021 and 2023 flat/slightly positive, not
significant — no coherent pattern.

## Disposition

A clean, decisive-enough null once corrected — not escalated. Closes this candidate from the video_transcripts
corpus. **The bug itself is the more valuable output of this specific check**: any future swing-point/pattern-
based construction on this project must define its own ENTRY trigger causally, reusing a centered-window
extremum detector only for historical reference points already resolved before the decision moment — recorded
here as a standing lesson alongside the already-documented overlapping-window family (MNQ Hypothesis JJJ,
XAU/USD H47, the VXN-closing-window and GGGGGGG-multiday checks earlier this session). **MNQ variant budget
unaffected: 190 of 205 used, 15 remaining.**
