# Chapter 1 — The national paradox: causes and countermeasures

Research office note, 2026-12-02. Evidence grades A–D and [V]/[S] marks follow RESEARCH_PLAN.md. **Access caveat:** from this research environment most Commonwealth and state sites (roadsafety.gov.au, bitre.gov.au, aihw.gov.au, austroads.gov.au, transport.nsw.gov.au), PubMed and PMC refused or timed out. Many key claims are therefore [S] (seen in a search snippet or abstract only) and must be opened before they go on the website. Only [V] references were opened and the cited claim read.

## 0. Summary for the minister (≤150 words)

The "paradox" is smaller than the headline suggests. Hospital admissions rose 16.1% (34,033 to 39,505) while population grew 15.0%, so the per-person rate moved only 1.0%. Deaths per 100,000 fell 23% (5.72 to 4.40). Even if every avoided death had become an admission, that would add only about 340 admissions a year (about 1% of 39,505). So "survivability converts deaths into injuries" cannot explain a flat admission rate. The flat rate means the large non-fatal bulk, which is dominated by cyclists, motorcyclists and older people, has not been reduced by the measures that cut deaths. Victorian registry data show the same pattern: deaths down 4% a year, serious injury flat, cyclist serious injury up 8% a year (Beck 2017 [V]). Best-evidenced levers: speed management, roundabouts and flexible median barriers, separated bike paths, and vehicle AEB. The biggest gap is measurement: Australia has no agreed national serious-injury count.

## 1. The problem in our data

From `data/processed/ch1_trend.csv` and KEY_NUMBERS.md (my arithmetic on those files):

| Measure | 2011 | 2021 | Change |
|---|---|---|---|
| Road deaths (ARDD) | 1,277 | 1,130 | −11.5% |
| Hospital admissions (BITRE, survivors) | 34,033 | 39,505 | +16.1% |
| Population (ABS ERP) | 22,340,024 | 25,685,412 | +15.0% |
| Admissions per 100,000 | 152.3 | 153.8 | +1.0% |
| Deaths per 100,000 | 5.72 | 4.40 | −23% |
| Admissions per death | 26.7 | 35.0 | +31% |

- Population growth accounts for about 93% of the log-rise in admissions (ln 1.161 = 0.149; ln 1.150 = 0.139).
- The rate rose to 161.1 in 2016, sat at 157–160 in 2017–19, then fell to 148.0 in 2020 (lockdowns). The post-2016 softening coincides with the NSW 2017 break (see C7).
- Admissions per death is a ratio, not a causal quantity. It rises when deaths fall even if injuries are constant.
- By road user 2011 to 2021: pedal cyclists +51%, car drivers +22%, motorcyclists +17%, car passengers −7%, pedestrians −15%. By state of residence: Qld +65%, Tas +63%, NT +56%, NSW −15%.
- Caveats: the Vic (2012) and NSW (2017) breaks lower later counts. The 2021 "died" column is incomplete. Counts are not exposure (no national km or cycling participation). State is the patient's residence.
- Context the site should add: deaths have risen since 2021 (1,129 in 2021 to 1,306 in 2025, ACRS summary of the NRSS Mid-term Review [V], advocacy source). "The road toll is falling" is no longer true for the latest years.

## 2. Possible causes

### C1 Population growth (Type: real-world)   Evidence grade: C (official counts; simple arithmetic)   Fit with our data: consistent
- Mechanism: more people, more crashes, at a constant per-person risk.
- Evidence for: admissions +16.1% against population +15.0%; rate +1.0% (our data). The AIHW age-standardised all-transport hospitalisation rate fell slowly, 255.9 (2015–16) to 244.1 per 100,000 (2024–25) [S, ref 11]. This is a different measure (all transport, financial years, age-standardised) but also shows no large rise.
- Evidence against / limits: a flat crude rate hides ageing (C4), which pushes rates up, and any improvement within age groups, which pushes them down. Per-person risk is not per-trip risk.
- Testable in BITRE data?: yes. Age-standardise the 2011 and 2021 rates (raw sheet: year × age × road user). If the 2021 standardised rate is below the crude rate, within-age risk improved and ageing masked it.

