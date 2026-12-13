# Audit of RESEARCH_RULES.md v22.534 and rebuild map to v23.0 (2026-09-30)

**Why:** owner Master Directive (2026-09-30) asks for a rebuild of the research operating system. It should maximise discovery AND rigour, specialise on MNQ, and be one coherent rule set with no accumulated contradictions.

**Old file:** archived verbatim at `reports/archive/RULES_v22_534_FINAL_BEFORE_V23_REBUILD_ARCHIVE.md` (466 lines, 167 kB, incl. revision rows v22.473-534). The earlier log is at `reports/archive/RULES_v22_472_FULL_WITH_REVISION_LOG_ARCHIVE.md`. Nothing is deleted.

**Note:** the directive text was truncated at "Step 7 — Rewrite the entire CL…". Everything after that point was not received.

---

## Step 1-2. Rule-by-rule map (KEEP / MODIFY / REMOVE / REPLACE / ADD)

| Old rule (location) | Decision | New location / reason |
|---|---|---|
| No lookahead, forward-only features (II.10, §17) | **KEEP**, expanded to six leakage levels | v23 §4, §5 (feature, dataset, revision, selection, research-process, execution leakage) |
| Point-in-time for external data (implicit: FRED/COT notes, ARLB1 lesson) | **MODIFY** into an explicit first-known-timestamp rule plus an availability ledger | v23 §5; `reports/ledgers/INFORMATION_AVAILABILITY_LEDGER.md` |
| Data-quality checks: timezone library, rolls, DST (§18, II.3) | **KEEP** | v23 §6 |
| Costs and execution realism (§17, II.3-II.4) | **KEEP**, add latency/fill-model definitions | v23 §19 |
| Two-gate DEV 2020-22 / VAL 2023-25 (§10) | **REPLACE**. VAL 2023-25 has been inspected by hundreds of screens and is no longer untouched | v23 §11-12: discovery = all 2020-25; sealed sets = forward data, 2026 per-candidate seal, 2012-19 independent era; Seal Ledger |
| Split-sample check before calling a pooled result encouraging (§10, II.7) | **KEEP** as a discovery-stage screen, not as confirmation | v23 §9 |
| Replication, robustness, threshold-artifact (§11, II.7) | **KEEP**; robustness tests the idea, not one parameter | v23 §17 |
| Multiple testing, PSR/DSR/PBO/CPCV, bets (§12, §14, II.5) | **MODIFY** into two universes (discovery vs confirmation) with explicit selection-effect accounting | v23 §13 |
| Variant budget 60 per instrument (II.13, Part III) | **MODIFY**: becomes the Confirmation Ledger (formal one-shot tests only); discovery is unbudgeted but fully logged | v23 §13, §25 |
| "Theory before statistics" (II.5 last bullet) | **REPLACE** with theory-guided plus structured anomaly discovery (anomalies carry a higher confirmation burden) | v23 §8 |
| "Name the loser" as a gate (II.6, §13) | **MODIFY**: mechanism investigation stages A-E; unresolved mechanism = a status, not NULL | v23 §15 |
| Fixed horizon menu 1-60 min (§7) | **REPLACE** with natural-horizon discovery (seconds → multi-session) | v23 §10 |
| Question A/B/C magnitude/direction/tradability (§6) | **KEEP**, merged into Levels 1-3 plus conclusions A-E | v23 §3, §14 |
| Economic materiality ≠ raw magnitude; 7-question list (§6, §15) | **KEEP** | v23 §14, §16 |
| MAE/MFE central (§15) | **KEEP**, expand (time-to-MFE/MAE, target hit rates) | v23 §16 |
| Raw edge before entry research; no filter rescue (II.2, §12) | **MODIFY**: STATE → EVENT → REACTION → TIMING → ENTRY → RISK → EXIT; a reaction can be the edge. The no-rescue rule stays | v23 §9, §18 |
| Scalp conversion pipeline (§16) | **MERGE** into strategy engineering | v23 §18 |
| Discovery/Validation separation (II.12, §9) | **KEEP**, strengthened into four layers | v23 §7 |
| Candidate freeze (§9) | **KEEP**, expand the freeze record | v23 §11 |
| Classification taxonomy of 7 (§23) | **REPLACE** with 15 statuses incl. MECHANISM UNRESOLVED, UNDERPOWERED, DATA-LIMITED, EXECUTION-LIMITED, OBJECTIVE-INCOMPATIBLE | v23 §24 |
| Capital-neutral discovery; stages 1-3 (II.1, II.9) | **KEEP** | v23 §21-22 |
| No martingale / revenge sizing / averaging down (II.1) | **KEEP** (Tier 1) | v23 §4 |
| Monthly consistency: zero-tolerance, then relaxed (§6) | **MODIFY**: a tracked metric, never an existence gate | v23 §23 |
| No portfolio-level overfitting (§22) | **KEEP** | v23 §23 |
| Year-by-year, regime analysis (§11, §20) | **KEEP**; conditional edges legitimate | v23 §17 |
| ML only as a discovery tool; MDI/MDA/SFI/PCA (§8, II.5) | **KEEP** | v23 §8 |
| Data scope: MBO in scope (§3 v20.0) → deprioritised (v21.2) → reopened for Track B (v22.324) → owner "no MBO" (2026-09-28) | **REPLACE** one rule: MBO is in the information inventory; active use is currently **paused by owner instruction**; coverage map kept; forward collection recommended | v23 §6, §28 (collision C1) |
| XAU/USD as co-equal Track B (§2, §22, Part III) | **MODIFY**: MNQ specialisation; XAU/USD secondary, only with a documented reason | v23 §1 |
| Cross-asset independence (§22) | **KEEP** for secondary instruments | v23 §1 |
| No overnight exposure in final deployment (§2) | **KEEP**; longer-horizon effects may feed intraday state | v23 §1, §10 |
| Session/timezone handling (§19, II.3) | **KEEP** | v23 §6 |
| News bounded role (§20) | **REPLACE** with news-as-stream, point-in-time | v23 §5, Branch G |
| Selectivity (§21) | **KEEP** (one line) | v23 §18 |
| Research order phases A-G, many "standing directives" v21.0/v22.233/v22.385/v22.408 (§25) | **REMOVE** as sequencing. Evidence is retained in ledgers. REPLACE with information-value prioritisation and a research tree | v23 §26-27 |
| CAA1/ARLB1 frozen (§25 v22.233) | **KEEP** CAA1 frozen as the CONTROL; ARLB1 = ARTIFACT | v23 §2, Candidate Ledger |
| Source hierarchy (II.11) | **KEEP** | v23 §6 |
| Engineering standards, research-live parity (II.8, II.10) | **KEEP** | v23 §20 |
| Reopening policy (II.13) | **KEEP**, simplified | v23 §25 |
| Session-start protocol (Part V) | **KEEP**, updated | v23 §29 |
| Communication standards, 5 claim types (Part VI) | **KEEP** | v23 §30 |
| Revision log in-file (~1 MB, archived) | **MODIFY**: slim log, newest rows only; full history archived | v23 end |
| "What counts as a discovery" (§26) | **KEEP**, merged into conclusions A-E and final deployment criteria | v23 §3, §22 |
| — | **ADD**: Information-layer inventory (branches A-L) | v23 §6 |
| — | **ADD**: Null, Artifact, Candidate (Promising/Unresolved), Seal and Information-Availability ledgers | `reports/ledgers/` |
| — | **ADD**: "What are we missing?" review at milestones | v23 §27 |
| — | **ADD**: precedence tiers 1-5 | v23 §0 |
| — | **ADD**: research-process leakage rule (inspected validation cannot be called untouched) | v23 §4, §12 |
| — | **ADD**: conclusions A-E (no edge / objective-incompatible / not executable / tradable / multiple) | v23 §3 |

