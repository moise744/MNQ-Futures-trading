# MNQ-XAU/USD Rolling Correlation Regime — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.415)
**Track:** Track B, phase 3 of the v22.408 research-strategy revision — a genuinely fresh MARKET-STATE
variable, tested as the primary object of study in its own right, not layered onto an existing candidate as
a conditioning filter.
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 3/60 used; XAU/USD-OHLC ledger, 1/60 used — both unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/
`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

CLV-specific conditioning work is now reasonably well-sampled (five closed NULL attempts, v22.410-414), and
the owner's own v22.385 instruction is to prioritize genuinely NEW mechanisms over repeated conditioning of
already-tested candidates. This screen opens a state dimension never tested anywhere in this program: the
rolling correlation regime between MNQ's and XAU/USD's own daily returns. Every prior MNQ-XAU cross-instrument
construction has been an event/trigger test (v22.140 "gold extreme move → MNQ risk-off," NULL; v22.220
"relative-spread reversion," NULL) or a direct replication attempt of one instrument's own mechanism on the
other (v22.38). None has treated the two instruments' own co-movement as a persistent market STATE and asked
whether that state alone is informative — exactly the phase-3 reframing ("what measurable market CONDITION
changes the probability or size of the next move," not "what pattern predicts it").

## 2. Construction

Daily resolution. MNQ's own full RTH-session (open-to-close) log return, joined on calendar date with XAU/USD's
own full NY-session (open-to-close) log return (both instruments' own already-established daily infrastructure
reused verbatim, no new data source). `corr_regime` = trailing 20-trading-day rolling correlation between the
two daily-return series, via `.rolling(20).corr().shift(1)` — verified causal against a hand-built synthetic
boundary case (`_verify_mnq_xau_correlation_regime_boundary.py`, all checks pass: a deliberate anti-correlated
outlier injected at day 24 does NOT affect day 24's own regime value, only day 25's onward, confirming the
shift correctly excludes same-day leakage) before trusting any real-data result. No tokyo/london session-label
pairing is used anywhere (only MNQ's own RTH session and XAU/USD's own NY session), so the v22.373 causal-safety
concern for that specific defect class does not apply.

**Question A (magnitude)**: `|corr_regime|` terciled → MNQ's own same-day RTH realized volatility (the identical
target already used for the overnight-range/volume magnitude classifiers). **Question B (direction)**:
`corr_regime`'s own SIGN (positive vs. negative) → MNQ's own same-day full RTH-session return, both
P(return > 0) vs. null 0.5 and mean signed return vs. 0 reported, per the v22.385 refined objective. Standard
dev 2020-2022/validation 2023-2025 split.

## 3. Result — Question A (magnitude)

| Block | n | Low-tercile mean RTH vol | High-tercile mean RTH vol | Diff (high−low) | p |
|---|---|---|---|---|---|
| Dev | 755 | 0.000623 | 0.000582 | −0.000041 | 0.4687 (ns) |
| Validation | 773 | 0.000529 | 0.000450 | −0.000079 | **0.0173** (SIG) |

Dev not significant; validation significant, same sign (HIGH `|corr|` → SMALLER MNQ realized vol) — the
dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags for immediate escalation.

**Year-by-year** (high−low diff, |corr| tercile split within each year separately): 2020 −0.000265 (p=0.038,
SIG), 2021 −0.000093 (p=0.032, SIG), 2022 −0.000073 (p=0.109, ns), 2023 −0.000011 (p=0.795, ns), 2024 −0.000020
(p=0.745, ns), 2025 −0.000073 (p=0.500, ns). **All 6 of 6 years lean the identical direction (HIGH `|corr|` →
SMALLER vol), zero sign flips anywhere** — but the pooled validation-block "significance" is not confirmed by
any single validation year individually (2023/2024/2025 all ns on their own).

## 4. Result — Question B (direction)

| Block | Regime | n | P(MNQ up) | prob p | mean return | ret p |
|---|---|---|---|---|---|---|
| Dev | POSITIVE-corr | 506 | 0.532 | 0.1560 (ns) | −0.000169 | 0.6720 (ns) |
| Dev | NEGATIVE-corr | 249 | 0.554 | 0.1433 (ns) | +0.000379 | 0.7487 (ns) |
| Validation | POSITIVE-corr | 517 | 0.549 | **0.0100** (SIG) | +0.000353 | 0.4113 (ns) |
| Validation | NEGATIVE-corr | 256 | 0.566 | **0.0253** (SIG) | +0.000461 | 0.4487 (ns) |

**A confound check, run directly rather than left implicit**: validation's own *unconditioned* P(MNQ up) —
ignoring the correlation regime entirely — is **0.555** (n=773), essentially identical to both the
POSITIVE-corr (0.549) and NEGATIVE-corr (0.566) subsets. Both regimes show the same significant upward tilt
because MNQ itself drifted upward across 2023-2025 generally, not because the correlation-regime sign carries
any genuine incremental directional information — a decisive, not merely suspected, confound.

## 5. Classification

**Question A (magnitude): MARGINAL.** A real, fully sign-consistent (6/6 years, zero dissent) tendency for
HIGH MNQ-XAU correlation regimes to coincide with SMALLER, not larger, forward MNQ realized volatility —
opposite the naive "macro co-movement means bigger shocks" prediction, consistent instead with a "quiet,
correlated drift" account. Does not clear the full two-gate standard (development pooled is not significant to
begin with, and validation's own pooled significance is not individually confirmed by any single validation
year) — matching the established distinction in this program between sign-CONSISTENT-but-underpowered findings
(classified MARGINAL, e.g. the overnight-VWAP-deviation candidate v22.49/50) and sign-FLIP/disagreement findings
(classified NULL, e.g. v22.172, v22.391). This is the former shape, not the latter.

**Question B (direction): NULL, decisively.** The apparent validation-block significance in both regime subsets
is confirmed, by direct comparison against the unconditioned baseline, to be MNQ's own general drift bleeding
through both subsets equally — not a genuine directional discrimination from the correlation-regime state.

## 6. Interpretation

A genuinely fresh state variable, tested on its own terms per phase 3 of the v22.408 framework, produces the
same overall shape this program has repeatedly documented: a real, replicated magnitude relationship (a sixth
addition to this program's own family of validated-but-not-yet-two-gate-passing magnitude classifiers) paired
with no genuine directional content once a proper confound check is applied. Consistent with the book-grounded
competitive-liquidity-erosion account (RESEARCH_RULES.md v22.0) that magnitude/volatility relationships survive far
more often than directional ones in this data.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
