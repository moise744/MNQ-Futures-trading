# MNQ Repeated Breakout Attempts at the Prior-Day Level — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.322+)
**Status:** Track B, fresh mechanism-inventory screen. Budget-free Discovery-phase, no variant budget consumed. **A genuine, decisively-replicated probability asymmetry — NULL for a tradable directional edge.**

## 1. Motivation and pre-registration

Distinct from every prior level-based screen (which measured either the fade reaction at a single first touch, `MNQ_CAA1`'s own absorption mechanism, or fade-reaction *magnitude* bucketed by same-day touch number, level fatigue v22.109/repeated-level-tests v22.318, both NULL): this screen asks whether the **ATTEMPT NUMBER** itself (1st vs. 2nd+ genuine same-day breakout attempt at the prior RTH day's own high/low) predicts whether that specific attempt **succeeds** (holds beyond the level ≥15 minutes) or **fails** (reclaimed within that window) — a level-attrition question, not a fade-magnitude question. **Pre-registered**: WEAKENING (a level already defended once still has resting liquidity — 2nd+ attempts fail MORE) vs. STRENGTHENING (each attempt consumes defending liquidity — 2nd+ attempts succeed MORE), both tested with equal seriousness.

## 2. Construction

`scripts/mnq_repeated_breakout_attempts_evidence_gathering.py`. Reuses the prior-RTH-day-level infrastructure from `MNQ_CAA1`'s own sibling screen (v21.3) verbatim. An attempt begins the first bar closing beyond the level after having been on the origin side; it resolves as SUCCESS if price does not close back on the origin side for 15 minutes, else FAIL. Fully causal — attempt number is known at the trigger bar itself.

## 3. Result — success-rate discrimination (genuine, decisive, well-replicated)

| Block | 1st attempt success rate | 2nd+ attempt success rate |
|---|---|---|
| Dev | 46.4% (n=750, CI includes 50%) | **27.5%** (n=2,698, CI [0.260, 0.290], excludes 50%) |
| Validation | 49.0% (n=735, CI includes 50%) | **26.4%** (n=2,694, CI [0.247, 0.282], excludes 50%) |

**The WEAKENING account is decisively confirmed, the STRENGTHENING account decisively rejected**: 2nd+ attempts fail significantly more often than chance and materially more often than 1st attempts, with an almost identical magnitude in both blocks (27.5% vs. 26.4%) — one of the cleanest cross-block replications this program has produced for a probability claim. This is real, valuable Discovery-phase knowledge: once a level has already repelled one attempt today, a further attempt is roughly 3-in-4 likely to fail again, not merely as likely as the first.

## 4. Result — does this asymmetry translate into a tradable edge?

The screen's own original "forward return | SUCCESS" analysis is **tautological by construction** and explicitly disclosed as such, not reported as a finding: SUCCESS is defined as holding beyond the level for the same 15-minute window the forward-return horizons measure, so a positive continuation-signed return there is close to definitional — the identical forward-scan-confirmation trap already documented and fixed once in this program (v22.260, `feedback_forward_scan_confirmation_causality`).

A genuinely causal, **unconditional** follow-up (`scripts/mnq_repeated_breakout_attempts_unconditional_fade.py`) fades every attempt at its own onset — before the outcome is known — and measures forward return at 5/10/15/30m without conditioning on success or failure:

| Block | Bucket | Best/closest cell |
|---|---|---|
| Dev | 1st attempt | 5m p=0.0693 (fade wins, near-miss) |
| Dev | 2nd+ attempt | all 4 horizons essentially exactly zero, p≥0.40 |
| Validation | 1st attempt | all 4 horizons essentially exactly zero, p≥0.29 |
| Validation | 2nd+ attempt | 30m p=0.1187 (fade wins, weak) |

**No cell in either block, either bucket, approaches significance.** Despite the decisively real and replicated 73-74% failure rate of 2nd+ attempts, an unconditional fade bet at the attempt's own onset shows no detectable average forward-return edge anywhere.

## 5. Interpretation

A clean, economically instructive example of the program's own standing discipline that a win-rate (or here, a success-rate) asymmetry alone is never sufficient (RESEARCH_RULES.md §14) — the higher failure frequency of 2nd+ attempts is evidently offset by the magnitude of the rarer successes (when a 2nd+ attempt does succeed, it apparently moves further, consistent with the same market-behavior story already invoked for the absorption→continuation mechanism behind `MNQ_CAA1`: a level tested and broken after already surviving one defense reflects a more decisive, better-informed push). This is fully consistent with the book's own competitive-liquidity-erosion account (v22.0) — a probability structure this clean and mechanically legible is exactly the kind of pattern competitive market participants should already be pricing into move size, netting the unconditional expectancy back toward zero.

## 6. Classification

**NULL for a tradable unconditional directional edge.** The underlying success-rate asymmetry is genuine, decisively confirmed, and well-replicated Discovery-phase knowledge, preserved as valid research (RESEARCH_RULES.md §23 — never delete a null finding) but does not itself constitute a discovery per §26 (a real statistical structure that fails to translate into forward-return significance at any tested cut is not a discovery).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