## Step 3. Contradictions and instruction collisions found

| # | Collision | Resolution in v23 |
|---|---|---|
| C1 | MBO: "fully in scope and encouraged" (v20.0) vs "deprioritised" (v21.2) vs "use what you want" (v22.324) vs owner "avoid using MBO" (2026-09-28, repeated) vs Master Directive "do not abandon MBO" (2026-09-30) | MBO stays in the inventory with a coverage map. **Active MBO research is paused until the owner explicitly lifts the 2026-09-28 instruction.** Flagged to owner |
| C2 | "Validation untouched" (§9, §10) vs actual practice: DEV/VAL 2023-25 reused for 500+ screens | 2023-25 is re-labelled **inspected**. New sealed-set hierarchy and Seal Ledger |
| C3 | Monthly consistency "zero losing months required" vs relaxed vs "win every month" (owner aspiration 2026-09-28) | Metric, not gate; aspiration recorded; portfolio-overfitting ban kept |
| C4 | Options/volatility "only a conditioning variable" (§19 old wording) vs "full primary input" (§3) | Single rule: any layer may be primary; the magnitude ≠ direction discipline holds |
| C5 | Fixed horizon menu (§7) vs "discover the natural horizon" (§7 last sentence) | Natural horizon governs; the menu is only an engineering checkpoint |
| C6 | "Theory before statistics" (II.5) vs owner "be dynamic / let data surface structure" (§0) and ML workflow (§8) | Two legitimate discovery modes; anomalies carry a higher confirmation burden |
| C7 | XAU/USD co-equal track (§2) vs owner "MNQ only" (2026-09-28) and directive §1 | MNQ primary; XAU secondary with a documented reason |
| C8 | Variant budget "consumed only at Gate 2" vs hundreds of unbudgeted exploratory screens feeding promotions | Two statistical universes; discovery-family size must be reported at confirmation (DSR/selection correction) |
| C9 | "Name the loser" required before an edge (II.6) vs empirical candidates held as PROMISING | Mechanism investigation is a stage; MECHANISM UNRESOLVED status |
| C10 | Several overlapping "standing directives" in §25 (v21.0, v22.233, v22.385, v22.408) with different research orders | Replaced by one prioritisation rule (information value) and the research tree |

