# Evidence-Gathering: HYG/IEF Credit-Spread Proxy vs. MNQ — Extreme-Subset Artifact, Weak Sign-Consistent Full-Range Signal Not Elevated

**Not a pre-registered hypothesis test.** Resolves (not silently works around) the previously-disclosed HY
credit spread data blocker (0.18) with a free ETF-based proxy — HYG (high-yield bond ETF) vs. IEF (7-10yr
Treasury ETF) relative performance, standing in for the paywalled FRED OAS series. This is a disclosed
substitution, tested on its own terms, not a re-run of the original candidate with the original data.

## 1. The claim and construction

Mechanism (0.6): Gilchrist & Zakrajšek (2012, *American Economic Review*) — credit spreads lead economic
activity and equity market stress; credit market participants price deteriorating conditions before equity
markets fully react. `credit_proxy_chg` = HYG's daily return minus IEF's daily return (negative = credit
underperforming Treasuries = spread-widening direction). 1006 matched days, 2020-2023. Premise confirmed:
same-day correlation with MNQ's own return, r=+0.559, p<0.0001 (expected — credit and equity stress coincide).

## 2. Results, in the order found

**Checks 1-2 (pooled, single-day and 5d-accumulated credit_proxy_chg vs. forward returns at 1/5/20/60d)**:
clean null everywhere, all p>0.16.

**Check 3 (extreme subset — bottom decile of 5d credit deterioration, 20d forward)**: an unplanned "hit,"
mean=+343.21pt vs. baseline +133.30pt, **p=0.0020**.

**Check 4 (regime breakdown, full-range correlation)**: 2020 flat (p=0.987), but **2021/2022/2023 all show a
negative correlation** — the theoretically *correct* sign (worse credit → lower forward returns) — with 2022
individually significant (r=−0.182, p=0.0039).

**This is a direct sign contradiction**: Check 3 says extreme credit deterioration precedes *elevated* forward
returns; Check 4 says (in 3 of 4 years) worse credit deterioration precedes *lower* forward returns. Both
cannot be describing the same real relationship.

**Check 5 (reconciliation)**: the extreme-decile subset is **51 of 100 days from 2020 alone** (the COVID
crash and its immediate aftermath) — the single most extreme, least representative regime in the corpus,
already identified this session as a repeat source of spurious "extreme subset" results (weekend gap, DAX
spillover). Only 28 distinct episodes. The decile gradient across the full `credit_proxy_chg_5d` range shows
**no clean trend**: decile 0 (+346) is high, but decile 4 (+254) is nearly as high, decile 5 drops to near
zero (+11), and there's no monotonic pattern — the same "spike without gradient" signature that closed the
SMH lead-lag candidate.

## 3. Interpretation

**Check 3's extreme-subset result is an artifact of the 2020 COVID-crash-and-rebound regime dominating the
tail** — the deepest credit-deterioration days concentrate in the exact window that was followed by one of the
most powerful V-shaped equity rallies in the corpus, a regime-specific coincidence, not a repeatable
mechanism. **Check 4's full-range, theoretically-correctly-signed correlation is a different, more credible
object** — it went the expected direction in 3 of 4 years, with one individually significant — but is far too
weak and inconsistent (p ranging 0.06-0.99 across years, no correction for the several cuts tried here) to
call supported. It is honestly reported as a genuinely weak, not-yet-dismissible-but-not-actionable signal,
distinct from Check 3's discredited artifact — future work, if any, should start from Check 4's framing
(full-range, theoretically motivated sign) and not Check 3's (extreme-subset, regime-driven, wrong direction).

## 4. Disposition

**Closed. No tradeable finding.** Resolves the HY-credit-spread data blocker's own open question: even with a
usable free proxy, no actionable predictive signal for MNQ was found — the pooled/pre-registered-style checks
are clean nulls, the standout "hit" is a 2020-regime artifact, and the one theoretically-consistent thread
(Check 4) is real but too weak to act on. No variant-budget cost.