### C2 Survivability gains turning deaths into admissions (Type: real-world)   Evidence grade: B for the mechanism; arithmetically small   Fit: partial
- Mechanism: crashworthiness, crash avoidance (ESC, airbags, AEB) and trauma care convert some would-be deaths into survivors who are admitted.
- Evidence for: the Victorian State Trauma System cut risk-adjusted in-hospital mortality for major trauma (adjusted OR 0.62, 95% CI 0.48–0.80, 2005–06 vs 2001–02; ISS >15) [V, ref 2]. Beck et al. found Victorian road deaths fell about 4% a year while hospitalised major trauma stayed flat (IRR 1.01) [V, ref 1]. Australian ADR/ANCAP-era fitment is high: 89.5% of new vehicles sold were available with AEB before the mandate [V, ref 5].
- Evidence against / limits: the size is small. Road deaths fell by 147 (or about 339 per year after adjusting for population: 5.72 per 100,000 × 25.7M = 1,469 expected vs 1,130 actual). In-hospital deaths in our file fell 261 to 194 (2011–19). Even if all of these became admissions, that is about 1% of 39,505. It cannot explain a flat rate. It does explain part of why admissions per death rose.
- Testable in BITRE data?: partly. Compare the fatal-to-admitted ratio by road user (car occupants should show it most). If car-occupant admissions per 100,000 fell while deaths fell more, crashworthiness is working and the rise sits elsewhere (C3).

### C3 Mix shift toward vulnerable road users (Type: real-world)   Evidence grade: B (Victoria) / C (national)   Fit: consistent
- Mechanism: cyclists and motorcyclists have no crash protection; falls and collisions produce fractures and head injuries that need admission but are not usually fatal. Growing cycling means more of them.
- Evidence for: in Victoria 2007–15, pedal-cyclist serious injury rose 8% a year (IRR 1.08, 95% CI 1.05–1.10) and DALYs for cyclists rose 56% while overall DALYs fell 13% [V, ref 1]. The authors suggest rising participation as a partial explanation but could not adjust for it. Our national data: cyclists +51%. Flinders analysis of the same BITRE-type data 2011–2021: pedestrians the most severely injured, regional victims more severe [V news summary of ref 7].
- Evidence against / limits: car drivers rose 22% (above population growth). That is not a vulnerable-user effect. Possible explanation: fewer car passengers per vehicle (passengers −7%). This is untested (D). No national cycling participation series was found. E-bikes are coded as motorcycles in ICD-10-AM, so some "motorcyclist" growth may be e-bikes, though their volume before 2021 was small [S, ref 16].
- Testable in BITRE data?: yes. Shift-share: decompose the +5,472 rise by road user × age. Cyclist and motorcyclist share of the rise vs their share of 2011 admissions.

### C4 Ageing population and fragility (Type: real-world)   Evidence grade: C   Fit: partial / untested
- Mechanism: older people are more likely to be admitted for a given crash force and stay longer.
- Evidence for: the share aged 65+ rose from about 14% (2011 Census) to about 17% (2021 Census) [S, ref 17]. BITRE reports that a person 75+ injured in a crash spends on average about 7 days in hospital against about 4 for ages 25–54 and that about 4,000 people aged 65+ are hospitalised yearly [S, ref 18; attribution to the document in the search listing is inferred, confirm]. Flinders: over-75s averaged 9.3 days per case [V news, ref 7]. Our Chapter 2 finds older-cyclist rates up sharply per person.
- Evidence against / limits: ageing raises the crude rate only if age-specific rates are stable; the crude rate is flat, so younger-group rates would have to have fallen. Not yet shown.
- Testable?: yes, same age-standardisation as C1, plus 65+ share of admissions by year.

### C5 Policy and measurement focus on deaths, not serious injury (Type: real-world / governance)   Evidence grade: C   Fit: consistent but cannot be tested in BITRE data
- Mechanism: what is measured and funded is what moves. NRSS 2011–20 set a 30% target for both deaths and serious injuries, but there was no national serious-injury count to hold anyone to account.
- Evidence for: the NRSS 2021–30 text says the previous strategy targeted at least 30% for both and that the fatality target was not met [S, ref 3]. The government response to the Joint Select Committee says there is no national data source for the agreed serious-injury measure [S, ref 4]. AAA says it is "impossible" to track serious-injury incidence since 2022 [S, ref 13]. Beck et al. argue seatbelt laws and speed limits cut deaths but are "not translating into reduced rates of serious injury" and that road-safety efforts "should clearly shift in emphasis to averting serious injuries" [V, ref 1].
- Evidence against / limits: this is an explanation by absence of attention; no study shows the targets caused the flat rate. The 2018 inquiry's main finding was poor implementation, not design [S, ref 12].
- Testable?: no (policy question).

