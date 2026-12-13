# MNQ LOW-CLV/Reversal × Volatility Regime Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.410)
**Track:** Track B, autonomous continuation — Phase 3/4 of the owner-directed research-strategy revision (v22.408)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

A second regime/conditional-state test on the program's own best current lead, LOW-CLV/REVERSAL (v22.407/409, PROMISING/EXPLORATORY). Genuinely distinct from the just-closed trend-vs-range test (v22.410, NULL) — this asks whether VOLATILITY REGIME (a classic conditioning dimension in this program's own Phase D history, e.g. v19.14/v19.15, never yet applied to the CLV lead) makes the reversal effect more or less informative.

Mechanism, both tested with equal seriousness: HIGH-volatility regime — a weak close during an already-volatile period may reflect forced, urgent liquidation more likely to snap back (STRONGER reversal) vs. a genuine, still-unfolding dislocation a weak close simply continues (WEAKER/reversed reversal).

## 2. Construction

Volatility regime = trailing 20-day realized standard deviation of daily RTH returns (causal, shifted one day, matching this program's own established Phase D convention). Reuses `build_daily()` from the CLV module verbatim; median-split within each block into HIGH and LOW volatility regimes. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — no clean, cross-block-consistent discrimination

| Block | Regime | n | P(continuation=down) | prob p | mean REVERSAL return | ret p |
|---|---|---|---|---|---|---|
| Dev | HIGH-vol | 142 | 0.4366 | 0.1460 | −18.74bp | 0.0747 |
| Dev | LOW-vol | 110 | 0.4455 | 0.2480 | −7.79bp | 0.3413 |
| Val | HIGH-vol | 127 | 0.4409 | 0.2247 | −12.76bp | 0.3727 |
| Val | LOW-vol | 130 | **0.4154** | **0.0393 SIG** | −7.39bp | 0.1920 |

Neither regime clears significance in development on either metric. Validation's LOW-vol group clears significance on the probability metric (p=0.0393) — a dev-insignificant/validation-significant asymmetry, same reversal direction, escalated immediately to year-by-year.

**Year-by-year, HIGH-volatility**: only 2020 individually significant (p=0.0010); 2021-2025 all non-significant, no consistent pattern.

**Year-by-year, LOW-volatility**: 2023 (p=0.0290) and 2025 (p=0.0300) both individually significant, both reversal-signed — but both fall within the validation block specifically, with no dev-block year clearing significance; 2020-2022 and 2024 non-significant, 2021 mildly opposite-signed (P=0.5366).

## 4. Classification

**NULL for the discrimination hypothesis** — splitting the LOW-CLV/REVERSAL event population by volatility regime dilutes statistical power (roughly halving each subgroup's own n) without producing a clean, cross-block-consistent discrimination in either direction. Neither regime shows the ordering the other regime lacks; the two individually-significant years in the LOW-vol group are both in the validation block, a genuine but modest asymmetry, not a single-year artifact, but also not a stable pattern replicated in development. Does not alter the underlying CLV candidate's own PROMISING/EXPLORATORY classification, which stands unchanged — the *unconditioned* LOW-CLV/REVERSAL test (both full blocks, v22.407/409) remains the cleaner, more reliable evidence than any volatility-regime split tested here.

## 5. Interpretation

A second consecutive regime-conditioning attempt on this candidate (after trend-vs-range, v22.410, also NULL) that fails to isolate a discriminating sub-population — consistent with `MNQ_CAA1`'s own well-documented experience (five independent conditioning attempts, v22.19-21, none discriminating). This is itself useful, honestly-disclosed negative evidence under the v22.408 framework's own phase 4: not every plausible regime dimension will sharpen a real base effect, and splitting a candidate's own event population purely for the sake of testing a regime hypothesis can cost more in statistical power than it gains in discrimination.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
