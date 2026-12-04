# Research plan — causes and evidence-based countermeasures

Project: *Beyond the Road Toll* (COS30045 A3). Data: BITRE Hospitalised Injury Data 2011–2021 (traffic crashes only), ABS ERP, ARDD.
Started 2026-12-02.

## 1. Why this research exists (two purposes, and only two)

1. **Dig out more information**: for each chapter's pattern, set out the plausible *causes* (more than one is fine), each carefully reasoned and backed by research. The question each time is "why is this happening?"
2. **Grounded, supported solutions**: evidence-based countermeasures that would lower the injury rate. These will be carried into the website's per-chapter "What the evidence says works" cards and the closing section.

Anything that serves neither purpose is out of scope (no general road-safety history, no unrelated literature).

## 2. Perspective

Write as the research office of an Australian parliamentarian who genuinely cares about their constituents and wants fewer people hurt, everywhere: cities, regions, remote communities, every age.
That perspective governs **what we ask** ("what would actually lower injuries, and for whom?") and **how solutions are framed** (who acts, what it costs, who benefits, how fast). It does **not** loosen the evidence standard: a caring politician who acts on weak evidence wastes money and lives. Say plainly when evidence is weak, mixed or missing.

Equity rule: weigh who carries the burden (older people, pedestrians, cyclists, First Nations people, remote residents). Avoid blame or deficit framing of any group; describe structural causes and conditions. For First Nations content, prefer Indigenous-led and community-controlled research and programmes, and frame solutions around self-determination (Closing the Gap, community control).

## 3. The five problems (from the live site, `website/index.html`, numbers traced in `data/processed/KEY_NUMBERS.md`)

| Ch | Problem the data shows | Core numbers |
|---|---|---|
| 1 National paradox | Road deaths fell but hospital admissions rose; the per-person injury rate did not improve | deaths −11.5% (2011→2021); admissions +16% to 39,505; 152.3 → 153.8 per 100k; 27 → 35 admissions per death |
| 2 Older riders | Cyclist admissions among over-65s more than doubled, and still rose sharply per person | 65–74 +138%, 75+ +142% (2011–13 vs 2019–21 averages); per person +78% / +92%; older motorcyclists +64% / +62% per person |
| 3 Volume vs severity | Pedestrians are a small share of admissions but a large share of in-hospital deaths and bed days, worst for older pedestrians | 7.3% of admissions, 26.4% of in-hospital deaths (538/2,041, 2011–19); 13.1% of bed days vs 6.5% of admissions (2016–21); 75+ pedestrians 61 died per 1,000 admitted vs 28 all road users 75+; stay 19 vs 11 days |
| 4 2020 natural experiment | Lockdown cut crash admissions by a third, yet cyclist admissions rose | April 2020 −32% vs April 2019 (2,357, lowest month 2011–21); pedestrians −60%; cyclists +16% in April and above the 2015–19 range Apr–Dec; 2020 cyclists 8,332 vs 7,584 trend; Vic cyclists +40.5% Jul–Dec 2020 |
| 5 Who is left behind | The First Nations hospitalisation rate rose from level with everyone else to about 1.5 times as high | 145 → 226 per 100k (2011→2021) vs 149 → 149; pedestrians 11.0% vs 6.3% of admissions; 24% of First Nations patients live remotely vs 1.8%; remote stay 6.1 vs 4.9 days |

Data caveats every chapter must respect: Vic (2012) and NSW (2017) series breaks lower later counts; bed days comparable only 2016–21; in-hospital deaths incomplete 2020–21; remoteness and state are the patient's residence, not the crash site; counts not exposure (no national km-travelled or cycling-participation data); First Nations trends may partly reflect better identification in hospital records.