### C6 Exposure growth beyond population (VKT, freight) (Type: real-world)   Evidence grade: D   Fit: untested, probably small
- Mechanism: more kilometres driven per person means more crashes.
- Evidence: BITRE-based commentary reports vehicle-km per capita peaked in 2004 and total road volumes fell in 2018–19 [V, secondary, ref 14]. BITRE says total VKT passed its 2017–18 peak only in 2023–24 [S, ref 14b]. So total VKT grew little across 2011–19 beyond population. This weakens the exposure cause. I did not find 2010–11 and 2018–19 totals.
- Testable?: partly. Admissions per billion vehicle-km using BITRE Yearbook VKT; not possible for cyclists.

### C7 Measurement causes: series breaks, admission practice, definitions (Type: measurement)   Evidence grade: C   Fit: consistent (and cuts both ways)
- NSW: from mid-2017 NSW Health stopped treating ED-only admissions as admitted patients; Transport for NSW says the fall in its serious-injury counts "can now be largely explained by this change" and recast its series [S, ref 6]. The NSW −15% in our state table is therefore at least partly an artefact.
- Victoria: BITRE's data dictionary says Victorian data from 2012 are not directly comparable because of a break; a BITRE publication ties a 1 July 2012 break to a change in the admitted-case criterion in a large jurisdiction [S, ref 8]. The size is not stated in anything I read.
- The opposite direction: Queensland counts short-stay and ED short-stay unit episodes as same-day admitted episodes [S, ref 9]. AIHW found variation in same-day admission "mostly reflected local admission policies and practices" [S, ref 10]. If Queensland, Tasmania or NT widened admission of short-stay injury patients, part of their +56% to +65% is an artefact. I found no study that tests this for road injuries. Treat as a hypothesis (D).
- Linkage vs hospital-only: Austroads Stage 2 (seven jurisdictions, excluding WA) found linked estimates about 9% lower than estimates from hospital data alone [S, ref 15]. Hospital-only counts therefore overstate somewhat, probably through non-crash or duplicate records. Whether BITRE's count includes inter-hospital transfers should be checked in the data dictionary.
- Net effect: Vic and NSW breaks understate the rise; unmeasured admission-practice changes elsewhere may overstate it. The site's claim that the national rise is "likely understated" is plausible but not established.
- Testable?: yes. Sub-series (exclude NSW and Vic); NSW and Vic monthly counts either side of July 2012 / July 2017; average bed days per case by state (2016–21 only).

### C8 Regional road environment and speed (Type: real-world)   Evidence grade: C   Fit: partial
- Evidence for: MUARC-TAC ECIS Report 1 (400 seriously injured Victorian drivers): half had AIS 3+ injuries; serious injuries more common on lower-quality roads with higher posted speeds; lane-departure crashes had MAIS3+ in 57%; speeding contributed to 36.6% of MAIS3+ crashes [S, ref 19]. Flinders finds regional victims more severely injured [V news, ref 7]. About one-third of hospitalised road injuries are in regional and remote areas, and the death rate is 9.6 per 100,000 there vs 2.2 in major cities [V news, ref 20].
- Limits: ECIS is a cross-sectional case study, not a trend. It explains why serious injury persists, not why the rate stayed flat.
- Testable?: yes. Remoteness share of admissions, 2011 vs 2021.

### C9 Distraction, speeding, drug driving (Type: real-world)   Evidence grade: D for the trend   Fit: untested
- Australian in-depth studies show distraction in a large share of serious crashes (Beanland et al. 2013; Wundersitz 2019: about a third of fatal and injury crashes in SA 2014–18; McEvoy: OR 2.8) [S, ref 21]. I found no evidence linking any of these to the 2011–21 national trend. **Drop as a trend explanation**; keep only as a countermeasure target.

