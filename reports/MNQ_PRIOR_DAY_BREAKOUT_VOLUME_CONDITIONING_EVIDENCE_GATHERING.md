# MNQ Prior-Day Breakout: Volume Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.194)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

The MNQ analogue of the XAU/USD prior-day-breakout spread-conditioning screen (v22.192-193, MARGINAL for the wide-spread subgroup): does MNQ's own prior-day-level breakout (Phase A screen 5, v19.5, NULL) behave differently when accompanied by elevated volume vs. ordinary volume? MNQ has no real spread data, but its own genuinely exchange-reported volume is the natural analogous "conviction" proxy.

**Mechanism, named loser, both tested equally**: HIGH-VOLUME/GENUINE-MOVE (mirroring the XAU/USD wide-spread account) vs. LOW-VOLUME/THIN-BREAKOUT.

## 2. Construction

`scripts/mnq_prior_day_breakout_volume_conditioning_evidence_gathering.py`. Reuses the identical v19.5 breakout definition verbatim. Breakout events split into within-block volume-ratio terciles (breakout bar's own volume vs. a trailing 20-day average).

## 3. Result

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | High volume | 189 | −0.000355 (p=0.308) | −0.000367 (p=0.483) | −0.000414 (p=0.306) |
| Development | Low volume | 189 | +0.000051 (p=0.991) | −0.000369 (p=0.966) | −0.000376 (p=0.839) |
| Validation | High volume | 188 | −0.000004 (p=0.797) | −0.000000 (p=0.625) | +0.000108 (p=0.572) |
| Validation | Low volume | 188 | +0.000099 (p=0.0287, SIG) | +0.000123 (p=0.128) | +0.000072 (p=0.249) |

No sign consistency in either group across cells — genuinely noisy, unlike the XAU/USD spread version's own clean wide-spread pattern. The one significant cell (validation low-volume, 5m) has no supporting cells at other horizons or in development.

## 4. Classification

**NULL, both groups.** Unlike XAU/USD's real spread channel, MNQ's own volume-at-breakout does not discriminate this construction's own forward behavior in any consistent way. Does not alter v19.5's own pooled NULL classification. A genuinely informative contrast: the analogous "elevated microstructure-uncertainty proxy at breakout" idea that showed a real (if not decisive) sign-consistent lead on XAU/USD via its own real spread data does not replicate on MNQ via its own volume proxy — the two data channels are not interchangeable substitutes for each other.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