What our own data can test (for "testable in BITRE data" notes): national `raw` sheet = year, month, ABS remoteness, age group, sex, road user (12), counterparty (10), cases, bed days, died, hospitalisations; state workbook = 6-monthly, state / road user / sex / age / counterparty as separate one-way blocks (no cross-tabs); First Nations workbook = age / road user / remoteness / counterparty blocks, `n.p.` suppression.

## 4. Method

For each chapter, one research agent:
1. Reads the chapter on the site (board text, panel titles, takeaway card) and its rows in `KEY_NUMBERS.md`.
2. Lists candidate causes, then searches the literature for evidence for **and against** each. Keeps a cause only if there is a credible mechanism; says how strong the evidence is and whether it fits the Australian 2011–21 pattern.
3. Separates real-world causes from **measurement causes** (coding, admission practice, series breaks, identification), because a politician must not fund a fix for a data artefact.
4. For each kept cause, notes whether our BITRE data can test it, and the exact cut (e.g. "older cyclists by counterparty, 2011–21: if non-collision falls dominate the rise, infrastructure surface and frailty matter more than motor traffic").
5. Researches countermeasures, with effect sizes where they exist and Australian applicability.
6. Fact-checks the claims currently printed in the chapter's takeaway card on the site.

## 5. Evidence grades

- **A**: systematic review / meta-analysis, or several high-quality controlled or quasi-experimental studies agreeing.
- **B**: one strong controlled or quasi-experimental study, or consistent robust observational evidence.
- **C**: descriptive/observational data, government or agency reports, expert consensus.
- **D**: plausible mechanism, little direct evidence. Label it a hypothesis.

## 6. Source and citation rules (strict)

- Cite only what you actually found. Never invent an author, title, year, journal, DOI, number or URL.
- Mark every reference **[V]** = opened and the cited claim read in the source; or **[S]** = seen only in a search result/abstract snippet (must be confirmed before it goes on the website).
- Give a URL or DOI for every reference. Quote the exact number you rely on and where it appears (page/table/section where possible).
- Prefer: peer-reviewed journals (Accident Analysis & Prevention, Injury Prevention, Traffic Injury Prevention, MJA, ANZJPH, Journal of Safety Research), systematic reviews (Cochrane), Australian agencies (BITRE, Office of Road Safety, AIHW, Austroads, TAC, TfNSW, Qld TMR, state road safety commissions), research centres (MUARC, CARRS-Q, George Institute, TARS UNSW, CASR Adelaide), international bodies (ITF/OECD, WHO, iRAP, Euro NCAP, IIHS). Use news/advocacy only for context, labelled as such.
- Where a number is from outside Australia, say so and say whether it plausibly transfers.

## 7. Output template (one file per chapter in `report/research/`)

```
# Chapter N — <name>: causes and countermeasures
## 0. Summary for the minister (≤150 words)
## 1. The problem in our data (numbers + caveats, from KEY_NUMBERS/site)
## 2. Possible causes
### C1 <cause>   (Type: real-world | measurement)   Evidence grade: A–D   Fit with our data: consistent / partial / untested
- Mechanism:
- Evidence for: (with refs)
- Evidence against / limits:
- Testable in BITRE data?: yes/no — exact cut and what result would support or weaken it
### C2 ...
## 3. Ranking of causes (table: cause, grade, likely share of the problem: major/contributing/minor/unclear, why)
## 4. Countermeasures
### S1 <measure>   Evidence grade: A–D
- What exactly, and who acts: federal / state / local council / health system / community
- Effect: (size, setting, source)
- Australian applicability and examples:
- Cost, time to effect, equity, implementation risks:
- Which cause(s) it addresses:
- One-line suggestion for the website (plain English, ≤25 words):
## 5. Fact-check of the current site takeaway card (each claim: verified / needs correction / unsupported, with source)
## 6. Open questions and data checks to run
## 7. References (numbered, [V]/[S], URL or DOI)
```

## 8. Phases

