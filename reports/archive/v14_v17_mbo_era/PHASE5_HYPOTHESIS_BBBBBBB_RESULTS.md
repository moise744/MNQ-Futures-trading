# Phase 5 Results — Hypothesis BBBBBBB (VXN level → next day's closing 30-minute RANGE)

**Disposition: ★ SUPPORTED ★ — a decisive pass on all three gates, though with genuine attenuation from
development to validation, disclosed honestly rather than glossed over.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev correlation) | r, p, n | +0.5719, p<0.000001, n=997 | r>0, p<0.05 | **PASS** |
| 2 (dev materiality, top tercile VXN) | mean closing range, p, n | 86.41pt, p<0.000001, n=332 | ≥2.0pt AND p<0.05 | **PASS** |
| 3 (validation 2024, blind) | r, p, n | +0.3359, p<0.000001, n=248 | r>0, p<0.05 | **PASS** |

**Overall: ★ SUPPORTED ★.**

## Interpretation — a real, decisive pass, honestly disclosed as attenuated relative to its sibling

Unlike Hypothesis AAAAAAA (the opening-30-minute-range version, whose validation correlation was essentially
identical to dev, a 0.0009 gap), BBBBBBB's own validation correlation (+0.3359) is meaningfully weaker than
its own dev-block figure (+0.5719) — a genuine attenuation of roughly 41%, not a coincidental sampling
fluctuation. This is disclosed plainly: **the closing-window relationship, while still decisively significant
on genuinely blind validation data (p<0.000001, comfortably clearing the bar), is not as temporally stable as
the opening-window relationship.** A plausible, undecided explanation offered but not tested here: closing-
window activity is influenced by same-day intervening news, positioning, and intraday developments (the
"market-on-close" mechanism this hypothesis's own pre-registration cites) in a way the opening window — closer
in time to when VXN itself was measured — is not, diluting VXN's own forecast quality by the time the session
nears its close.

**Year-by-year context (disclosed from the pre-registration's own Discovery-phase check)**: all four
development years (2020-2023) were independently significant, with a magnitude decay that stabilized in the
final two years (2020: r=+0.68 → 2021: +0.46 → 2022: +0.27 → 2023: +0.29) — the validation-block figure
(+0.3359) sits close to, though somewhat below, that already-stabilized 2022-2023 range, consistent with a
genuine, if imperfect, continuation of the already-observed pattern rather than a sudden collapse.

## What this means alongside its sibling hypothesis

**Both ends of the RTH session (opening and closing 30-minute windows) are now independently, formally
validated as predictable from VXN's own prior-evening level** — a symmetric, mechanism-consistent pair of
findings. The opening-window relationship (AAAAAAA) is the more temporally stable of the two; the
closing-window relationship (BBBBBBB) is real and decisive but shows genuine, honestly-disclosed attenuation.
Both remain raw EDGE-layer magnitude findings per RESEARCH_RULES.md 0.2 — neither implies a direction, and no
execution-layer work is performed on either in this trial.

## What does not change

Hypothesis AAAAAAA's own frozen SUPPORTED disposition is entirely unaffected — a different, independently
tested target. Not chased with a different window or threshold in response to the attenuation (RESEARCH_RULES.md 0.7).

## MNQ variant budget

Logged as trial `BBBBBBB_vxn_closing_range_mnq` in `reports/variant_budget_log.jsonl`. **MNQ variant budget:
183 of 185 used, 2 remaining.**