## Step 4. Discovery restrictions that could make us miss a real MNQ edge
1. **OHLC(+volume) lock-in.** 340+ Track B screens stayed in one information layer (v22.324 scope), although §0 itself says prior validated edges came from order flow, options and positioning.
2. **Fixed horizons** (1-60 min menu). The only surviving MNQ effects (capitulation family, Monday-RTH, EARN) are hour-to-session scale.
3. **A mechanism required before testing.** This suppresses anomaly discovery.
4. **Unconditional-first testing.** "Raw edge must be credible before conditioning" blocks STATE × EVENT × REACTION edges whose unconditional mean is ~0.
5. **Binary NULL labelling of underpowered or rare events** (FOMC n≈24/block, EARN n≈25/block). These were closed instead of marked UNDERPOWERED.
6. **Validation reuse** making every later candidate look "failed-to-replicate" or "flattered", i.e. noise in both directions.
7. **MBO pause** (owner decision; documented, not overridden).
8. **Free-data bias.** Research followed what was free (Dukascopy CFDs, Yahoo before its ban) rather than what is informative (NQ/ES futures ticks, options chains, breadth).
9. **Scalp framing.** Hour/session edges were labelled "not scalps" and deprioritised instead of harvested intraday.

## Step 5. Integrity rules that remain untouched (Tier 1)
- No lookahead at any of the six levels.
- First-known-timestamp rule; timezone discipline; data-quality report before trusting a dataset.
- Realistic costs, fills and latency; no perfect exits; no hindsight limit fills.
- Candidate freeze; a changed rule is a new candidate.
- Sealed confirmation; inspected data is never called untouched.
- No martingale, revenge sizing or averaging down; no portfolio-level overfitting.
- Reproducibility (IDs, data/code versions); every null and artifact logged; nothing deleted.
- Research-live parity (one decision function); owner instructions on data use (MBO pause, Yahoo ban) until the owner changes them.

## Step 6. New architecture (summary; full text in RESEARCH_RULES.md v23.0)
- **Precedence:** Tier 1 integrity > Tier 2 discovery > Tier 3 confirmation > Tier 4 engineering > Tier 5 deployment.
- **Four layers:** Discovery → Candidate selection → Sealed confirmation → Strategy engineering (then deployment).
- **Two statistical universes:** discovery log (unbounded, exploratory) and confirmation ledger (budgeted, one-shot, selection-adjusted).
- **Research tree:** branches A-L by information layer, prioritised by information value (§27 scoring), plus a milestone "What are we missing?" review.
- **Conclusions A-E** are always reported separately.

## Lost-principles check (directive §78)

| Principle | v23 location |
|---|---|
| No lookahead | §4 |
| Point-in-time | §5 |
| Dev/validation separation | §7, §11-12 |
| Cost realism | §19 |
| MAE/MFE | §16 |
| Robustness | §17 |
| Reproducibility | §25 |
| Null ledger / artifact ledger | §25, `reports/ledgers/` |
| Candidate freeze | §11 |
| Execution realism | §19 |
| Risk controls; no martingale / revenge sizing | §4, §21 |
| No cherry-picking | §4 |
| Year-by-year / regime analysis | §17 |
| Monthly distribution | §23 |
| Capital-neutral discovery | §22 |
| MNQ specialisation | §1 |
| Richer information sources | §6 |
| MBO | §6 (paused) |
| Options / volatility | §6 |
| Market internals / cross-market | §6 |
| Events / news | §5, §6 |
| Macro / COT-positioning | §5, §6 |
| Data quality | §6 |