Dropped: "trauma systems raised admissions" as a stand-alone cause (folded into C2); ED-only/coding changes for 2020–21 (no evidence).

## 3. Ranking of causes

| Cause | Grade | Likely share of the problem | Why |
|---|---|---|---|
| C1 Population growth | C | **Major** (about 93% of the rise in counts) | Direct arithmetic on official data |
| C3 Vulnerable-user mix (cyclists, motorcyclists) | B/C | **Major for composition** (why the rate did not fall) | Victorian IRR 1.08/yr cyclists; national +51% |
| C4 Ageing | C | Contributing (size unknown) | Share 65+ 14% to 17%; needs standardisation |
| C7 Measurement | C | Contributing, direction mixed | NSW and Vic breaks down; Qld possibly up |
| C5 Deaths-focused policy and data | C | Contributing / unclear | Beck 2017; no national serious-injury series |
| C8 Regional roads and speed | C | Contributing to persistence | ECIS; regional severity |
| C2 Deaths becoming admissions | B (mechanism) | **Minor** (about 1% of admissions) | Arithmetic bound |
| C6 Exposure beyond population | D | Minor / unclear | VKT per capita flat or falling |
| C9 Distraction etc. | D | Unclear | No trend evidence |

## 4. Countermeasures

### S1 National serious-injury measure with an accountable target   Evidence grade: C (enabler)
- What and who: agree one definition (hospital admission, or ICD-based MAIS3+ equivalent); a standing linkage of police, hospital and death data in every state. Federal Office of Road Safety and BITRE with AIHW; state transport and health departments; Austroads.
- Effect: not a direct injury effect. Austroads Stage 1 (NSW, Vic, Qld, SA; 30,803 cases in 2014) and Stage 2 (seven jurisdictions) show linkage is feasible; neither police nor hospital data alone is adequate to track the 30% target [S, ref 15]. Flinders review: hospital data outperform police data, especially for vulnerable users [V, ref 20].
- Applicability: Australian. Needs WA, and consistent state admission rules (C7).
- Cost, time, equity: low cost; 2–5 years. Equity gain: makes cyclists, pedestrians, regional and First Nations injuries visible (police data undercount them).
- Addresses: C5, C7.
- Website line: "Count serious injuries nationally, in one agreed way, so the 30% target can be checked."

### S2 Safe System roads: roundabouts, flexible barriers, 3-star roads   Evidence grade: A (roundabouts), B (barriers, star ratings)
- What and who: states and councils with federal funding. Roundabouts at high-speed intersections; flexible median/roadside barriers on high-speed undivided roads; lift low-star roads to 3 stars.
- Effect: Elvik's meta-analysis (44 studies, 154 estimates): roundabout conversion about −65% fatal and −40% injury crashes [S, ref 22]; international, transferable to Australian intersections. Austroads (as quoted by NZTA): −63–100% fatal, −37–90% severe [S, ref 22b, secondary]. Centre wire-rope barriers: Austroads Pacific Highway evaluation with matched controls found positive benefit-cost [S, ref 23]; a USQ thesis found narrow-median barrier fatalities −17.4% but other crash types +27% to +155% (nuisance strikes) [S, ref 23b]. AusRAP/Austroads: each star roughly halves fatal-or-serious risk [S, ref 24]; this is an estimate, not observed before-after.
- Applicability: strong for regional and rural (C8); less for the urban cyclist and pedestrian injury bulk.
- Cost, time, equity: high capital; 3–10 years. Strong remote and regional equity benefit. Risk: more minor crashes at barrier sites.
- Addresses: C8, partly C2.
- Website line: "Roundabouts and flexible barriers cut deaths and serious injuries at crash sites by 40–65%, on international evidence."

### S3 Speed management   Evidence grade: A/B
- What and who: states (limits, cameras), councils (local streets). Fixed and point-to-point cameras; 40 km/h in strips and school zones, 30 km/h residential.
- Effect: Cochrane review of 35 studies: fatal and serious injury crashes −11% to −44% near cameras, −17% to −58% over wider areas; studies "moderate quality at best" [V, ref 25]. South Australia's 60 to 50 km/h default: casualty crashes −23% after three years on reduced roads, but −16% on unchanged 60 km/h arterials (so part of the fall was a general trend) [S, ref 26]. London 20 mph zones: −41.9% casualties (95% CI 36.0–47.8), larger for killed or seriously injured, cycling −17% [S, ref 27]; UK observational data, plausible transfer to urban Australia.
- Cost, time, equity: low capital; months to 3 years. Needs public acceptance. Benefits older pedestrians and children most.
- Addresses: C3, C4, C8.
- Website line: "Lower urban speeds and well-placed speed cameras are among the best-proven ways to cut serious injury."

