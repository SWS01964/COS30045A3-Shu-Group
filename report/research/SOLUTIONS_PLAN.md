# Solutions extension: plan

Project: *Beyond the Road Toll* (COS30045 A3). Started 2026-12-02. Extends `SYNTHESIS.md` §3–5 and `REPORT.md` §4.

## 1. Why

The research so far ranks 11 measures and one data enabler (M1–M11, E1 in `SYNTHESIS.md` §3) and drafts website cards. It does not yet answer the questions a decision-maker or a reader asks next:

| # | Question | Who asks |
|---|---|---|
| Q1 | How many people does each solution reach? (admissions, bed days and in-hospital deaths in the group it targets, from our BITRE data), and what could it plausibly avert? | Minister, reader |
| Q2 | What does the injury toll cost, and what do the measures cost and return? | Minister, Treasury |
| Q3 | What is already in place in Australia in 2026, and where is the gap? | Minister |
| Q4 | What can individuals and families do, on the evidence? | Reader ("Sam") |
| Q5 | What new risks has our 2011–21 data missed (e-bikes, e-scooters, bigger vehicles)? | Both |
| Q6 | How would we know a measure is working? (indicators with baselines from our data) | Minister, evaluators |

Each solution is tagged by **who acts** (federal / state / council / health system / community / individual), so the site can speak to either audience without a rewrite.

## 2. Rules (all subtasks)

Same as `RESEARCH_PLAN.md` §2 (perspective, equity), §5 (grades A–D) and §6 (citations: never invent; [V] opened and read / [S] snippet only; URL or DOI; exact number and where it appears; flag non-Australian evidence). Do not repeat the claims `REPORT.md` §4.4 says the site cannot make. Illustrative impact estimates are scenarios, never forecasts: show the assumptions, give ranges, never add effects across measures. No website files are touched.

## 3. Subtasks

| ID | Subtask | Output (`report/research/solutions/`) | Model, effort | Wave |
|---|---|---|---|---|
| T1 | Addressable burden per measure from BITRE raw data (2017–19 typical year: admissions, bed days, in-hospital deaths; plus 2021), illustrative scenarios using SYNTHESIS effect sizes, indicator baselines | `T1_burden.md`, script `processing/research_checks/solutions_sizing.py`, CSVs `out/sol_*.csv` | Sonnet, high (numbers must be exact) | 1 |
| T3 | Policy landscape 2026: what exists federally and in each state for M1–M11 and E1, the gap, plus pending checks (ADR 98/01 "all vehicles"; 2025 road deaths; National Road Safety Data Hub) | `T3_policy_landscape.md` | Sonnet, high (many sources to verify) | 1 |
| T2 | Costs: hospital cost per admission and bed day, social cost of serious injury, unit costs and benefit-cost ratios of measures | `T2_costs.md` | Sonnet, medium | 2 |
| T4 | What individuals and families can do (evidence-graded, by group) + emerging risks since 2021 (e-bikes, e-scooters, vehicle size) | `T4_personal_and_emerging.md` | Sonnet, medium | 2 |
| T5 | Synthesis: solution packages per chapter, updated ranking, reader actions, indicator framework, website-ready copy v2 | `../SOLUTIONS.md` | Sonnet, high | 3 |
| T6 | QA: every number and citation in `SOLUTIONS.md` traced; banned-claims check; plain-English check | `../SOLUTIONS_QA.md` | Sonnet, medium | 4 |

Max two subagents at once. Subagents write to the session scratchpad; the orchestrator reviews and copies files into the repo (subagents cannot write report files here).

## 4. `SOLUTIONS.md` outline (T5)

0. Summary: one for the minister, one for readers (≤150 words each)
1. The size of the prize: burden table per measure; what the toll costs
2. Solution packages, one per chapter: who is hurt (numbers) · what works (grade, effect) · what is already done · the gap and the ask · who acts · cost and return · indicator to watch · illustrative impact
3. Updated ranked platform (what changed from `SYNTHESIS.md` §3 and why)
4. What you can do (reader actions, graded)
5. Emerging risks and future-proofing
6. Indicator framework (KPI, data source, baseline from our data, direction)
7. Website-ready copy v2: per-chapter cards, closing section, "What you can do" box, content spec for one optional solutions chart (content only)
8. Limitations
9. References

## 5. Status log

