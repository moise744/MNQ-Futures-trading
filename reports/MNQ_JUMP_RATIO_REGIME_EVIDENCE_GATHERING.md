# MNQ Jump-Ratio Regime — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.417)
**Track:** Track B, phase 3 of the v22.408 research-strategy revision — a genuinely fresh
MARKET-STATE variable, tested as the primary object of study in its own right, not layered onto
an existing candidate.
**Status:** Discovery-phase screen — not a pre-registered hypothesis, no variant budget
consumed (MNQ-OHLC ledger, 3/60 used; XAU/USD-OHLC ledger, 1/60 used — both unaffected).
`MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

CLV-specific conditioning (five closed NULLs, v22.410-414) and the MNQ-XAU correlation-regime
finding (v22.415, MARGINAL magnitude / NULL direction) both closed. This screen opens a state
dimension never used anywhere in this program: the standard Barndorff-Nielsen & Shephard
(2004, 2006) decomposition of a day's own realized variance into a continuous-diffusion
component (bipower variation, BV) and a residual attributable to a handful of large discrete
moves ("jumps"). Two sessions can show identical total realized volatility while reflecting
structurally different behavior — a genuine information shock concentrated in a few large moves
vs. ordinary continuous noise trading — a genuinely distinct axis from everything already tried
in this program's own state-variable family (rolling range, swing-point turning-point density,
Roll/Corwin-Schultz implied spread, the activity-clustering Fano factor, VPIN, correlation
regime).

## 2. Construction

RTH-only (09:30-16:00 ET), pure OHLC (no volume). For each trading day: realized variance
`RV = sum(r_i^2)` over consecutive 1-minute log returns within that day only (no overnight
carry); bipower variation `BV = (pi/2) * sum(|r_i| * |r_{i-1}|)`; `jump_ratio =
max(0, RV-BV) / RV`, clipped at zero since sampling noise can make BV exceed RV in a small
window. Terciled per block. Verified against a hand-built synthetic boundary case before
trusting real data: a pure-diffusion series of small Gaussian returns produces `jump_ratio ≈
0.000`; the identical series with one single dominant large return injected produces
`jump_ratio ≈ 0.975` and is confirmed strictly higher than the diffusion-only case —
`scripts/mnq_jump_ratio_regime_evidence_gathering.py::_self_test()`. Standard dev
2020-2022/validation 2023-2025 split.

**Question A (magnitude)**: HIGH vs. LOW jump-ratio tercile → tomorrow's own RTH range — the
same "coiled spring" target already used throughout this program's own persistence-classifier
family, for direct comparability. **Question B (direction)**: conditioned on today's own
jump-ratio regime, does today's own net RTH direction predict tomorrow's own net RTH direction —
JUMP-CONTINUES (a genuine information shock, still being priced in) vs. JUMP-EXHAUSTS (a
climactic move that reverses), both accounts tested with equal seriousness against the
DIFFUSION (LOW-jump) regime's own baseline. Both the hit-rate/probability metric and the
mean-signed-return metric are reported for Question B, per the v22.385 refined objective.

## 3. Result — Question A (magnitude)

| Block | n (lo/hi) | mean fwd range, LOW | mean fwd range, HIGH | diff | p |
|---|---|---|---|---|---|
| Dev | 259/258 | 229.73 | 239.57 | +9.84 | 0.6170 (ns) |
| Validation | 258/257 | 253.44 | 254.34 | +0.90 | 0.9820 (ns) |

**Year-by-year**: 2020 +25.87 (p=0.412), 2021 −0.93 (p=0.915), 2022 +17.95 (p=0.445), 2023
−13.26 (p=0.252), 2024 +39.43 (p=0.101), 2025 −63.01 (p=0.300) — no year approaches
significance, and the sign itself flips repeatedly (positive in 2020/2022/2024, negative in
2021/2023/2025). **A decisively clean absence of effect, not merely underpowered.**

## 4. Result — Question B (direction)

| Block / regime | n | P(continuation) | prob p | mean signed fwd return | ret p |
|---|---|---|---|---|---|
| Dev / HIGH-jump | 258 | 0.461 | 0.2020 (ns) | −0.002124 | **0.0050 (SIG)** |
| Dev / LOW-jump | 259 | 0.517 | 0.5400 (ns) | −0.000251 | 0.7830 (ns) |
| Validation / HIGH-jump | 257 | 0.455 | 0.1660 (ns) | −0.001164 | 0.1670 (ns) |
| Validation / LOW-jump | 258 | 0.550 | 0.1090 (ns) | +0.000233 | 0.6980 (ns) |

Development's own HIGH-jump mean-signed-return cell clears significance (reversal-leaning,
matching the JUMP-EXHAUSTS account) while its own probability metric does not — a genuine
probability/magnitude divergence, not a contradiction. Validation stays correctly (reversal)
signed on the same metric but does not itself clear significance — a same-sign near-miss,
triggering the standing deliberate year-by-year replication exception.

**Year-by-year (HIGH-jump, mean signed forward return)**: 2020 −0.003985 (p=0.0000, **SIG**),
2021 −0.000423 (p=0.560, ns), 2022 −0.002677 (p=0.061, near-miss), 2023 +0.000200 (p=0.622, ns,
the one dissenting year), 2024 −0.000991 (p=0.211, ns), 2025 −0.002237 (p=0.346, ns). **5 of 6
years lean reversal, but the dev-block pooled significance (p=0.005) traces substantially to
2020 alone** — 2020's own point estimate (−0.003985) is 1.5-4x larger than every year except the
near-miss 2022, and only 2020 individually clears p<0.05. This is the same "pooled significance
concentrates in one year" pattern this program has repeatedly calibrated against since the
v19.30 placebo diagnostic (~26.5% chance of at least one nominally-significant year purely by
chance across six independent tests at α=0.05).

## 5. Classification

**Question A (magnitude): NULL, decisively.** No cell in either block, and no individual year,
approaches significance; the sign itself is unstable across years. In contrast to nearly every
other state variable this program has tested in the same family (rolling range, swing-point
density, Roll/Corwin-Schultz implied spread, activity clustering, VPIN — all showed real,
frequently 6/6-year-consistent forward-volatility persistence), the jump-vs-diffusion
decomposition specifically does NOT carry forward-magnitude information on MNQ at the daily
horizon tested. A genuinely informative negative result: the "coiled spring" account does not
generalize to every plausible state variable, only to those that are themselves persistent
measures of activity/range/liquidity level — jump-ratio, a measure of the *shape* of a day's own
variance rather than its level, breaks that pattern.

**Question B (direction): NULL.** Per this round's own standing instruction, a pooled result
that looks clean (same-sign near-miss across both blocks) but conceals substantial single-year
concentration is classified NULL, not MARGINAL — matching the established precedent (e.g.
v22.365's own downgrade for the identical shape). The JUMP-EXHAUSTS/reversal account is
disclosed honestly as a real, sign-consistent texture (5/6 years, zero outright sign-flip
years) but is not treated as a stable, generalizable discrimination.

## 6. Interpretation

A genuinely fresh state variable, well-grounded in established realized-volatility
econometrics and verified causal by construction, produces the cleanest possible negative result
on the magnitude side of this program's own now-extensive phase-3 state-variable family — the
first state variable tested that shows NO forward-volatility persistence at all, where every
prior comparable construction (range, turning-point density, implied spread, activity
clustering) did. Combined with the correlation-regime screen's own NULL direction result
(v22.415) and roughly ten prior independent direction-side state-conditioning attempts (CLV
trend/volatility/illiquidity/Friday regimes, overnight direction persistence, intraday block
direction persistence, Roll-spread level direction, swing-density direction — all NULL), the
directional side of phase-3 market-state research continues to show a markedly weaker record
than the magnitude side. This is itself a candidate observation for a future consolidated
synthesis of the phase-3 chapter, not concluded here.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase
throughout.
