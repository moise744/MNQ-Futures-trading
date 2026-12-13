# OHLC-Based Technical Edge Discovery Program — Freeze-and-Confirm Pass: Distance to Prior-Day High

**RESEARCH_RULES.md v19.27, Part I §9 (freeze-and-confirm). The manually-specified, pre-registered follow-up to the
Phase G ML discovery screen's own strongest lead** (`MNQ_OHLC_PHASEG_ML_DISCOVERY_EVIDENCE_GATHERING.md`),
which found `dist_to_pdh` (distance from the current close to the prior trading day's own high, continuously
measured, causally vol-normalized) to be the only feature clearing the full MDI/MDA/SFI/label-blind-PCA
consistency bar. The owner explicitly approved pursuing this follow-up.

## Pre-registration (stated in the script itself, before any result in this pass was seen)

1. Construction copied **exactly** from the ML script's own `dist_to_pdh` definition — not re-derived.
2. Primary horizon: 10 minutes, matching the ML pass's own label. Secondary: 5 and 15 minutes, decided in
   advance.
3. Test: a plain block-bootstrap **correlation** — the same simple, interpretable methodology used throughout
   this entire program's own 24 prior screens, deliberately chosen instead of another black-box model, per
   Part II §II.14's own "simplify whenever simplification does not cost validated quality" and Part I §8's own
   explicit standard: "reject a candidate whose effect disappears once ML-driven optimization is removed."
4. Same dev 2020-2022 / validation 2023-2025 split.
5. **A year-by-year replication check pre-committed regardless of gate outcome** — given this was the
   strongest lead of the entire session, decided in advance as a deliberate exception to the normal
   only-replicate-gate-passers rule.

## Result — the effect disappears entirely once translated into the program's own standard test

| Block | Horizon | n | r | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 10m | 290,411 | +0.0031 | further from PDH → up | 0.6040 |
| Dev (2020-2022) | 5m | 290,411 | +0.0007 | further from PDH → up | 0.8727 |
| Dev (2020-2022) | 15m | 290,411 | +0.0056 | further from PDH → up | 0.4413 |
| Val (2023-2025) | 10m | 297,104 | -0.0010 | further from PDH → down | 0.8800 |
| Val (2023-2025) | 5m | 297,109 | -0.0010 | further from PDH → down | 0.8247 |
| Val (2023-2025) | 15m | 297,099 | -0.0012 | further from PDH → down | 0.8767 |

| Year | n | r (10m) | p |
|---|---|---|---|
| 2020 | 91,340 | +0.0003 | 0.9980 |
| 2021 | 99,626 | -0.0024 | 0.8833 |
| 2022 | 99,445 | +0.0049 | 0.6420 |
| 2023 | 98,888 | -0.0045 | 0.6193 |
| 2024 | 99,504 | +0.0150 | 0.1973 |
| 2025 | 98,712 | -0.0119 | 0.3960 |

**No cell, at any horizon, in any block or any individual year, comes remotely close to significance** (every
p-value exceeds 0.19; most exceed 0.4). **The sign itself is not even consistent** — development leans
positive at all three horizons, validation leans negative at all three; the six individual years split three
positive, three negative, with no discernible pattern. This is a materially cleaner, more decisive null than
almost anything else found this session — not a fading effect, not a near-miss, but a complete absence of any
detectable linear relationship on very large samples (n≈290,000-300,000 per block).

## Honest interpretation — the ML-surfaced lead does not survive its own required check

Per Part I §8's own explicit standard, this is exactly the outcome that standard exists to catch: **"Reject a
candidate whose effect disappears once ML-driven optimization is removed — an opaque model that merely
backtests well is never sufficient on its own."** The Phase G screen's own SFI measure (single-feature AUC
0.5256) used a gradient-boosted tree model, capable of capturing nonlinear or threshold-shaped relationships a
plain Pearson correlation genuinely cannot see — so it remains formally possible that some nonlinear form of
this relationship exists. But the burden, per this program's own standing discipline, is on the candidate to
survive translation into the simplest interpretable structure (Part I §8: "find the simplest interpretable
structure, formulate a human-readable hypothesis, freeze it, and run it through the exact same formal Discovery
→ Confirmation pipeline as any manually-derived candidate") — the same linear-correlation methodology this
entire program has used as its own standard tool throughout every one of its 24 prior screens. It does not
survive that translation.

## Classification (Part I §23)

**NULL.** Not REJECTED (which would require a consistent, contradicting effect — there is no consistent effect
of any sign to contradict) — a genuine, clean absence of detectable signal. The ML-surfaced lead from Phase G
is closed at this classification; it does not advance toward SUPPORTED, and the internal consistency the Phase
G screen found across MDI/MDA/SFI/PCA is now understood as a genuine methodological achievement (those four
measures agreeing with each other) that did not translate into a signal detectable by this program's own
standard, simpler, independently-applied test.

## What this adds to the program's own record

This is a valuable, instructive result for the ML Discovery Workflow specifically: internal agreement across
MDI, MDA, SFI, and a label-blind PCA check is a genuinely higher bar than any single method alone (exactly as
Part II §II.5 intends), but it is still not, on its own, equivalent to a confirmed edge — a further, distinct
layer of validation (translation into an independent, simpler test methodology) remains necessary, and this
program's own explicit two-stage discipline (Phase G discovery, then a manually-specified freeze-and-confirm
pass) worked exactly as designed by catching this. This closes out the single most promising lead the entire
24-screen research push produced this session, with the same honesty applied to every other result.

## Next steps

- This specific lead (`dist_to_pdh`, linear form) is closed at NULL.
- A more elaborate, genuinely nonlinear-relationship-testing follow-up (e.g. binning `dist_to_pdh` into
  deciles and testing each bin's own mean forward return, which could reveal a threshold or non-monotonic
  shape a linear correlation would average away) would be a legitimate, distinct next candidate if pursued —
  but this is a materially different, new construction requiring its own fresh pre-registration, not a
  retrofit of this specific result.
- With this lead now closed, the session's own accumulated record stands at 25 distinct constructions/
  diagnostics across manual Phases A-E, Phase G ML discovery, and six literature replications — a thoroughly
  and honestly documented negative research program on MNQ's own 2020-2025 OHLC(+volume) data at this
  program's own current scope.