- 2026-12-02: plan written; wave 1 (T1, T3) started.
- 2026-12-02: T1 done (`solutions/T1_burden.md`; script `processing/research_checks/solutions_sizing.py` re-run from the repo gives identical output; 26 `out/sol_*` files). Typical year 2017–19: 39,598 admissions, 210,074 bed days, 197.7 in-hospital deaths. Pedestrians 6.8% of admissions, 27.7% of deaths. The ten sizeable target groups cover 70.1% of admissions (union; summed separately they would double-count to 36,807). Largest scenario: M2 single-vehicle regional/remote at 50% reach averts 643–895 admissions a year (1.6–2.3%). Orchestrator spot-check: 4/4 numbers re-derived exactly. T2 started.
- 2026-12-02: T3 done (`solutions/T3_policy_landscape.md`, ~4,000 words, 12 [V] / 20 [S]; federal, BITRE and AIHW sites blocked, Wayback mostly rate-limited). Verified: ADR 98/01 clause 3.1.2 "1 August 2026 for all vehicles" = categories MA, MB, MC, NA only (cars, light goods), no retrofit; ADR 98/02 (bicycle-detecting AEB) and ADR 107/00 (lane keeping) made 12 Mar 2026, dates 1 Mar 2028 / 1 Mar 2029; motorcycle ABS ADR 33/01 in force (Nov 2019 / Nov 2021); 2025 road deaths 1,314 (BITRE Dec 2025 bulletin, preliminary; 1,306 = earlier extract); 2021 = 1,129 (BITRE) vs 1,130 (our ARDD file, revision); Beck et al. 2019: −27 cm (lane, no parking), −40 cm (lane with parked cars), abstract. Snippet-only, not website-ready: state matrix cells, Data Hub hospital series (would soften E1's "no national data source"), Mid-term Review findings, funding amounts. No state has a 30–40 km/h default; First Nations licensing programmes in NSW, Qld, SA and NT are government-run. T4 started.
- 2026-12-02: T2 done (`solutions/T2_costs.md`, 19 [V] / 8 [S]; script `processing/research_checks/solutions_costs.py`, reproduces `out/t2_*.csv`). Typical year: hospital cost $0.56–0.61 bn (bed days × IHACPA NHCDC $2,662–2,917 per patient day, public hospitals, 2023–24 $); BITRE medical-related $1.58 bn (2020 $); social cost $9.5 bn (BITRE/ANU 2022, $241,100 per hospitalised injury, 2020 $; $11.9 bn in 2025 $ via CPI); in-hospital deaths valued separately $0.57–1.16 bn, not to be added to BITRE's fatality total. M2 single-vehicle at 25% reach averts about $47–134 m social cost a year. Gaps: no Australian hospital cost per road-crash admission; no unit cost for area-wide 30/40 km/h; no BCR for M5, M8, M10. Melbourne 40 km/h BCR 13 and Black Spot BCR 7.7 still [S]. T3b (verify Data Hub, Mid-term Review, First Nations baseline, e-bike coding) started.
- 2026-12-02: T3b done (`solutions/T3b_verification.md`). Data Hub CONFIRMED [V]: publishes AIHW hospitalised road injuries 2011–21 (any admission, deaths excluded, ~2-year lag; road user, age, sex, remoteness; no Indigenous status; 2021 = 39,505, same as BITRE). So E1's "no national data source reports the agreed measure" is wrong as worded → "a national hospital series exists; linkage to police data, exposure, Indigenous status and e-bike detail are missing". Mid-term Review: released 17 Sep 2026 (EY) [S]; serious-injury target status not found; death figures quoted by ACRS inconsistent → do not cite. First Nations baseline: not found. E-bike coding with mopeds: [S] only.
- 2026-12-02: T4 done (`solutions/T4_personal_and_emerging.md`, 13 [V] / 20 [S]; projection script `processing/research_checks/solutions_ageing_projection.py`, data in `processing/research_checks/t4data/`). Ageing outlook at constant 2019–21 rates (ABS 2022-base medium series): people 65+ hurt as pedestrians 541 → 773 a year by 2031 (+43%), as cyclists 908 → 1,220 (+34%); orchestrator re-derived both baselines exactly. Emerging: Victorian e-bike ED presentations 150 (2021) → 693 (2025), St Vincent's Sydney e-bike trauma 45 (2023) → 200 (2025) (ACCC 2026 paper, [V]); SUVs about 61% of 2025 new sales (FCAI). Fix for T5: T4 calls licensing programmes "community-run" (they are government-run or George Institute-led). T5 synthesis started.
- 2026-12-02: T5 done → `report/research/SOLUTIONS.md` v1 (~8,750 words incl. tables). Ranking: M1 = M2 (27), then M4 = M7 = M9 (12); M3 down to 6th and M6 to joint 8th on marginal gain (mostly in place). §7 uses [V] sources only; left out as [S]: helmet 63–88%, Danish bike lights 19%, used-car ratings, motorcycle clothing, funding amounts, state status, Melbourne BCR 13. Orchestrator review notes for QA: "about 2%" must be scenario-bound (best case 2.3% at 50% reach); closing intro promises evidence labels the bullets lack; ch5 card heading "community-led"; round 197.7 in prose. T6 QA started (writes `SOLUTIONS_QA.md` + corrected v2).
- 2026-12-02: T6 done (`SOLUTIONS_QA.md`; interrupted once by the usage limit, resumed). About 330 numbers traced: 3 numeric errors, 7 inconsistencies, 1 rule violation, 19 findings in all, all fixed in v2; 0 [S] sources in §7; no banned claims; word limits met. Main fixes: "about 2%" now scenario-bound everywhere (best case 2.3% at 50% reach); hospital share of social cost averted 6–34% across scenarios (5% only for the whole year); ch5 card heading → "Licensing support with evaluation, safer rural roads, and better data"; closing bullets carry evidence labels; M6/M5 tie broken per rule (8, 9). Orchestrator reviewed the diff (56 lines), installed v2 as `report/research/SOLUTIONS.md`, and labelled the Closing the Gap citation "(unconfirmed)". Melbourne BCR 13 is [V] in SYNTHESIS (ref 22) and may be used; T2 calls it [S]. Open judgement call: M7 injuries score 2 (could be 3). **ALL SUBTASKS DONE.** Next: user reviews `SOLUTIONS.md` (start with §0, §3, §7); approved §7 wording then goes to whoever edits the site.