1. Literature research, one agent per chapter (max two running at once): ch1 + ch2, then ch3 + ch4, then ch5.
2. Data checks: test the "testable in BITRE data" hypotheses against the raw workbooks (`DATA_CHECKS.md`).
3. Synthesis: a cross-chapter policy platform (`SYNTHESIS.md`), then the scientific report.
4. Website: carry the confirmed solutions into the takeaway cards and closing section.

## 9. Status log

- 2026-12-02: plan written; phase 1 started.
- 2026-12-02: ch2 done (`ch2_older_riders.md`, ~6,100 words, 14 [V] / 17 [S] refs; preliminary own analysis of counterparty to confirm in phase 2). ch3 started.
- 2026-12-02: ch1 done (`ch1_national_paradox.md`, ~4,650 words, 9 [V] / 30 [S]: gov sites and PubMed blocked WebFetch). Key finding: admissions +16.1% vs population +15.0%; deaths→admissions conversion ≤ ~1% of admissions. ch4 started.
- Source-access workaround (curl via Bash): Crossref API (DOI metadata), Europe PMC REST (abstracts), Wayback Machine (gov pages). Direct curl to gov sites fails (000/403). Use these to upgrade [S] refs in phase 3.
- 2026-12-02: ch4 done (`ch4_lockdown.md`, ~5,900 words, 14 [V] / 7 [S]). Own analysis: ~70% of the Apr–Dec 2020 cyclist rise was non-collision; cyclist–car collisions +6%; April medical admissions −29.7% and other trauma −22.7% vs traffic −32.4% (part of the trough is system-wide). ch5 started.
- 2026-12-02: ch3 done (`ch3_pedestrian_severity.md`, ~6,400 words). Site card errors: fatality curve should follow Hussain et al. 2019 (~13% at 40, ~30% at 50 km/h), not '>80% at 50'; pedestrian AEB already mandated (ADR 98/01: 1 Aug 2024 new models, 1 Aug 2026 all). Phase 2 data checks for ch1–4 started (`DATA_CHECKS.md`, script `processing/research_checks/data_checks.py`); ch5 checks to add after ch5 research.
- 2026-12-02: phase 2 ch1–4 data checks done (`DATA_CHECKS.md`): 396 own-analysis numbers re-derived, 384 exact, 8 last-digit, 4 wrong (ch3 two stay values used all bed days; ch4 'a third of the April fall is system-wide' should be 70% (other trauma) to 92% (medical) of the traffic fall). Age-standardised rate +2.2% vs crude +1.0%; ex-NSW/Vic admissions +38.9%. Orchestrator added Check 3b: state ERP pulled from ABS API; ex-NSW/Vic per-person rate +20.6% (Qld +42%, Tas +47%, NT +45%, WA −11%).
- 2026-12-02: phase 3a citation check for ch1–4 started (`CITATION_CHECK.md`; also Task B: Qld/Tas/NT admission-practice changes).
- 2026-12-02: ch5 done (`ch5_first_nations.md`, ~6,500 words, ~30 [V] / 12 [S]). Bound: roughly 60% of the +1,053 First Nations rise survives population growth and a generous identification correction; 2011 'level with everyone else' not credible (AIHW age-standardised serious land-transport injury ~1.3× in 2010–15); motorcyclists +178% = 32% of the rise; pedestrians only 5%. Ch5 data checks started (Part 2 of `DATA_CHECKS.md`).
- 2026-12-02: ch5 data checks done (Part 2 of `DATA_CHECKS.md`, script `processing/research_checks/data_checks_ch5.py`): 113 numbers re-derived, 4 wrong (fixed-age expected 1,450 not 1,436; 'roughly 600 / 57%' only if corrections multiply, additive gives 636 / 60.4%; per-person range with identification correction +14% to +56%). Age-standardised FN:NI ratio 0.97 → 1.17 → 1.49 (2011/16/21, back-cast denominators) ≈ crude, so age does not explain the widening; with the Census-based 2011 population the 2011 ratio is 1.18. Rise: Major Cities 41%, Regional 41%, Remote 16% (per person +70/+58/+41%); car occupants 51%, motorcyclists 32%, pedestrians 5%. Real share after population: 76%; after 88→100% identification: 57%; if all not-stated decline were FN: 25%. New ABS files: ERP_ATSI by age and by remoteness (logged in SOURCES.md). Ch5 citation check started (`CITATION_CHECK_CH5.md`).
- 2026-12-02: ch1–4 citation check done (`CITATION_CHECK.md`): 52 [S] items → 30 confirmed, 3 corrected, 7 partial, 2 not found, 10 unreachable; 13/14 high-stakes spot-checks pass (AIHW e-bike coding claim unverified; Toronto −67% not significant vs comparators, p=0.14). Corrections: ADR 98/01 pedestrian AEB dates 1 Aug 2024/2026 (98/00 = Mar 2023/2025); a national serious-injury definition exists (admission of any length, ITF 2024), the gap is a national data source; CASR034 '−16% on 60 km/h roads' not in source. Task B: no documented Qld/Tas/NT admission-policy change found; police serious injuries flat in Tas (272→250) and NT (~500→489) while hospital counts rose 63%/56%; Qld counts ED short stays ≤48 h as admissions → admission-practice hypothesis, not proof.
- 2026-12-02: ch5 citation check done (`CITATION_CHECK_CH5.md`): 9 [S] items → 7 confirmed, 1 corrected, 1 not found; 9/9 spot-checks hold with qualifiers (Driving Change = George Institute + 12 partners, 4 urban + 7 regional NSW communities, no offence/crash outcomes; OTRT evaluation 2017–21 could not measure offences/crashes; Buckle-Up Safely = 27 Sydney preschools, 689 children, no First Nations effect result; AIHW 1.3× pooled 2010–15 excl. Vic/Tas/ACT; NRSS has no First Nations numeric target; ABS 56.5% non-demographic covers coverage/response too). Phase 3b synthesis started (`SYNTHESIS.md`).
- 2026-12-02: USER DECISION: final scientific report = Markdown in the repo (`report/research/REPORT.md`), full length ~15–20 pages (abstract, data & methods incl. KNIME/Python validation + data checks + literature method + evidence grades, results per chapter, cross-cutting policy discussion, limitations, references). Session hit its usage limit while the synthesis agent was running. NEXT: (1) if `SYNTHESIS.md` is missing or incomplete, re-run the synthesis brief; (2) review SYNTHESIS.md; (3) write REPORT.md from it; (4) only then carry verified wording into the website (user approves first).
- 2026-12-02: synthesis done (`SYNTHESIS.md`, ~10,800 words incl. tables): top actions = (1) 30–40 km/h with physical calming + cameras kept at full strength, (2) Safe System road upgrades incl. regional/remote/community roads, (3) national serious-injury + exposure data (Indigenous status, e-bikes), (4) separated cycle routes + path upkeep, evaluated, (5) safer crossings + fleet turnover to pedestrian AEB. Draft cards/closing use [V] sources only. Review fixes passed to the report: pedestrian penalty 2.3–4.7× by age (~4.5 overall), not 'at every age'; ch5 card heading must not say 'community-controlled' (programmes cited are government-run or George Institute-led). Phase 3c report started (`REPORT.md`).
- 2026-12-02: REPORT.md written (~12,900 words incl. tables; 66 references; subagent could not write files, so the orchestrator saved its returned text). Orchestrator fix: Tas/NT police vs hospital comparison now uses matching years (Tas 2011→2021; NT 2011→2018, hospital +82%) and ref 17 has URLs. To confirm before submission: 'all new vehicles from 1 Aug 2026' reading of ADR 98/01; BITRE/ARDD licences; 2025 death count (advocacy source; check ARDD). NEXT: user reviews REPORT.md and SYNTHESIS §4–6; then carry approved wording into the website.
