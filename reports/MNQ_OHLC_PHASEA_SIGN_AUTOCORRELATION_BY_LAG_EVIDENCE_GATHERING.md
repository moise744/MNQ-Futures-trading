# OHLC-Based Technical Edge Discovery Program — MNQ Phase A, Sixth Screen: Sign-Only Return Autocorrelation by Lag

**RESEARCH_RULES.md v19.19. Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.**
Motivated by established market-microstructure theory (bid-ask bounce and non-synchronous trading; the general
approach of decomposing return predictability by testing sign specifically at distinct lags traces to
long-established academic literature, e.g. Conrad & Kaul 1988) — **explicitly not motivated by the specific,
unverified single-author 2026 preprint encountered during this session's own literature search**, flagged to
the owner as unreliable (non-peer-reviewed, no listed institution, suspiciously exact topical match to this
session's own research).

## Mechanism, named loser (Part II §II.6), all 5 lags tested without assuming any one is real

At very short lags (1-2 minutes), negative sign autocorrelation could reflect a mechanical bid-ask-bounce/
non-synchronous-trading artifact with no real economic content (no exploitable counterparty, since it reflects
quote mechanics, not mispricing). A genuine directional effect at a slightly longer lag would need a real
behavioral story — momentum-chasers or slow-to-react participants on the losing side of a real, if short-lived,
informational or order-flow imbalance. All five lags (1-5 minutes) are tested together, pre-specified, without
assuming which (if any) shows a genuine signal.

## Construction

`scripts/mnq_phaseA_sign_autocorrelation_by_lag_evidence_gathering.py`. RTH-only, pure OHLC. For each lag k in
{1,2,3,4,5}, tests the mean of sign(bar return) × (forward return at lag k) — a pure sign-based test (not a
magnitude-weighted correlation), isolating directional persistence/reversal from mechanical magnitude effects.
Same dev 2020-2022 / validation 2023-2025 split. Extremely large samples (n≈292,000 per lag per block, since
every non-flat RTH bar is used).

## Result — a genuinely striking sign-instability finding, not a stable effect at any lag

| Block | Lag | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev | 1min | 291,817 | +0.0000105 | continuation | **0.0000** |
| Dev | 2min | 291,817 | +0.0000012 | continuation | 0.5093 |
| Dev | 3min | 291,817 | -0.0000010 | reversal | 0.6353 |
| Dev | 4min | 291,817 | -0.0000040 | reversal | 0.1047 |
| Dev | 5min | 291,817 | -0.0000030 | reversal | 0.2813 |
| Val | 1min | 291,891 | -0.0000026 | reversal | **0.0187** |
| Val | 2min | 291,890 | -0.0000041 | reversal | **0.0067** |
| Val | 3min | 291,889 | -0.0000041 | reversal | **0.0253** |
| Val | 4min | 291,888 | -0.0000009 | reversal | 0.6733 |
| Val | 5min | 291,887 | -0.0000033 | reversal | 0.1687 |

**No lag shows the same sign AND significance in both blocks — the required condition for passing both gates
(Part I §10) is not met anywhere.** Two distinct failure shapes appear, both worth reporting explicitly:

**Lag 1 shows a genuine sign reversal, not merely a fade** — development is decisively significant
*continuation* (p=0.0000, on an enormous sample), while validation is significantly *reversal* (p=0.0187) —
the opposite direction, both individually significant. This is a materially different, and more striking,
failure mode than anything found earlier this session: not a real effect that fades under validation, but one
that appears to flip entirely.

**Lags 2 and 3 show the dev-insignificant/validation-significant asymmetry** Part I §10 explicitly flags as
suspicious — development shows nothing (p=0.51, p=0.64), validation shows significant reversal at both
(p=0.0067, p=0.0253). Per this session's own pre-specified rule (a year-by-year replication check is reserved
for candidates passing both gates), none of this triggers further replication — none of the 5 lags pass both
gates at all.

## Classification (Part I §23)

**NULL.** No lag produces a result meeting the two-gate standard. This is reported as NULL rather than
MARGINAL because no cell shows the specific "real development effect, fading under validation" shape seen
elsewhere this session — instead, the pattern here is closer to instability/non-stationarity than to a
fading-but-real signal.

## What this adds to the program's own record

This is a fifth, independent piece of evidence — after the swing-structure candidate, the day-of-week Monday
candidate, and both Phase D volatility-regime screens — that **the 2020-2022 and 2023-2025 periods behave
differently in this dataset**, now demonstrated at the finest possible timescale (single-minute-bar sign
relationships) rather than only in pooled multi-day or multi-year aggregates. The lag-1 sign flip specifically
is a genuinely notable, honestly-reported negative finding: even a massively-powered, highly "significant"
short-lag relationship (p=0.0000 on n≈292,000) does not represent a stable, generalizable structure — it
reversed sign in the very next multi-year block. This is a caution against ever treating statistical
significance on a single block, however large the sample, as sufficient grounds for confidence, and reinforces
this program's own standing two-gate discipline from a new angle.

## Next steps

- This specific construction (single-lag sign persistence, lags 1-5) is closed for now.
- Given the sign-instability finding recurring across five independent angles this session, a natural,
  well-motivated next step (if this program continues) is a purpose-built, direct test of *when* the 2020-2022
  vs. 2023-2025 regime difference itself begins and ends (e.g. rolling-window sign-stability diagnostics), which
  would directly test the working hypothesis from the Phase A-E synthesis rather than continuing to discover it
  incidentally across unrelated screens.