All ✔.


---

# Addendum (v23.2, 2026-09-30): the complete directive (§1-84, Steps 1-12) re-read

The first rebuild (v23.0) was made from a copy truncated at Step 7. After the full directive arrived it was re-read section by section, and RESEARCH_RULES.md was rewritten again as **v23.2**. Section numbers in the table above refer to v23.0; the v23.2 structure follows directive §75 (sections 1-35 of RESEARCH_RULES.md, plus §0 precedence).

## Gaps found in v23.0 and fixed in v23.2
| Directive § | Gap in v23.0 | v23.2 fix (RESEARCH_RULES.md §) |
|---|---|---|
| 75 | Structure did not follow the 35-section list; no explicit Definitions, Falsification, Structured-anomaly or Deployment-criteria sections | Re-organised; §9, §18, §31, §33 added |
| 13 vs 32 | Information-layer letters (A-L) conflated with research-branch letters (A-L) | §7 separates layers from branches with a mapping |
| 13D | MBO recorded only as "paused" | Full coverage map: available 2020 + 2026 Jan-May; unavailable 2021-25; alternatives; partial validation; forward collection (§7) |
| 14 | Economic-calendar fields incomplete | Scheduled vs actual time, consensus, previous, first print, revisions (§5) |
| 15 | Availability-ledger columns missing retrieval/revision timestamps, survivorship | Ledger columns extended |
| 16-17 | News-stream representations; "artificial perfect history" list | §5 |
| 18 | Market-state families not listed | §8 |
| 35, 66, 67 | Data-quality list, CME Central time, premarket/midday/settlement incomplete | §6 |
| 43 | Multiple evidence types | §8 |
| 51, 58-59 | Profit never overrides risk; no tuning for either answer | §2, §0 |
| 54 | "Monthly consistency is the primary portfolio metric" leaned toward forcing monthly profit | §25 reworded: a tracked metric; the objective is positive EV with controlled downside |
| 62 | Past validated edges as research clues | §17, §29 |
| 65 | Automated PIT tests not implemented | `engine/pit.py` + `tests/test_point_in_time.py` (5 pass) |
| 84 | Final philosophy | Header |

## Step 8. Internal consistency check
- One rule per issue. Taxonomy, conclusions A-E, Levels 1-3 and the layer/branch letters are each defined once (§33, §2, §7).
- Costs are defined once (§20). The sealed-set rules live in one place (§13); the statistical rules in one place (§14).
- Owner instructions appear once (§3) and in the Tier-1 list.
- Cross-references checked: §0 ↔ §4; §8 ↔ §13 (discovery never touches sealed data); §11 ↔ §14 (family size carried to DSR); §26 ↔ ledger files present.

## Step 9. Operational for an AI researcher
- The decision tree (§34) gives the path for any idea.
- The session protocol (§35) and ledgers give state.
- PIT helpers give the code path.
- The loop prompt was updated to follow v23 (layers, ledgers, sealed data, taxonomy).

## Step 10. Nothing-lost audit (v23.2 vs v22.534)
| Principle | v23.2 § | Principle | v23.2 § |
|---|---|---|---|
| No lookahead | 4 | Point-in-time | 5 |
| Dev/validation separation | 8, 13 | Cost realism | 20 |
| MAE/MFE | 16 | Robustness | 19 |
| Reproducibility | 28 | Null ledger / artifact ledger | 26-28 |
| Candidate freeze | 12 | Execution realism | 20 |
| Risk controls | 22 | No martingale / revenge sizing | 4, 23 |
| No cherry-picking | 4 | Year-by-year | 19 |
| Regimes | 19 | Monthly tracking | 25 |
| Capital-neutral discovery | 25 | MNQ specialisation | 3 |
| Richer sources | 7, 29 | MBO / options / volatility | 7 |
| Internals / cross-market / events | 7 | Macro / news / COT | 5, 7 |
| Data quality | 6 | Bets unit, PSR/DSR/PBO/CPCV | 14 |
| Placebo single-year calibration | 8 | Research-live parity | 4 |
| Boundary-case verification | 35 | Source hierarchy | 6 |
| No portfolio overfitting | 4, 24 | Intraday-only deployment | 3 |
| Selectivity | 21 | Classification of claims | 32 |