### S4 Vehicle safety regulation (AEB, lane keeping, pedestrian and cyclist detection)   Evidence grade: B
- What and who: federal (Office of Road Safety, ADRs). ADR 98/00 car-to-car AEB: new models from March 2023, all models on sale from March 2025; ADR 98/01 adds car-to-pedestrian [V, ref 5]. ADR 107/00 lane keeping (instrument registered 2026 [V, ref 28]); AFMA reports new models from 1 March 2028 and all new imports from 1 March 2029, with AEB extended to cyclists [V, industry, ref 29].
- Effect: Fildes et al. (multi-country meta-analysis): AEB cut rear-end crashes 38% [S, ref 30]. ANCAP cites regulatory estimates of 580 lives saved and 20,400 serious injuries avoided for the ADRs [V, ref 5]; that is modelled, grade C. ESC in Australia/NZ cut single-vehicle crash risk (MUARC Report 306; figure not verified) [S, ref 31].
- Limits: helps mainly car occupants and, with pedestrian and cyclist AEB, vulnerable users struck by cars. Takes 15–20 years to reach the whole fleet. Does not help falls without a vehicle.
- Equity: older, cheaper vehicles lag; benefits arrive last for lower-income households.
- Addresses: C2, C3.
- Website line: "Compulsory emergency braking, now phased in, prevents crashes; pedestrian and cyclist detection is the next step."

### S5 Separated cycling and micro-mobility networks   Evidence grade: B
- What and who: councils and states. Physically separated lanes on arterials; fix door-zone lanes.
- Effect: Toronto/Vancouver case-crossover (690 injured cyclists): cycle tracks adjusted OR 0.11 (95% CI 0.02–0.54) vs major street with parked cars, no infrastructure [S, ref 32]. Canadian; moderate transfer. Beck et al. recommend dedicated separated paths for Victorian cyclists [V, ref 1].
- Cost, time, equity: medium; 2–5 years. Benefits children, women and older riders who avoid mixed traffic.
- Addresses: C3, C4.
- Website line: "Protected bike lanes cut cyclist injury risk by roughly 90% in Canadian studies."

### S6 Post-crash care and rehabilitation   Evidence grade: B
- What and who: state health. Regionalised trauma systems, retrieval, rehabilitation.
- Effect: Victoria adjusted OR of death 0.62 for major trauma [V, ref 2]. Victorian data also show disability burden per case fell after the system began [S, ref 33].
- Caveat: **raises admissions by turning deaths into survivors**; judge it by deaths and disability, not by admissions.
- Equity: strong for regional and remote residents.
- Addresses: C2.
- Website line: "Better trauma care saves lives; it also means more survivors needing rehabilitation."

Gaps: no evidence gathered on motorcycle-specific measures or older-driver programmes (see ch2). No Australian effect size found for flexible barriers on serious injury beyond the Austroads reports I could not open.

## 5. Fact-check of the Chapter 1 takeaway card and Pillar 02 bullet 1

