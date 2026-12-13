# XAU/USD Phase 5 — Hypothesis H30 Pre-Registration: Pre/Post-NFP Volatility Regime

**Track:** XAU/USD. **Phase:** 5 — a generalization check on H12's own construction (RESEARCH_RULES.md 0.19: same
statistical machinery, a genuinely different scheduled-event mechanism), not a new mechanism family from
scratch, but testing whether H12's single strongest result in the track is FOMC-specific or reflects a general
scheduled-macro-information-arrival phenomenon. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).
Requires new data acquisition (BLS Employment Situation release calendar), fully disclosed below.

## 1. Source, mechanism, and named loser

H12 found gold's realized volatility genuinely, decisively compresses in the hour before and expands in the
hour after a scheduled FOMC statement (p=0.0000, the single strongest statistical result in this track to
date). The underlying mechanism — market participants withdraw from active price discovery ahead of a known,
scheduled information event (compressing realized volatility as liquidity/participation thins), then
information is rapidly incorporated once the event resolves (expanding volatility) — is not inherently specific
to central-bank policy decisions. The US monthly Employment Situation report ("non-farm payrolls," NFP),
released at a fixed 8:30am ET time on a scheduled date, is one of the most closely watched scheduled
macro-data releases for USD-denominated assets, widely cited (financial media, practitioner literature) as a
comparably high-impact scheduled event. Testing whether the same compression/expansion pattern appears around
NFP is a genuine test of whether H12's mechanism generalizes beyond monetary-policy events specifically to
scheduled-information-arrival events more broadly — informative either way, not a search for a second FOMC-like
result to pad the count.

**Named loser**: identical in kind to H12 — participants who maintain active positions through a known,
scheduled information-arrival window, versus those who reduce exposure beforehand and re-enter after the
initial repricing.

## 2. Data acquisition — genuinely new, fully disclosed (RESEARCH_RULES.md 0.18)

Built `data/external_macro/nfp_release_dates.csv` (180 monthly observations, 2004-01 → 2018-12) via
`scripts/download_nfp_calendar.py`, using BLS's own historical release-date archive. **Two real, disclosed
blockers hit and resolved, not silently worked around**: BLS's bulk historical PDF
(`bls.gov/bls/histreleasedates.pdf`) only covers 2000 and earlier; BLS's per-year schedule PDFs
(`bls<year>sched.pdf`) exist for 2004–2008 only (confirmed by direct attempt), and every BLS `.htm` index page
tried returned HTTP 403 (BLS's own bot-protection appears to block non-browser requests to HTML pages
specifically). **Resolution**: BLS also publishes each individual monthly release as an archived PDF at a
predictable URL (`bls.gov/news.release/archives/empsit_<MMDDYYYY>.pdf`, confirmed reachable directly); the
script probes candidate dates (first Fridays, extended through day 25 to catch non-standard delays) via
lightweight HEAD requests and records the exact date that returns HTTP 200 — **180 of 180 requested months
found**, i.e. ground truth, not an assumed "always first Friday" rule. This mattered concretely: the script
correctly found the real, documented release date of **2013-10-22** for the September 2013 report (delayed
~2.5 weeks by the October 2013 US government shutdown) rather than the "first Friday" default of 2013-10-04 a
naive rule would have used — a genuine data-quality catch, not a hypothetical one.

## 3. Construction — frozen, no parameter search, identical machinery to H12 with shifted windows

1. Convert corpus timestamps to `America/New_York` local time (`engine.xauusd_corpus.to_session_time`).
2. `pre_vol[day]` = std of 1-minute log returns within **07:30–08:30 ET** (the hour immediately before the
   8:30am ET NFP release).
3. `post_vol[day]` = std of 1-minute log returns within **08:30–09:30 ET** (the hour immediately after).
4. `diff[day] = post_vol[day] - pre_vol[day]`, computed for every weekday in the sample (identical to H12's
   `window_vol` helper, reused as-is with different hour bounds).
5. `is_nfp[day]` = whether `day` is in the NFP release calendar (Section 2).

## 4. Sample period

**2008-01-01 → 2018-12-31** — matching H12's own established convention on this corpus (Phase 2's documented
pre-2008 liquidity-ramp finding), a subset of the full 2004–2018 NFP calendar built.

## 5. Statistical test and decision rule — identical to H12

**Gate 1**: difference-in-differences — `block_bootstrap_difference(diff on NFP days, diff on non-NFP
weekdays, block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0)`. Requires **both** p<0.05 **and** a
positive point estimate (compression-then-expansion confirmed).

**No Category B/C classification is possible for this hypothesis, stated upfront exactly as H12's own
pre-registration did**: a volatility-regime fact, even if confirmed, is not itself a directional trading edge
without options data this project does not own to actually monetize a volatility view. If Gate 1 passes, the
disposition is **"supported, descriptive only"** (RESEARCH_RULES.md 0.17 — not classified A/B/C), identical framing to
H12.

**DSR check mandatory**, against the full cumulative trial population (30 trials once logged) — though, as with
H12, a volatility-regime finding's DSR is reported for completeness/consistency, not because it could change an
already-non-tradable descriptive classification.

## 6. Variant-budget logging

`hypothesis_id="XAU_H30_nfp_vol_regime"`, phase 5, trial 30 of the declared 50.

## 7. What this result would and would not mean

A confirmed result would suggest H12's mechanism is a general scheduled-information-arrival phenomenon, not
FOMC-specific — informative for how future scheduled-event hypotheses in this track should be framed, but does
not itself change either finding's non-tradable (no options data) status. A null result would suggest the
effect is more specific to monetary-policy decisions (a smaller, more concentrated event population) than to
NFP's broader, more routinely-anticipated macro-data-release format — also informative, not a failure to
"confirm what should obviously be true."
