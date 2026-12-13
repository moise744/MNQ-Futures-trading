# OHLC-Based Technical Edge Discovery Program — MNQ Phase D, First Screen: Volatility-Regime Conditioning on Extreme-Move Reversal

**RESEARCH_RULES.md v19.13, Part I §25 Phase D (volatility — technical setup × volatility-regime interactions).
Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.** The program's first
Phase D candidate, following Phase A–C (11 screens, all closed). This is explicitly **not** a rescue attempt of
Phase A's own first screen (extreme-move reversal, closed MARGINAL) — per Part I §25's own stated purpose for
this phase, and reported in full for both regimes regardless of outcome, with no cherry-picking (Part I §12).

## Mechanism and pre-specified reason (Part I §6, §19), stated before results were seen

Part I §6/§19: volatility regime is used strictly as a *conditioning* variable on an independently-named
mechanism, never as a standalone directional predictor. **Pre-specified reason**: a high-realized-volatility
regime plausibly reflects more urgent/forced order flow, consistent with the same exhaustion-based reversal
mechanism Phase A screen 1 already names as its own candidate explanation — if that mechanism is real, it
should plausibly concentrate in high-vol regimes, not spread evenly across all conditions.

## Construction

`scripts/mnq_phaseD_volatility_regime_conditioning_evidence_gathering.py`. Reuses the *identical* frozen
construction from Phase A screen 1 (5-minute return z-scored against its own causal trailing 20-day realized
volatility, top/bottom decile = "extreme move," forward 5/10/15-minute return as target). Adds one new,
OHLC-only conditioning variable: a trailing 20-trading-day realized volatility of the RTH session's own daily
(open-to-close) return, shifted by one full day (causal), median-split within each block (dev, validation)
separately into HIGH-vol and LOW-vol regimes. Same dev 2020-2022 / validation 2023-2025 split.

## Result — the pre-specified hypothesis holds in development, but does not survive validation in either regime

| Block | Regime | Horizon | n | r | Lean | p |
|---|---|---|---|---|---|---|
| Dev | HIGH-vol | 5m | 29,000 | -0.0456 | reversal | **0.0000** |
| Dev | HIGH-vol | 10m | 29,000 | -0.0572 | reversal | **0.0000** |
| Dev | HIGH-vol | 15m | 29,000 | -0.0511 | reversal | **0.0020** |
| Dev | LOW-vol | 5m | 29,084 | -0.0286 | reversal | **0.0207** |
| Dev | LOW-vol | 10m | 29,084 | -0.0058 | reversal | 0.6753 |
| Dev | LOW-vol | 15m | 29,084 | +0.0035 | continuation | 0.8467 |
| Val | HIGH-vol | 5m | 29,686 | -0.0135 | reversal | 0.4067 |
| Val | HIGH-vol | 10m | 29,686 | -0.0125 | reversal | 0.4287 |
| Val | HIGH-vol | 15m | 29,686 | -0.0147 | reversal | 0.3753 |
| Val | LOW-vol | 5m | 29,737 | +0.0024 | continuation | 0.8613 |
| Val | LOW-vol | 10m | 29,737 | +0.0152 | continuation | 0.2767 |
| Val | LOW-vol | 15m | 29,735 | +0.0214 | continuation | 0.1573 |

**Within development, the pre-specified hypothesis is confirmed cleanly**: the HIGH-vol regime shows a
decisively significant reversal effect at all three horizons (p≤0.0020), materially stronger than the LOW-vol
regime, which is significant only at 5m and fades to a weak continuation lean by 15m. This is a genuinely
informative result on its own — it explains a meaningful part of *why* Phase A screen 1's own unconditioned
result was as strong as it was in development: the effect was substantially concentrated in high-volatility
conditions, not spread evenly. **But this regime-dependence does not survive validation**: the HIGH-vol regime
stays correctly signed (reversal) at all three horizons but clears no significance anywhere (best p=0.375); the
LOW-vol regime flips to a weak continuation lean, also not significant anywhere.

## Classification (Part I §23)

**MARGINAL.** Since no cell in validation clears significance in either regime, this candidate does not pass
both gates in any regime and, per this session's own pre-specified rule, is correctly disqualified from
PROMISING/EXPLORATORY without requiring a year-by-year replication check (reserved for gate-passing
candidates). The result is nonetheless valuable: it adds genuine explanatory texture to the recurring
"2020-2022 regime was unusual" theme already flagged across multiple Phase A/B screens — the reversal effect
specifically concentrated in *high-volatility* days within the development window, and that same high-vol
concentration did not reproduce in validation's own high-vol days. Not escalated, not re-tested with a
different regime-split method (e.g. terciles instead of median, or a different lookback window) in this same
session (Part II §II.7/§15).

## What this adds to the program's own record

This is the first Phase D screen and the first candidate in the program to explicitly test the
magnitude/direction distinction (Part I §6) as a conditioning mechanism rather than a standalone predictor. It
neither rescues nor further damages Phase A screen 1's own MARGINAL classification (which stands unchanged) —
it adds context: the mechanism, such as it is, was genuinely volatility-dependent in the specific window where
it appeared, consistent with (though not proof of) the "high-vol regime → concentrated forced/urgent flow"
mechanism named at the outset, but this dependency itself does not generalize into the validation period.

## Next steps

- This specific regime-conditioning construction (median split, 20-day realized vol, applied to Phase A
  screen 1's own base mechanism) is closed for now.
- A reasonable next Phase D candidate: apply the same volatility-regime conditioning to a genuinely different
  already-tested base mechanism (e.g. Phase B's swing-structure break), or test volatility compression/
  expansion's own directional information more directly, distinct from Phase A screen 4's own compression
  screen. Alternatively, move to Phase E (multi-timeframe) if Phase D is judged sufficiently sampled after one
  more candidate.
