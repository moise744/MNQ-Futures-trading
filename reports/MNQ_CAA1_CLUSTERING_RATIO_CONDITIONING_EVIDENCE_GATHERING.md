# MNQ_CAA1 — Clustering-Ratio Conditioning (A Fresh Mechanism-Inventory Question)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.18)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_caa1_clustering_ratio_conditioning.py`

## 1. Motivation

With Stage 2 work on `MNQ_CAA1` reaching a natural, owner-decision-gated pause (position sizing and overlap risk both characterized, v22.17–v22.18), this screen opens a fresh mechanism-inventory question rather than re-treading the same ground: does the activity-clustering-ratio classifier (v22.1, PROMISING/EXPLORATORY for magnitude, 6/6-year replicated) discriminate `MNQ_CAA1`'s own continuation edge specifically? This is genuinely distinct from both prior uses of the classifier (v22.2, NULL; v22.5, REJECTED), which paired it with the structurally unrelated overnight-level-sweep fade candidate (v21.6) — here it is paired with `MNQ_CAA1` for the first time, motivated by a mechanism-specific story that did not apply to v21.6: `MNQ_CAA1`'s own event is fundamentally *about* volume (a heavy-volume level test that fails to break), making the market's own contemporaneous activity-clustering regime a more directly relevant conditioning variable for this candidate than it was for the sweep-based one.

## 2. Pre-registered hypothesis

Stated before any result was seen: the continuation edge should be **stronger in the HIGH clustering-ratio tercile** (the heavy-volume test occurs during an already bursty, self-exciting activity regime — consistent with genuine ongoing accumulation/distribution, per the book's own near-critical-Hawkes account) **than in the LOW tercile** (the same heavy volume occurs during an otherwise calm, regular period — more consistent with a one-off, isolated absorption event). All three terciles reported regardless of outcome (Part I §12). Explicitly not a rescue of `MNQ_CAA1`, which is already PROMISING/EXPLORATORY on its own unconditioned merits.

## 3. Results

| Block | Tercile | n | mean_signed_ret | p |
|---|---|---|---|---|
| Dev | LOW | 238 | +0.000184 | 0.530 |
| Dev | **MID** | 237 | +0.000439 | **0.0033** |
| Dev | HIGH | 237 | +0.000153 | 0.367 |
| Val | LOW | 232 | +0.000223 | 0.153 |
| Val | **MID** | 232 | +0.000419 | **0.0140** |
| Val | HIGH | 232 | **−0.000088** | 0.827 |

## 4. Interpretation

**The pre-registered hypothesis is contradicted, not merely unconfirmed.** In both blocks, the HIGH clustering-ratio tercile is the *weakest* of the three, not the strongest — in validation it flips sign entirely (a small negative point estimate). This directly opposes the pre-registered ordering.

**A genuinely interesting, but explicitly NOT pre-registered, pattern emerged instead**: the MID tercile clears conventional significance independently in *both* blocks (dev p=0.0033, validation p=0.0140), with a materially larger point estimate than either extreme in both blocks — an inverted-U shape (LOW < MID > HIGH) rather than the monotonic ordering that was hypothesized. **This must be treated with real suspicion precisely because it was not predicted in advance** — it is exactly the kind of "interesting cut discovered after seeing results" pattern Part I §12 warns against treating as evidence. It is disclosed here as an honest observation, not claimed as a finding: before this MID-tercile pattern could be taken seriously, it would need to be independently re-specified as its own pre-registered hypothesis and tested on data not used to discover it — which this report explicitly does not do.

**Classified NULL for the pre-registered hypothesis** (HIGH clustering-ratio does not discriminate a stronger continuation edge — the opposite ordering is closer to what the data shows). This does not alter `MNQ_CAA1`'s own unconditioned Stage 1 classification (PROMISING/EXPLORATORY), which stands unchanged.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