Nothing lost.

## Step 11. Could v23 still suppress discovery of a genuinely novel MNQ edge? Found and fixed:
1. **Sealed-data scarcity.** S2 is 5 months and S3 is RTH-only CFD data, so many true candidates could never be "confirmed" → false negatives. **Fix:** a VALIDATION PENDING / UNDERPOWERED path instead of NULL, forward S1 accumulation, and acquisition of an independent futures era listed as priority work (§13, §29).
2. **Multiplicity-corrected p used at candidate selection** would kill real effects inside large families. **Fix:** selection uses effect size, stability and path; correction is applied at confirmation, where DSR carries the family size (§11, §14).
3. **Null Ledger "exhausted" families blocking new angles. Fix:** exhaustion is per information layer; a new layer, state or interaction declared in advance reopens the family as a new candidate (§28).
4. **One fixed cost (1.5 pt) penalising maker/limit strategies. Fix:** costs are specific to the execution model, with modelled adverse selection (§20).
5. **Anomaly burden too high** (α ≤ .01 on tiny sets). **Fix:** the alternative route of two independent sealed confirmations, plus UNDERPOWERED status (§14).
6. **The MBO pause is still a suppressor.** It is an owner instruction, so it stays, but it is documented as the highest-information-value paused layer, with forward collection recommended (§7, §29). **Owner decision needed.**
7. **Horizon lock-in and unconditional-first testing:** already removed (§10, §8).

## Step 12. Could v23 let us fool ourselves? Found and fixed:
1. **S2 contamination through families.** v22.5xx discovery screens printed 2026 columns, so S2 is effectively inspected for those families. **Fix:** discovery may never compute on sealed data; contamination propagates to descendants; Seal Ledger updated (§8, §13).
2. **Shared forward data (S1).** Many candidates tested on the same forward months → multiplicity. **Fix:** α split across candidates sharing a set (§14).
3. **Optional stopping in paper/live monitoring. Fix:** a pre-specified sequential rule and pre-defined kill switches (§14, §31).
4. **Forking paths in construction choices. Fix:** declared families; the freeze record includes the feature version and code hash; falsification tests fixed at freeze (§12, §18).
5. **Proxy data (broker CFDs) presented as equal evidence. Fix:** S3 labelled weaker; broker data labelled in reports (§13, §32).
6. **Portfolio-level selection among many candidates. Fix:** only independently confirmed candidates enter the book; filling losing months is an outcome, never a criterion (§4, §24).
7. **Mechanism stories invented after the fact. Fix:** a mechanism must make testable predictions (stage E); unresolved mechanisms need two sealed confirmations (§17).
8. **Gross-vs-net p-value confusion** (happened at v22.517). **Fix:** profitability p-values on net returns of the frozen rule (§4.6).


---

# Addendum 2 (v23.3, 2026-09-30): the owner's "recheck and reverify" pass

**Method:**
- A mechanical check, `scripts/verify_rules_against_directive.py`: 151 directive items plus 11 audit steps, each as required phrases.
- A full read-through for semantics and consistency.
- An automated cross-reference resolver.

**Found and fixed:**
1. **Regression.** The Levels 1-3 definitions (signal detected / robust phenomenon / tradable strategy) and "only Level 3 is deployable" were in v23.0 but lost in the v23.2 restructure. Restored in §2.
2. **Omissions.** The directive's six framework aims; "causal availability"; nonlinear relationships and the full §3 discovery-universe list; "test options, don't exclude them for convenience"; the news → reaction → failure/continuation → entry chain.
3. **Wrong cross-references after renumbering:** §3→§10; §4→§20; §8 layer table → §20-25, §31; §30 manufacturing check → the Step 12 audit.
4. **Status consistency.**
   - SUPPORTED = sealed pass; ROBUST = SUPPORTED + robustness = Level 2.
   - VALIDATION PENDING = a reason under PROMISING / UNRESOLVED.
   - STATISTICALLY INTERESTING / MECHANISM UNRESOLVED = status MECHANISM UNRESOLVED.
