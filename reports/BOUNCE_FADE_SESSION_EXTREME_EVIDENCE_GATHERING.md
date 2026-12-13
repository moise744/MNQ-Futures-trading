# Evidence-Gathering: "Bounce" Fade-at-Session-Extreme (Linda Raschke Attribution) — Weak, Wrong-Signed Null

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `reports/
FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` (Kathy Lien / Boris Schlossberg corpus, RESEARCH_RULES.md
§0.25-authorized): the "Bounce" system's Fade-mode entry criterion — never fade a reversal until price is at
the session's own dynamically-updating absolute high or low — attributed directly to Linda Raschke (a named,
independently-identifiable Market Wizard), via an auction-theory account (mispricing concentrates at
extremes). The full dual Flow/Fade session-timed mode-switch (built for FX's own 24-hour cycle) was
deliberately not ported wholesale — MNQ has no directly comparable session-boundary structure within this
project's own RTH-focused convention — only the more precisely-attributed Fade-mode entry criterion was
tested on its own. Genuinely distinct from every already-closed extreme/reversal construction (Bollinger-band
family, Hypothesis DDDD's own rolling 20-minute window) — this uses the session's own RUNNING, TO-DATE high/
low, not a statistical band or a fixed rolling window.

## Construction and result

`scripts/bounce_fade_session_extreme_evidence_gathering.py`, self-tested. Every new session-to-date high/low
(causal, updated bar by bar) triggers a fade in the opposite direction; the source's own explicit 20pt/20pt
(1:1) stop/target. Dev block 2020-2023, genuinely sequential: n=9,039 trades, mean=**-0.3712pt** (a genuine
near-miss on significance, p=0.0749, but **WRONG-signed** relative to the fade prediction — the construction
loses money, not makes it), win rate 48.9% (essentially a coin flip, consistent with the 1:1 R:R). Both
directions negative; the short side (fading new highs, -0.72pt) notably worse than the long side (fading new
lows, -0.03pt) — plausibly reflecting MNQ's own structural long-term upward drift making "fade the new high"
specifically disadvantaged. Year-by-year consistent (all four years negative, 2022 closest to individually
significant at p=0.054).

## Disposition

Not escalated — a weak, wrong-signed near-null, not a promising lead. The construction as literally specified
(fade EVERY new session-to-date extreme) fires very frequently, especially early in the session before a real
range has formed — plausibly diluting whatever genuine "fade only at a truly extended extreme" signal the
source's own auction-theory framing intends; a more selective version (e.g., requiring the new extreme to be a
minimum distance beyond the prior one) is a legitimate, distinct future candidate, not adopted here. Closes
this specific construction from the Kathy Lien corpus. **MNQ variant budget unaffected: 190 of 205 used, 15
remaining.**