| # | Claim | Verdict | Source and note |
|---|---|---|---|
| 1 | NRSS 2021–30 targets serious injuries −30% by 2030, alongside −50% deaths | **Verified, with nuance** | NRSS 2021–30 [S, ref 3]; Wikipedia [V, secondary]. The 30% is interim, to be reassessed at the mid-term review; roughly "fewer than 29,000 a year". Baseline stated as 2018–2020 average (AAA) vs a 2017–18 to 2019–20 mix (ITF) [S, ref 13]. There is no nationally agreed serious-injury definition [S, ref 3b]. Add "interim" and "baseline". |
| 2 | "Backed by MUARC models linking police and hospital datasets so non-fatal trauma is no longer invisible" | **Needs correction (unsupported as written)** | The national linkage proof-of-concept found is Austroads AP-R599-19 and AP-R694-23, with Flinders (Harrison, Watson) leading Stage 2 [S, ref 15]. I found no MUARC model behind the NRSS target. A Victorian linkage pilot exists (ARSC 2018) [S, ref 34]. And serious injury is still not tracked nationally: AAA says it is impossible since 2022 [S, ref 13]. Reword: "Linkage studies show it is feasible; a national linked series does not yet exist." |
| 3 | MUARC ECIS "shows serious trauma falls fastest through" flexible barriers, rumble strips, safe intersections plus ADR mandates | **Unsupported** | ECIS is a study of 400 seriously injured Victorian passenger-vehicle drivers (Report 1, Nov 2020). Reported findings concern speed, road quality, vehicle age, drowsiness, crash types [S, ref 19]. It does not measure how fast trauma falls under interventions. I could not confirm it names rumble strips or ADR mandates. Replace with the effect-size sources in S2–S4. |
| 4 | ADR mandates for AEB and lane-keep assist | **Partly verified; needs dates** | AEB car-to-car ADR 98/00 in force (new models March 2023, all March 2025) [V, ref 5]. Lane keeping: ADR 107/00 exists, but reported dates are 1 March 2028 (new models) and 1 March 2029 (all new imports) [V industry, ref 29]; one trade piece says 2029 [S]. An earlier 2022 ADR 107/00 gave 2024/2026 dates [S]; the 2026 instrument supersedes it. "Mandates" for lane keep are legislated but not yet in force. |
| 5 | Pillar 02: "Track and report hospitalised injuries alongside road deaths under NRSS's 30% target by linking hospital and crash data" | **Verified as a recommendation** | The Data Hub reports hospitalised injuries from hospital data (BITRE), not linked data [S, ref 35]. Linkage is feasible (S1) but not routine. |
| 6 | Ch1 board: "Victoria (2012) and NSW (2017) stopped counting emergency-only cases" | **NSW verified; Vic needs source** | NSW: TfNSW [S, ref 6]. Vic: BITRE dictionary says a break; I did not see "ED-only" stated for Victoria [S, ref 8]. |
| 7 | Ch1 board numbers (11.5%, 16%, 39,505, 152.3→153.8, 27→35) | **Verified** | `ch1_trend.csv`; my recalculation matches. BITRE's published 2021 deaths figure appeared as 1,123 in a search snippet vs 1,130 in our ARDD series; confirm vintage. |
| 8 | Closing lead: "the toll fell because cars became more survivable ... not because streets became safe" | **Unsupported as a causal claim** | Plausible, but no study I found attributes the fall to vehicles alone; deaths per 100,000 also fell for pedestrians (−15% admissions). Soften. |

## 6. Open questions and data checks to run

1. **Age-standardise** the national rate (2011 vs 2021, direct standardisation) and by road user. Tests C1/C4.
2. **Shift-share** the +5,472 rise by road user × age group × remoteness. Tests C3, C4, C8.
3. **Stable-series states:** national trend excluding NSW and Vic, and the same states' deaths. Sizes the C7 break.
4. **Break sizing:** monthly NSW counts around July 2017 and Vic around July 2012.
5. **Qld/Tas/NT:** average bed days per case by state (2016–21 only) and any rise in 0–1-day stays. If the rise is mostly short stays, suspect admission practice.
6. **Car drivers +22% vs passengers −7%:** check the driver share of car occupants by year (occupancy hypothesis).
7. **Cyclists and motorcyclists by counterparty:** single-vehicle (no counterparty) share. A large single-vehicle share points to infrastructure surface and falls rather than motor traffic.
8. **Exposure:** BITRE Yearbook VKT 2010–11 and 2018–19; National Cycling Participation Survey. Admissions per billion km for cars.
9. **Transfers/duplicates:** read the BITRE data dictionary on inter-hospital transfers and readmissions.
10. **Update:** the site should state post-2021 deaths and admissions (BITRE Road Trauma Australia 2024 exists) so "falling" is not outdated.

## 7. References

[V] = opened and cited claim read. [S] = search snippet or abstract only; confirm before use.

