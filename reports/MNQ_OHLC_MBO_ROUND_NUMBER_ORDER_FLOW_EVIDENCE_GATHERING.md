# MNQ — Order Flow at Round-Number Level Crossings (OHLC+MBO) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+MBO` (Part I §3)
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget.
**Script:** `scripts/mnq_mbo_round_number_order_flow_evidence_gathering.py`

## 1. Motivation

Follows up directly on `MNQ_OHLC_VOLUME_ROUND_NUMBER_BARRIER_VARIANT_EVIDENCE_GATHERING.md` (RESEARCH_RULES.md v19.26), which tested raw MNQ volume at round-100 crossings and found the Karpoff (1987)-style "volume confirms breakout" hypothesis **contradicted** (the pure-OHLC screen's own 15-minute development significance was concentrated in *low*-volume breaks, not high-volume). True aggressor-side buy/sell imbalance is a richer measure than raw two-sided volume, which cannot distinguish a level broken by one-sided aggression from one broken by high two-sided churn — this screen tests whether the richer measure tells a different story.

**Mechanism / named loser (Part II §II.6):** a round-number level broken on genuine, one-sided aggressor volume plausibly reflects real conviction pushing through a level known to attract resting orders (barrier-break-acceleration). A level crossed on thin or balanced flow is more consistent with a temporary liquidity gap that reverts (barrier-rejection). Both tested, neither assumed.

## 2. Construction and data advantage

Reuses the round-number crossing detection verbatim from the original Phase B screen, and the order-flow-agreement construction pattern from the swing-break screen (v20.2). **Both blocks use real intrabar OHLC** — 2020 from the genuine Databento corpus, 2026 from the already-built true-OHLC MBO reconstruction (`flow_2026_true_ohlc.parquet`, built for the v20.2 replication) — a materially cleaner two-period comparison than the v20.1 raw-OFI screen's own close-only 2026 proxy. Same disclosed MBO coverage gap (2020 + Jan–May 2026 only, not a matched dev/validation split).

## 3. Results

### 2020 (4,906 crossings)

| Horizon | n | r | Direction | p |
|---|---|---|---|---|
| 5m | 4,903 | -0.0034 | rejection | 0.7387 |
| 10m | 4,903 | -0.0047 | rejection | 0.7373 |
| 15m | 4,903 | -0.0043 | rejection | 0.7360 |

### 2026 Jan–May (3,601 crossings)

| Horizon | n | r | Direction | p |
|---|---|---|---|---|
| 5m | 3,599 | +0.0166 | acceleration | 0.2687 |
| 10m | 3,599 | +0.0083 | acceleration | 0.4833 |
| 15m | 3,599 | -0.0008 | rejection | 0.9087 |

## 4. Interpretation

No cell reaches significance in either block (best p=0.269). The sign is inconsistent between periods — 2020 leans weakly toward rejection at all three horizons; 2026 leans weakly toward acceleration at 5m/10m before flipping to rejection at 15m. Point estimates are small throughout (|r| ≤ 0.017).

**Classification: NULL.** A cleaner, more decisive null than several other findings this session — not merely non-significant but genuinely small and inconsistently signed. True order flow does not explain round-number crossing outcomes any better than the earlier volume-only test did; if anything, this reinforces that round-number crossings on MNQ carry little detectable directional information from the flow accompanying them, at least in the two periods this MBO corpus currently makes available.

## 5. Session status

**Eight distinct MBO/options-involving combinations now tested this cycle** (v20.1–v20.6, v20.10, and this one), with a consistent NULL/MARGINAL/REJECTED record throughout — no candidate reaching SUPPORTED or genuinely replicated PROMISING/EXPLORATORY status.