5. **Contradiction.** §3 said "B for scalping" while CAA1 (a scalp) is pending. Now: no conclusion D is established yet; CAA1 and the capitulation family are Level 1, VALIDATION PENDING.
6. **Missing explicit statements:** "discovery period fully available"; "avoid uncontrolled combinatorial mining"; "no confirmation leakage" in interactions; first-print vintage for revised FRED series; the XAU confirmation ledger path.
7. **Unverified fact flagged:** the CME settlement window is marked "verify against the CME spec".
8. **Candidate ledger levels corrected.** CAA1/D2N were "Level 2" on inspected data; under v23 they are Level 1.
9. **The verifier is now standing practice:** RESEARCH_RULES.md §35 requires running it after every edit.

**Result:** 162/162 items present; all 43 § references resolve (two are labelled directive references); pytest 294 passed.

**Limits of this check (honest):**
- The phrase check proves presence, not correctness. Correctness came from the manual read.
- The directive's intent ("never manufacture / never prevent") cannot be verified mechanically. The Step 11/12 audits address it and should be repeated at each milestone (§30).


---

# Addendum 3 (v23.4, 2026-09-30): third recheck, in both directions

**Method (new in this pass):**
1. The directive is saved verbatim as `reports/MASTER_DIRECTIVE_2026-09-30.md`.
2. `scripts/verify_directive_bullets.py` extracts all 1,360 lines and items of the directive and flags any whose content words are absent from RESEARCH_RULES.md. All 221 flags were read by hand; most were filler words.
3. `scripts/verify_rules_against_directive.py` gained 31 **OLD-rule** groups drawn from the archived v22.534 Parts I-VI. This is the reverse-direction check that the earlier Step 10 lacked.

**Real gaps from the directive bullets (fixed):**
- incremental predictive value / correlation ≠ causation (§13G);
- market-wide participation (§13H);
- reconstruct the actual announcement (§14);
- no unlimited post-hoc optimisation (§19);
- the robustness goal sentence (§29);
- the candle/MA/breakout/threshold line (§34);
- candidates need not satisfy "ten conditions" (§59);
- exits definable at the exit decision (§70);
- "day" meaning across datasets (§67);
- queue dynamics and microstructure reactions (§13D).

**Real losses from the OLD framework (restored). The earlier Step 10 checked the directive's 31-item list only and missed these:**
- II.7 named-bias checklist in full;
- II.3 data-choice rules and data-layer dependency labels;
- II.4 order-type neutrality and the fill bracket;
- II.5 hyperparameter CV, trial return series, structural-change-as-variant, MDI/MDA semantics;
- old §10 validation-only-pass suspicion;
- old §11 replication > optimisation;
- old §12 no significance chasing;
- old §14 win-rate caveat;
- old §26 not-a-discovery list;
- II.1 stop-closer caveat;
- II.2 entry-filter rescue red flag and trailing-vs-fixed testing;
- old §2 no parameter inheritance;
- archived-program resumption;
- II.8 engineering standards;
- II.9 operational readiness;
- II.13 governance and reopening reasons;
- II.14 continuous improvement;
- Part IV keep searching.

**Result:** 182/182 phrase items (incl. 31 OLD-rule groups) + 11 audit steps; all § references resolve; pytest 294 passed.

**Remaining limits (stated honestly):**
- Automated checks prove presence, not correctness; correctness rests on the manual reads.
- Old-framework rules that were deliberately REPLACED (e.g. the DEV/VAL two-gate by sealed sets, "theory before statistics" by two discovery modes, the fixed horizon menu by natural horizons) are intentionally absent in their old form. Their replacements are mapped in the Step 1-2 table.


---

# Addendum 4 (v23.7, 2026-09-30): owner decision on the historical dataset

**Owner decision:** "For the historical MNQ research, we can make OHLCV/bar data the primary historical dataset instead of MBO."

**Effect:** collision **C1** (MBO in scope vs deprioritised vs avoid vs "do not abandon") is resolved.
- The primary historical dataset is OHLCV bars.
- MBO is not used historically.
- MBO stays fully mapped per directive §13D, as a documented choice rather than a blind spot.

**Step 11 implication (discovery suppression):** order-level information is now structurally unavailable for historical research. The framework records ideas that need it as DATA-LIMITED (never approximated silently) and directs effort to OHLCV plus the non-price layers, where the directive's "richer information" principle can still operate.

**Remaining open owner decision:** the sealed confirmation source (live/extended OHLCV feed and/or purchased independent-era futures bars).