1. [V] Beck B, Cameron PA, Fitzgerald MC, et al. Road safety: serious injuries remain a major unsolved problem. Med J Aust 2017;207(6):244–249. https://www.mja.com.au/journal/2017/207/6/road-safety-serious-injuries-remain-major-unsolved-problem (Victoria 2007–15: deaths ~−4%/yr; major trauma IRR 1.01; cyclists IRR 1.08; DALYs −13% overall, +56% cyclists.)
2. [V, abstract figures] Cameron PA, Gabbe BJ, et al. A statewide system of trauma care in Victoria: effect on patient survival. Med J Aust 2008;189(10). https://www.mja.com.au/journal/2008/189/10/statewide-system-trauma-care-victoria-effect-patient-survival (adjusted OR 0.62, 95% CI 0.48–0.80.)
3. [S] Commonwealth of Australia. National Road Safety Strategy 2021–30. https://www.roadsafety.gov.au/sites/default/files/documents/National-Road-Safety-Strategy-2021-30.pdf (−50% deaths, −30% serious injuries; interim; previous strategy fatality target not met.) 3b. [S] Mid-term Review of the NRSS 2021–30 (Office of Road Safety). https://www.officeofroadsafety.gov.au/sites/default/files/documents/Mid-term-Review-of-the-National-Road-Safety-Strategy-2021-30.pdf (no agreed serious-injury definition.)
4. [S] Australian Government response to the Joint Select Committee on Road Safety. https://www.infrastructure.gov.au/department/media/publications/australian-government-response-joint-select-committee-road-safety-report-improving-road-safety
5. [V] ANCAP. AEB ADR release. https://www.ancap.com.au/media-and-gallery/releases/aeb-adr (ADR 98/00 and 98/01; March 2023/March 2025; 89.5% availability; 580 lives, 20,400 serious injuries.)
6. [S] Transport for NSW. Serious injuries. https://www.transport.nsw.gov.au/roadsafety/statistics/serious-injuries (mid-2017 ED-only change; series recast.)
7. [V news summary; paper S] Soltani A, et al. Human cost, machine insight: a data-driven analysis of Australian road crashes. Case Studies on Transport Policy 2025, doi 10.1016/j.cstp.2025.101440. News: https://techxplore.com/news/2025-06-road-injuries-australia.html
8. [S] BITRE. Hospitalised injury data dictionary (Sept 2023). https://bitre.gov.au/sites/default/files/documents/hospitalised-injury-data-dictionary-september-2023.pdf
9. [S] Queensland Health. Emergency department short term treatment areas. https://www.health.qld.gov.au/system-governance/policies-standards/guidelines/emergency-dept-short-term
10. [S] AIHW. Variation in hospital admission policies and practices. https://www.aihw.gov.au/reports/hospitals/variation-hospital-admission-policies-practices/summary
11. [S] AIHW. Transport accidents. https://www.aihw.gov.au/reports/injury/transport-accidents
12. [S] Independent Inquiry into the NRSS 2011–20 (Sept 2018). https://www.roadsafety.gov.au/node/69
13. [S] ITF. Australia road safety country profile 2024. https://www.itf-oecd.org/sites/default/files/australia-road-safety.pdf; AAA benchmarking (advocacy). https://www.aaa.asn.au/wp-content/uploads/2026/04/AAA_QBR_March_2026_web.pdf
14. [V, secondary blog of BITRE data] Charting Transport. https://chartingtransport.com/2019/12/30/update-on-australian-transport-trends-december-2019 14b. [S] BITRE Yearbook 2025. https://www.bitre.gov.au/sites/default/files/documents/bitre-yearbook-2025.pdf
15. [S] Austroads. A National Approach to Measuring Non-fatal Crash Outcomes, Stage 2 (AP-R694-23). https://austroads.gov.au/publications/road-safety/ap-r694-23; Stage 1 (AP-R599-19). https://austroads.gov.au/publications/road-safety/ap-r599-19
16. [S] AIHW. E-scooter and e-bike injuries and deaths in Australia (e-bikes coded as motorcycles). https://www.aihw.gov.au/reports/injury/e-scooter-e-bike-injuries-deaths-in-australia/contents/understanding-injury-trends-data-limitations
17. [S] AIHW. Older Australians demographic profile (about 14% in 2011, 17% in 2021 by Census). https://www.aihw.gov.au/reports/older-people/older-australians/contents/demographic-profile
18. [S] BITRE information sheet (older road users; attribution inferred). https://www.bitre.gov.au/sites/default/files/is_50_amended_2016_III.pdf
19. [S] MUARC. ECIS Report 1 (Nov 2020) and Fact Sheets. https://www.monash.edu/muarc/ecis ; https://www.monash.edu/muarc/news-and-events/articles/major-study-reveals-factors-causing-serious-injuries-on-victorian-roads (could not open; figures from search summaries)
20. [V] Flinders University. Crunchtime for road accident data (Soltani, Harrison et al. systematic review, Accident Analysis & Prevention vol 197, 2024). https://news.flinders.edu.au/blog/2024/02/15/crunchtime-for-road-accident-data/
21. [S] Beanland et al. 2013 and Wundersitz 2019 on distraction. https://researchportalplus.anu.edu.au/en/publications/driver-inattention-and-driver-distraction-in-serious-casualty-cra/
22. [S] Elvik R. Road safety effects of roundabouts: a meta-analysis. https://toi.brage.unit.no/toi-xmlui/handle/11250/2603684 ; 22b. [S] NZTA safe system case study (quotes Austroads). https://nzta.govt.nz/assets/Safety/docs/road-to-zero/safe-system-case-study-rural-roundabouts.pdf
23. [S] Austroads. Centre-of-road wire rope barrier evaluation (AP-T135-09). https://austroads.gov.au/publications/road-design/ap-t135-09 ; 23b. [S] USQ narrow-median WRB thesis. https://sear.unisq.edu.au/40644/
24. [S] Austroads. AusRAP FAQs. https://austroads.gov.au/safety-and-design/road-safety/ausrap/ausrap-faqs ; iRAP [V]: Action Plan 80% of travel on 3-star roads. https://irap.org/?p=3720
25. [V] Wilson C, et al. Speed cameras for the prevention of road traffic injuries and deaths. Cochrane 2010, doi 10.1002/14651858.CD004607.pub4. https://www.cochrane.org/CD004607/INJ_speed-cameras-prevention-road-traffic-injuries-and-deaths
26. [S] Kloeden, Woolley, McLean. CASR034 (2006), 50 km/h default limit. https://digital.library.adelaide.edu.au/dspace/handle/2440/36456
27. [S] Grundy C, et al. 20 mph zones in London. BMJ 2009;339:b4469. https://pubmed.ncbi.nlm.nih.gov/20007666/
28. [V, existence only] Vehicle Standard (ADR 107/00 – Emergency Lane Keeping Systems) 2026. https://www.legislation.gov.au/F2026L00278/asmade/interactions
29. [V, industry body] AFMA. Lane keep assist to become mandatory. https://afma.org.au/lane-keep-assist-to-become-mandatory-on-new-australian-vehicles/
30. [S] Fildes B, et al. Accid Anal Prev 2015;81:24–29, doi 10.1016/j.aap.2015.03.029 (AEB −38% rear-end crashes).
31. [S] Scully J, Newstead S. Follow-up evaluation of ESC in Australasia (MUARC 306). https://www.monash.edu/muarc/archive/our-publications/reports/muarc306
32. [S] Teschke K, et al. Route infrastructure and bicycling injuries. Am J Public Health 2012, doi 10.2105/AJPH.2012.300762 (from https://econpapers.repec.org/RePEc:aph:ajpbhl:10.2105/ajph.2012.300762_8).
33. [S] Victorian trauma system and road-transport burden (Monash/VSTORM; full citation not confirmed). https://www.monash.edu/__data/assets/pdf_file/0013/2999299/VSTORM-PUBLICATIONS_2016_2018-1Aug.pdf
34. [S] ARSC 2018 Victorian pilot data linkage. https://archive.acrs.org.au/article/victorian-pilot-data-linkage-match-rates-and-serious-injury-metrics-sustained-in-on-road-transport-crashes
35. [S] National Road Safety Data Hub, hospitalised injuries. https://datahub.roadsafety.gov.au/progress-reporting/hospitalised-injuries
36. [V, advocacy] ACRS. NRSS Mid-term Review must be a turning point (deaths 1,129 in 2021 to 1,306 in 2025). https://acrs.org.au/nrss-mid-term-review-must-be-a-turning-point-for-australias-road-safety-strategy/
