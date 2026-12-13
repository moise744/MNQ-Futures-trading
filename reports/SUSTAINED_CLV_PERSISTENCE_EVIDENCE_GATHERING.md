# Sustained CLV Persistence — Track B Evidence Gathering (MNQ + XAU/USD)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.234)
**Status:** Track B (owner-directed 2026-09-08) — genuine new-edge discovery, independent of the now-frozen `MNQ_CAA1`/`XAUUSD_ARLB1`. Budget-free Discovery-phase screen, no variant budget consumed on either ledger.

## 1. Motivation

A genuinely fresh momentum-persistence mechanism: sustained close-location-value (CLV) runs — distinct from every prior streak construction (which counted consecutive same-direction bars or monotonic body size, the latter being `MNQ_SMBR1`, now BLOCKED for a confirmed retrospective-lookahead flaw). CLV measures WHERE within its own high-low range each bar closed — a genuinely different feature. Built causally from the start (fires at the run's own final observed bar, never requiring knowledge of the next bar), learning directly from the `MNQ_SMBR1` lesson. Pure price/range, no volume at all — fairly, identically testable on XAU/USD without any centralized-volume assumption.

**Mechanism, named loser, both tested equally**: PERSISTENCE (sustained one-sided aggressive order flow continues) vs. EXHAUSTION (a sustained run consumes available one-sided interest, favoring reversal once it ends).

## 2. Construction

`scripts/mnq_sustained_clv_persistence_evidence_gathering.py`, `scripts/xauusd_sustained_clv_persistence_evidence_gathering.py`. CLV(bar) = ((close−low)−(high−close))/(high−low); a run qualifies at bar i if the trailing 5 bars all show CLV ≥ +0.3 (bullish) or ≤ −0.3 (bearish). Forward return at 5/10/15/30 minutes signed onto the run's own direction.

## 3. Result

**MNQ**: development shows a real, significant EXHAUSTION-leaning (reversal) effect at 10/15/30m (p=0.0040/0.0200/0.0427; 5m not significant). Validation fades to non-significant with an inconsistent sign (5m/15m exhaustion, 10m/30m persistence). The now-familiar "real dev effect, fails validation" shape.

**XAU/USD**: a notably cleaner sign-consistency than MNQ — all 8 cells (2 blocks × 4 horizons) lean EXHAUSTION, no sign flip anywhere; only development's own 5-minute horizon clears significance (p=0.0080).

| | MNQ dev | MNQ val | XAU dev | XAU val |
|---|---|---|---|---|
| Sign consistency | 4/4 dev-exhaustion | 2/4 exhaustion, 2/4 persistence | 4/4 exhaustion | 4/4 exhaustion |
| Best p-value | 0.0040 (10m) | 0.3833 (30m) | 0.0080 (5m) | 0.1453 (10m) |

## 4. Economic-magnitude check (the decisive factor under the new Track B priority)

**Both point estimates are far too small to matter economically, regardless of statistical outcome.** The largest effect found anywhere (XAU dev 30m, log-return ≈ −0.000065) translates to roughly $0.10–0.15 on a $2,000+ gold price — smaller than a QUARTER of the real spread already charged on `XAUUSD_ARLB1`'s own trades (~$0.44/trade). MNQ's own largest effect (validation excluded as non-significant; development 10m, ≈ −0.000170) is on the same order of magnitude relative to the instrument's own price level. **Neither candidate would be worth pursuing further even under a hypothetically much cleaner statistical result** — this is disclosed explicitly and early, per the sharpened Track B objective (materially better economics, not incremental statistical pattern-hunting) rather than continuing to a full robustness/cost-sensitivity workup that this program's own accumulated experience already shows would end in the same REJECTED-on-costs outcome documented for several prior candidates (e.g. the hourly-mark reversal, v22.57-60).

## 5. Classification

**MNQ: NULL** (real dev effect does not survive validation). **XAU/USD: NULL** (does not clear significance in either block on its own registered horizon; the cross-cell sign consistency is noted but not escalated, since the magnitude finding above already rules this out as an economically viable candidate regardless of further statistical work).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
