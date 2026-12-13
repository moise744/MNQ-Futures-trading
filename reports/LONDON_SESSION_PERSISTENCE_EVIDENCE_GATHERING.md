# Evidence-Gathering: London-Session Directional Persistence — Clean Null, Not Escalated

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `reports/
PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` (video 90, Scotty): "the thing about Europe is that it always opens in a
consolidation and then typically once it chooses a direction, it stays in that direction, very much unlike
New York." Genuinely distinct from every candidate tested this project so far — MNQ's own OVERNIGHT (Globex)
London-session window, never previously isolated as its own session (all prior work has been RTH-focused or
treated the whole overnight period as one undifferentiated block for magnitude forecasting).

## Construction and result

`scripts/london_session_persistence_evidence_gathering.py`. Trigger = 03:00-03:05 ET (a common retail
convention for the London session's own start); target = 03:05-08:00 ET (the London morning, before US
pre-market activity typically ramps up). Boundary-checked first (a real day's own overnight window confirmed
to have continuous, non-zero-volume 1-minute coverage). Dev block 2020-2023, n=1031 calendar days.

**Result**: unconditioned r=+0.0151, p=0.6281 — essentially zero. Aligned mean +1.54pt, p=0.436, win rate
50.1% (a coin flip). Year-by-year mixed signs, none individually significant (closest: 2023, p=0.13).

## Disposition

A clean, well-powered null. The source's own account was anecdotal with no stated win rate to begin with — this
does not disprove that a differently-constructed version of London-session persistence could exist (a
different trigger window, a genuine consolidation-detection rather than a fixed 5-minute clock trigger), but
this specific, reasonably-motivated first construction shows nothing. Not escalated. **MNQ variant budget
unaffected: 190 of 205 used, 15 remaining.**
