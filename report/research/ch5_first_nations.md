# Chapter 5 — Who is left behind (First Nations people): causes and countermeasures

Research office note, 2026-12-02. Language: "First Nations people" / "Aboriginal and Torres Strait Islander people"; structural causes, not group behaviour. Grades A–D and [V]/[S] as in RESEARCH_PLAN.md. "Own analysis" = computed by us from `Datas/First-Nations-hospitalised-injuries-2023.xlsx` (tables T1–T5 and the 6-monthly `raw` sheet) or from the `data/processed` CSVs; the cut is named each time.

## 0. Summary for the minister (≤150 words)

The recorded rise (1,167 to 2,220 admissions, +90%) is mostly real in direction but overstated in size. Population growth explains about +22 points. A generous identification correction (hospital completeness rising from the 88% measured in 2011–12 to 100%) adds at most about +14 points. Roughly 60% of the rise in counts survives both. The per-person rise is probably +30% to +55%, not the headline +56% or more. The 2011 "level with everyone else" is not credible: age-standardised AIHW data already showed serious land-transport injury about 1.3 times the non-Indigenous rate in 2010–15. Structural drivers are remoteness and road environment, licensing barriers, and exposure as passengers, pedestrians and motorcyclists. Community-led licensing support works for licences, but no programme has shown fewer crashes or injuries. Fund it with proper evaluation, alongside safer roads and child and adult restraint programmes.

## 1. The problem in our data

From `KEY_NUMBERS.md` and `ch5_first_nations_trend.csv` / `ch5_first_nations_profile.csv`:

- First Nations admissions 1,167 (2011), 1,669 (2016), 2,220 (2021): +90%. Non-Indigenous 31,997 to 36,755: +15%. ABS back-cast First Nations population 806,090 / 898,515 / 983,709 (+22%).
- Crude rate per 100,000: First Nations 144.8 / 185.8 / 225.7; non-Indigenous 148.6 / 157.5 / 148.8. Crude ratio 0.97 (2011), 1.18 (2016), 1.52 (2021) (own analysis, trend CSV).
- Pooled 2016–21: pedestrians 11.0% of First Nations admissions vs 6.3%; 24.0% of First Nations patients live in Remote areas vs 1.8% (2,767/11,539; 3,949/215,229); remote survivors stay 6.1 days vs 4.9 (non-Indigenous remote) and 5.1 (First Nations, Major Cities).

Caveats that matter for this chapter: Victoria (2012) and NSW (2017) admission-policy series breaks lower later counts for both groups (data dictionary [2]); status not stated and `n.p.` cells are excluded; remoteness is the patient's residence; the 2011 and 2016 denominators are ABS back-cast values that assume 2021-level identification throughout [3]; there are no exposure data.

Own analysis, "not stated" records (T1: Total minus First Nations minus non-Indigenous): 869 (2.6% of all admissions) in 2011, 830, 748, 698, 709, 610, 576, 462, 528, 490, 530 (1.3%) in 2021. So the not-stated pool shrank by 339 while the First Nations count grew by 1,053.

## 2. Possible causes

### C1 Better identification of Indigenous status in hospital records (Type: measurement)   Evidence grade: B that under-identification exists; D that it changed much in 2011–21   Fit with our data: partial

- Mechanism: First Nations patients recorded as non-Indigenous in earlier years and correctly recorded later would raise counts with no change in injuries.
- Evidence for: AIHW's 2011–12 study estimated 88% of Indigenous patients were correctly identified in public hospitals (NSW 80%, Vic 78%, Qld 87%, WA 96%, SA 91%, Tas 64%, ACT 58%, NT 98%), and 77% in Major Cities vs 99% in Very Remote areas [7]. The earlier follow-up gave 89% for 2007–08 (search summary [S], consistent with [7]'s statement that quality was similar to a prior study). A NSW linkage study found hospital records had sensitivity 84% for Aboriginality, and 16% of self-identified Aboriginal patients were not flagged in any linked record [8]. Linkage reviews show identification improved after 2000 in Western Australia and that under-identification is larger in urban residents [9]. Own analysis: First Nations admissions rose most in Major Cities (+116%, 368 to 795) and Regional (+95%) and least in Remote (+52%, 330 to 503), while non-Indigenous Remote fell (-24%) (T4). That pattern is what better urban identification would produce. The not-stated pool also shrank (section 1).
- Evidence against / limits: Identification effects are bounded. Going from 88% to 100% completeness lifts counts by at most 1/0.88 = +13.6%, about +160 of the +1,053 increase (own arithmetic). I found no national estimate of identification after 2011–12, so a change over 2011–21 is a hypothesis, not a finding. Own analysis: the rise is gradual by half-year (e.g. 559, 608, 648, 756 admissions per half-year across 2011–12), not a single step, and it is concentrated in ages 17–64 (+112%, 90% of the rise) with ages 0–7 flat (92 to 86). Remote residents, where completeness was already about 99%, still rose +52% while the First Nations population grew +22% overall.
- Testable in BITRE data?: Partly, done above (remoteness and not-stated pattern). A cleaner test needs state-level First Nations counts (NSW, Vic and Qld had the lowest completeness) and NT/WA/SA-only series (highest completeness): if the rise is similar in NT/WA/SA, it is real.

### C2 Denominator choice and the 2016→2021 Census jump (Type: measurement)   Grade: B   Fit: partial

- Mechanism: ABS back-casts start from the 2021 base and reverse-survive it, with "no identification change" assumed [3]. If more people identify in 2021 than in 2011, the back-cast 2011 population (806,090) includes people who would not then have been counted as First Nations in hospital records, so the 2011 rate is understated and the rise overstated.
- Evidence for: The ABS 2021-based 2011 figure is 806,090; the older 2011 Census-based estimate was 669,900 (`data/supplementary/SOURCES.md`). Census counts rose 649,171 to 812,728 (2016–21); the ABS attributes 56.5% of that increase (92,471 people) to non-demographic change, which includes changing identification, coverage and response [4]. In the Census longitudinal data, 27.3% of people who identified in at least one of 2011, 2016 and 2021 were newly identifying in 2016 or 2021, and 7.5% stopped identifying [5]. Own analysis: with the 669,900 denominator the 2011 rate is 174.2, so 2011 to 2021 is +30% instead of +56%.
- Evidence against / limits: The truth lies between the two denominators; which is right depends on whether hospital identification tracked census identification, which is unknown. Rates should be reported as a range (+30% to +56% before any numerator correction).
- Testable in BITRE data?: No (needs ABS series). Report both denominators; check the rise 2011–16 separately from 2016–21 (First Nations counts +43% then +33%, own analysis T1).

### C3 Age structure (Type: measurement/confounder)   Grade: B   Fit: the premise needs correcting

- Mechanism: First Nations people are much younger (median age 24 vs 38.9 in 2021 [3]); road-injury rates peak in young adults.
- Evidence for / against, in two parts. Level: the First Nations population is about one-third children (0–14: 33%), who have low road-injury rates, so the young structure does not obviously inflate the crude rate; it could understate the gap. Direct support: AIHW's age-standardised serious land-transport injury ratio was 1.3 in 2010–11 to 2014–15 [10], while our crude 2011 ratio is 0.97. For deaths, age makes little difference: crude 12.7 vs 4.6 per 100,000 (2012–21, ratio 2.8) [21] against age-adjusted 12.0 vs 4.2 (2017–21, ratio 2.9) [22]. I could not compute our own age-standardised ratio: BITRE age bands (0–7, 8–16, 17–25, 26–39, 40–64, 65+) do not match ABS bands and I did not obtain non-Indigenous population by age. Trend: own analysis, holding 2011 First Nations age-specific counts fixed and applying ABS back-cast growth by age band (T3 and [3]; bands matched approximately) gives an expected 2021 count of 1,436 (+23%), against population growth of +22% and an actual +90%. Changing age mix explains about one percentage point of the trend.
- Testable in BITRE data?: Partly (done). A proper age-standardised ratio needs ABS age-specific population for both groups and matching age bands.

### C4 Remoteness, distance and road environment (Type: real-world)   Grade: B   Fit: consistent

- Mechanism: Long trips on high-speed rural and unsealed roads, fixed roadside hazards, animals, fatigue, and long distance to care.
- Evidence for: In NSW linked hospital and death data (2001–07), Aboriginal people had road-injury incidence 1.18 times that of non-Aboriginal people, but 1.00 (0.96–1.04) once geographic clustering was modelled [14]. AIHW (2010–15) found age-standardised fatal and serious injury rates rose with remoteness for both groups, and that serious-injury rates for non-Indigenous Australians exceeded First Nations rates in every remoteness area except Major Cities [10]. Age-adjusted road death rates in 2017–21 ranged from 6.2 per 100,000 (Major Cities) to 26.2 (Very Remote) [22]. In WA, 45% of fatal First Nations car-occupant injuries involved fixed or stationary objects and 34% non-collision crashes, against 44% non-collision and 41% other-vehicle collisions for non-Aboriginal people; unsealed roads and long distances are named risk factors [17]. A South Australian trauma-registry study of First Nations adults (127 admissions, 2018–23) found 60% of crashes on roads with speeds of 60 km/h or more [19]. Own analysis (T5): fixed-object plus non-collision crashes were 50% of First Nations admissions in 2021 (1,111/2,220) vs 41% for non-Indigenous (15,016/36,755).
- Evidence against / limits: Geography is residence, not crash location (our data and [14]). It explains the level, not obviously the trend: remote admissions rose least.
- Testable in BITRE data?: Yes. T4: the First Nations share of all admissions in Remote areas rose from 29.5% to 45.6% (2011 to 2021) and in Major Cities from 1.7% to 3.1%. T5: single-vehicle shares as above. A rate test needs ABS First Nations population by remoteness.

### C5 Driver licensing barriers and unlicensed driving (Type: real-world, structural)   Grade: C (mechanism well described; no causal estimate on crashes)   Fit: untested

- Mechanism: Barriers to a licence (identity documents such as birth certificates, cost, no licensed supervisor or roadworthy car for the hours, literacy and test design, distance to test centres, fines leading to suspension and then unlicensed driving) leave more people driving unlicensed, without driver training, and exposed to criminal penalties.
- Evidence for: A systematic review of 12 publications found an "endemic lack of licensing access for Aboriginal people" tied to financial hardship, unmet cultural needs and an inequitable system [24]. In 20–40% of First Nations fatal crashes the driver is unlicensed, "a significantly higher number" than other Australians [23, 22]. In NSW linked crash-and-health data, holding a standard licence and wearing a seatbelt were protective against serious injury [18]. A North Queensland interview study found Indigenous crash participants more often unemployed and unlicensed, and attributed differences "largely" to hardship and transport disadvantage through lack of access to licensing [15]. ALRC found First Nations people were suspended for fine default at over three times the non-Indigenous rate (NSW Auditor-General 2013) and are more often imprisoned for driving while disqualified in a WA study [31].
- Evidence against / limits: Evidence is observational and largely qualitative. Unlicensed status is recorded after a crash; reverse causation and confounding are likely. No study estimates how many injuries more licensing would prevent.
- Testable in BITRE data?: No (no licence field). Indirect: adults 17–64 supply 90% of the First Nations rise (own analysis, T3), which fits driving-related exposure but does not prove it.

### C6 Vehicles, restraint use and overcrowding (Type: real-world)   Grade: C (seatbelt), D (vehicle quality)   Fit: consistent but untested

- Mechanism: Older, poorly maintained or less safe vehicles; more occupants than seats; non-use of seatbelts and child restraints; rollovers and ejection; unaffordable roadworthy cars.
- Evidence for: A review reports Indigenous road users are about three times less likely to wear seatbelts, and 21% of Indigenous motor-vehicle occupants killed were unrestrained, linked to overcrowding and to licensing and cost barriers [16]. The WA review lists "lack of access to safe vehicles, car maintenance, overcrowded, defective and old vehicles" as risk factors [17]. In NSW, seatbelt wearers were eight times more likely to have no or minor injury [18 news].
- Evidence against / limits: I found no Australian study measuring vehicle age, registration or ANCAP ratings in remote First Nations fleets, so vehicle quality is a hypothesis (D). One search summary suggested vehicle and road factors contributed little once human factors were accounted for in North Queensland; the abstract I read does not say this, so I do not rely on it.
- Testable in BITRE data?: Weakly. Car occupants were 54.5% of First Nations admissions and rose +88% (T2); non-collision crashes (rollover proxy) +105% (T5). No restraint field.

### C7 Pedestrian exposure (Type: real-world)   Grade: B for the higher risk, but not a driver of the trend   Fit: consistent with the profile, not the rise

- Mechanism: Walking is a main mode in many communities and towns; footpaths, lighting and crossing facilities are absent or poor; people walk on roads and edges at night.
- Evidence for: In NSW 2001–07 Aboriginal pedestrian injury incidence was 1.96 times (1.75–2.19) the non-Aboriginal rate in almost all local areas [14]. AIHW: serious-injury ratio for pedestrians 2.9 vs 1.2 for car drivers (2010–15) [10]. WA review: Aboriginal pedestrians 2.8 times as likely to be seriously injured [17]. NSW 2005–23: pedestrians about 10% of serious injuries but 15% of maximum-severity injuries, about double the general NSW rate (as reported by UNSW) [18 news].
- Evidence against / limits: Own analysis (T2): First Nations pedestrian admissions rose only 180 to 235 (+31%, 5% of the total rise) while non-Indigenous pedestrians fell (-18%). Pedestrians explain the profile (Panel B) but not the widening.
- Testable in BITRE data?: Yes, done. Pedestrian average stay is 8.3 days (First Nations) vs 10.6 (non-Indigenous), 2016–21 (profile CSV), so older-pedestrian severity (Chapter 3) does not drive the First Nations pattern.

### C8 Motorcycle and trail-bike riding (Type: real-world; mechanism unknown)   Grade: D   Fit: strongly flagged by our data

- Evidence: Own analysis (T2): First Nations motorcyclist admissions rose 187 to 520 (+178%), accounting for 32% of the total rise (333 of 1,053); non-Indigenous motorcyclists +15%. The 2020 jump in First Nations admissions (1,856 to 2,290, +23%, while non-Indigenous fell 6%) is mostly motorcyclists (353 to 545, +54%; `raw` sheet half-years: 186 in 2019 H2 to 297 in 2020 H2). NSW linked data report a fourfold rise in Aboriginal motorcyclist injuries and cite higher off-road motorbike use [18 news]. In 2001–07 Aboriginal motorcycle injury incidence was lower (IRR 0.64) [14], so this is a shift.
- Evidence against / limits: No published explanation was found. Candidates (more riders, licensing and helmet gaps, road vs trail exposure, changes in recording) are untested. "Traffic" admissions here are public-road events.
- Testable in BITRE data?: Yes, partly: motorcyclists by age, remoteness and state (needs a new data request; our workbook gives no cross-tabs).

### C9 Alcohol and other impairment (Type: real-world, structural context)   Grade: C   Fit: untested

- Evidence: North Queensland: Indigenous crash participants were more often recent drink drivers or passengers of drink drivers, and were more often alcohol dependent; the authors tie this to hardship and transport disadvantage [15]. The WA review cites an NT study with relative risk of alcohol-related crash of 2.8 (CI 1.6–4.7) and notes that alcohol harm needs strategies beyond road safety [17]. Alcohol was involved in 56.5% of trauma deaths in the Top End (all residents; not First Nations-specific) [20].
- Limits: Alcohol is a population-wide factor in rural and remote trauma; it should be framed through supply, availability, remoteness and justice-system context, not individuals. Evidence for any specific road-safety effect on First Nations injury rates is thin.
- Testable in BITRE data?: No (no alcohol field).

### C10 Access to post-crash care (Type: real-world; affects severity, not incidence)   Grade: C for delay, D for effect on stays   Fit: partial

- Evidence: In a South Australian trauma-registry sample of First Nations adults, 32% arrived at hospital more than 12 hours after injury; median stay 9 days; 52% had Injury Severity Score above 12 [19]. The WA review lists poorer telecommunications delaying emergency alerts, longer retrieval distances and reduced access to rehabilitation [17]. In the Top End, trauma death rates were 119.1 per 100,000 in remote areas vs 38.1 in accessible areas [20].
- Limits: Longer stays may reflect severity, transfers (stays are counted by hospital episode), or social factors in discharge. Own analysis (bed days per admission, T1 `bed_days`; comparable from 2016): First Nations 5.4 (2016) to 6.0 (2021) days while non-Indigenous fell 5.6 to 4.9. Remote First Nations survivors stay 6.1 vs 5.1 (Major Cities).
- Testable in BITRE data?: Partly (average stay by remoteness, above). Cannot separate transfers from severity.

### C11 Social determinants, colonisation and systemic factors (Type: real-world, underlying)   Grade: C   Fit: not testable

- Evidence: The licensing review and the 2024 expert commentary link licensing barriers to the history and enforcement of licensing law, literacy barriers and mistrust, cost, identity documents, unaffordable vehicles and a shortage of instructors able to work with communities [24, 21]. About one in 20 Aboriginal people in prison is serving a sentence for unlicensed driving or licence offences (as stated in [21]; underlying source not named in the article, so treat as [S]).
- Limits: These are conditions that shape C4–C9. They cannot be tested with BITRE data and should be framed as the reason community control matters.

## 3. Ranking of causes

| Cause | Grade | Likely share of the rise | Why |
|---|---|---|---|
| Population growth (back-cast) | B | Major (about 22 points of the +90%) | ABS back-cast +22% [3]; denominators are uncertain |
| C1 Identification improvement | B/D | Contributing, bounded | At most about +14 points if 88% to 100%; no post-2012 national data; urban pattern fits |
| C2 Denominator choice | B | Large for the rate, none for the count | +30% vs +56% depending on denominator |
| C3 Age structure | B | Minor for the trend | About 1 point (own analysis); may understate the level of the gap |
| C4 Remoteness and road environment | B | Major for the level; minor for the trend | Explains the gap in NSW linked data (IRR 1.18 to 1.00) [14] |
| C5 Licensing barriers | C | Unclear, plausibly major | Adults drive the rise; 20–40% of fatal crashes with unlicensed driver; no causal estimate |
| C8 Motorcycles and trail bikes | D | Contributing (32% of the rise) | Our data point to it; no mechanism evidence |
| C6 Vehicles and restraint | C/D | Contributing | Car occupants 51% of the rise; no fleet data |
| C7 Pedestrians | B | Minor for the trend | 5% of the rise |
| C10 Post-crash care | C | Affects severity | Not incidence |
| C9 Alcohol | C | Unclear | No field |
| C11 Social determinants | C | Underlying | Not testable |

Own illustrative arithmetic on the +1,053 increase: population growth (+22% of 1,167) about 257; a generous identification correction at most about 160; the remaining roughly 600 (about 57%) is a rate increase. This is a bound, not an estimate.

## 4. Countermeasures

### S1 Community-led licensing support (Driving Change model)   Evidence grade: C for licences gained; D for crashes or injuries

- What and who: Aboriginal-led local delivery of help with identity documents, learner permits, supervised driving hours with volunteer supervisors, case management and test support. Driving Change (NSW, The George Institute with 12 local community organisations such as Tribal Warrior, SACYA, TIDE, Dubbo and Griffith Aboriginal Lands Councils [27]) is the model. State governments fund; community organisations deliver.
- Effect: Process evaluation of 984 clients: those with supervised practice were 2.4 times (1.9–3.1) more likely to get a licence; those with high case management 1.8 times (1.3–2.6) [25]. 400+ licences gained and 3,300 practice hours by 2017 [27 news]. Among respondents (27% response) clients who got an independent licence were 2.5 times (1.22–5.24) more likely to report a new job [26]. No comparison group; no crash or offence outcomes.
- Australian applicability and examples: NSW (4 urban and 7 regional sites, 2013–16) [26]. The systematic review recommends systemic change as well as programmes [24].
- Cost, time, equity, risks: Cost data not found. Licensing takes many months to years through the graduated system. Risks: licences without a vehicle, staff turnover, short funding cycles.
- Addresses: C5, C11, indirectly C6.
- Website line: "Community-run licensing support helps people get licences. Whether it cuts crashes is not yet measured."

### S2 Remote government licensing services (DriveSafe NT Remote; On the Right Track, SA)   Evidence grade: C

- What and who: Government-delivered licensing services in remote communities. DriveSafe NT Remote was implemented by the NT Government [28]. On the Right Track (SA Department for Infrastructure and Transport) has Aboriginal staff and serves the APY and Maralinga Tjarutja Lands [29]. They are not community-controlled.
- Effect: DriveSafe: process evaluation found a greater increase in licences at intervention sites than other remote areas, with a dose-response relationship [28]. About 3,433 learner and 1,086 provisional licences by 2016 (news summary [S]). On the Right Track: more than 2,900 people assisted, 1,111 learner permits and 360 provisional licences as of September 2023 [29]; the 2023 evaluation was qualitative, 50+ interviews [29]; I could not open the report itself [S].
- Applicability: Remote Australia. Cost, time and risks as S1. No crash outcomes.
- Addresses: C5, C4.
- Website line: "Taking licensing into remote communities raised licence numbers in the NT and SA; effects on crashes are unmeasured."

### S3 Fine and suspension reform, diversion and sentencing change   Evidence grade: D for road injuries; C for justice outcomes

- What and who: States should work with First Nations organisations to avoid licence suspension for fine default (ALRC Recommendation 12-2 and paragraph 12.44), use hardship discretion and Work and Development Orders (WDOs) [31].
- Effect: NSW 2017 gave State Debt Recovery discretion to skip suspension for "vulnerable" people; WDOs began in 2009, 4,875 were approved for First Nations participants in 2016–17 (21% of all) and a 2015 evaluation found the scheme met its objective [31]. NSW 2021 licence-disqualification reforms were assessed by BOCSAR for sentencing and reoffending [S: report found via search, not opened]. I found no evaluation of the effect of removing fine-default suspension on licence holding, unlicensed driving, crashes or injuries.
- Applicability: State law reform. Cost is low to government but forgoes fine revenue.
- Addresses: C5, C11.
- Website line: "Ending licence loss for unpaid fines is recommended by the ALRC; its effect on road injuries is not yet measured."

### S4 Child restraint programmes through Aboriginal community-controlled services (Buckle-Up Safely)   Evidence grade: B for the method in general; D-to-C for First Nations communities

- What and who: Staff training, parent education, hands-on demonstration, subsidised seats and free fitting, delivered through ACCHSs and local organisations; NSW Health funded; The George Institute [35].
- Effect: In a cluster randomised trial of 28 early childhood centres in low-income Sydney areas (not First Nations-specific), 43% vs 31% of children were optimally restrained (p=0.01), and 43% vs 17% among non-English-speaking families [32]. In a pilot in a regional setting where 31% of children were Aboriginal, children had odds 2.06 (1.09–3.90) of a better restraint category vs matched controls [33]. A pilot in two Aboriginal Community Controlled Health Services supplied 33 families with seats and found the programme acceptable; the authors said impact needs a larger trial [34]. The 12-community NSW delivery gave out about 550 seats to over 1,000 families [27 news]; I found no published effect on restraint use.
- Limits: Children aged 0–7 are 86 of 2,220 admissions (4%) and have not risen, so this does not move the headline rate. A systematic review found few evaluated Indigenous child injury programmes [36].
- Addresses: C6.
- Website line: "Restraint programmes run with Aboriginal health services work in trials elsewhere; results in First Nations communities are still awaited."

### S5 Safer rural and remote roads and roadsides   Evidence grade: B (rural roads generally)

- What and who: Sealed shoulders, audible edge lines, barriers, sealing of community access roads; state and federal road agencies and local councils, with community priorities.
- Effect: Albany Highway quasi-experiment: all-severity crashes -58%, casualty crashes -80%, benefit-cost ratio 40.3 (13 sites) [37]. WA statewide rural run-off-road programme (about 1,000 km): run-off-road crashes -35.5%, KSI -25.5%, benefit-cost ratio 2.1 (preliminary evaluation; search summary [S] [38]). BITRE Research Report 158 (2025) argues standard cost-benefit analysis undervalues low-traffic remote roads and proposes equity-based assessment [39, S].
- Applicability: Transferable in principle; not evaluated specifically for community access roads.
- Cost, time, equity: High capital cost, years. Remote residents bear more risk (C4). Risk: low-volume roads are routinely excluded by standard cost-benefit tests.
- Addresses: C4, C10.
- Website line: "Sealing shoulders and adding edge lines cut rural crashes by about a quarter to a half in Western Australia."

### S6 Safer walking in communities and towns (footpaths, lighting, safe crossing)   Evidence grade: D

- What and who: Local councils and community housing and infrastructure bodies; community-designed.
- Effect: A Fitzroy Crossing project (street lighting, signage, footpaths, local-language radio, reflective bands) had no road injury in the first six months vs at least one every six months in the previous five years; no post-project evaluation [17]. No controlled evaluation found.
- Addresses: C7. Given C7's small role in the trend, treat as an equity measure.
- Website line: "Footpaths and lighting in communities are promising but unevaluated."

### S7 Safe, affordable vehicles and community transport   Evidence grade: D

- What and who: Access to roadworthy registered vehicles, community-controlled transport and licensed-driver pools, fewer people having to ride in overloaded cars; state and local government with community organisations.
- Effect: Barriers to roadworthy vehicles are documented [23, 17]; I found no evaluation of a fleet or vehicle-access programme. A review proposes community-based solutions built on Indigenous ways of knowing for passenger safety [16].
- Addresses: C6, C5, C11.
- Website line: "Safe vehicles and transport options are a named need; no programme has been measured yet."

### S8 Retrieval, trauma care and communications in remote areas   Evidence grade: D (for First Nations remote road trauma)

- What and who: Health systems, retrieval services (RFDS, CareFlight), telecommunications; culturally safe care.
- Effect: Delays are documented [19, 17, 20]. I found no source giving the effect size of faster retrieval on outcomes for First Nations road-crash patients; do not state one.
- Addresses: C10.
- Website line: "Many remote patients reach hospital late; shortening that gap is a plausible but unquantified priority."

### S9 Data: Indigenous status in crash and linked data   Evidence grade: enabler

- What and who: Record First Nations status in police crash data and link crash, hospital and licence data; AIHW-recommended correction factors [7]; Austroads proposes a minimum data set for licensing [30]. NSW's work shows linkage is feasible [18, 18 news].
- Addresses: C1, C2, C5 (makes the rest measurable).
- Website line: "Better data would show whether programmes cut injuries rather than only licences."

### S10 National strategy and community control   Evidence grade: C (policy)

- The National Road Safety Strategy 2021–30 has a First Nations priority area, stating outcomes will be addressed "in reference to the National Agreement on Closing the Gap" with formal partnerships and community control [23]. The Action Plan 2023–25 assigns the actions; I could not open its action text, so actions are not described here.
- Website line: "Programmes should be designed and run with community-controlled organisations, in line with Closing the Gap."

## 5. Fact-check of the current site

| # | Claim | Verdict | Source and note |
|---|---|---|---|
| 1 | Headline "the gap has widened" | Partly supported; needs rewording | Crude ratio 0.97 (2011) to 1.52 (2021) is arithmetic from our CSV. AIHW age-standardised injury (all causes) ratio widened 1.9 to 2.2 (2013–14 to 2022–23) [11]; but for serious land-transport injury AIHW found no significant change in 2010–11 to 2014–15 and a ratio of about 1.3 throughout [10]. The 2011 level and the size of the change depend on identification and denominators (C1, C2). |
| 2 | "In 2011 ... roughly the same per-person rate (145 vs 149)" | Needs correction | Arithmetic verified (144.8 vs 148.6, back-cast denominators). Misleading: the age-standardised serious land-transport ratio was about 1.3 in 2010–15 [10] and 1.3 in the NRSS fact sheet [23]. Using the 669,900 denominator the 2011 rate is 174. Say "recorded rates were about level in 2011 on these denominators". Also the `ni_rate_2021` fill key feeds the 2011 non-Indigenous value (149); numerically harmless, but the key name is wrong. |
| 3 | "About 1.5 times as high" in 2021 | Verified as a crude ratio | 225.7/148.8 = 1.52. State "crude" and give the age-standardised and identification caveats. |
| 4 | Pedestrians 11.0% vs 6.3%; remote 24% vs 1.8%; stay 6.1 vs 4.9 | Verified | Profile CSV (own check). Pedestrian share explains the profile, not the rise (5% of the increase). |
| 5 | Board caveat: improved identification "may explain part" | Supported but understated | See C1, C2: the denominator effect is also material. |
| 6 | Takeaway: George Institute (Driving Change), DriveSafe NT Remote, On the Right Track, Austroads "demonstrates" that on-community training, ID verification and testing, and fine-default reform "raise legal licensure and reduce unsafe unlicensed driving" | Needs correction; partly unsupported | (a) Driving Change was in 4 urban and 7 regional NSW communities, not "remote" [26]. (b) DriveSafe NT Remote and On the Right Track are government-run services (NT Government; SA DIT); the George Institute authored the DriveSafe process evaluation, it did not "research by" them [28, 29]. (c) Evidence is licences and process outcomes (supervised practice OR 2.4; DriveSafe intervention vs other remote sites, dose-response); I found no data on unlicensed driving or crashes [25, 28]. (d) Austroads AP-R594-19 is a policy and design report (literature review, jurisdiction forum, programme logic, minimum data set, benefit-cost framing), not a demonstration of effect [30]. (e) The fine-default reform claim is a recommendation (ALRC), with no outcome evaluation found [31]. |
| 7 | Buckle-Up Safely "partnering with Aboriginal Community Controlled Health Organisations to expand correct child restraint use" | Partly verified | The pilot worked with two ACCHSs (acceptable; 33 families) [34]; the 12-site NSW rollout was "in partnership with local community organisations" [35]. Proven effect on restraint use comes from a Sydney preschool trial (43% vs 31%) [32] and a mixed-community pilot (OR 2.06) [33], not an Aboriginal-specific trial. Trial design was cluster randomised, but not in Aboriginal communities. |
| 8 | "paired with remote road upgrades, pedestrian lighting, faster post-crash trauma retrieval aligned with Closing the Gap, target the root causes of remote severity" | Needs correction | The NRSS fact sheet does link action to the National Agreement on Closing the Gap [23]. Remote road upgrades have rural evidence [37]. Pedestrian lighting has one unevaluated community project [17]. Retrieval has documented delays but no effect size found [19, 20]. "Root causes of remote severity" overstates: remote First Nations stays are 6.1 vs 5.1 days, cause unknown. |
| 9 | Cite "[NRSS 2021–30]" | Verified | Priority area for First Nations people exists; fact sheet reports 30% higher hospitalisation, nearly three times higher death risk [23]. |
| 10 | Pillar 02: "Scale community-led First Nations programs (such as Driving Change, DriveSafe NT Remote, and Buckle-Up Safely)" | Needs correction | DriveSafe NT Remote is government-delivered, not community-led; Buckle-Up Safely lacks First Nations effect data. Suggest "Fund and evaluate community-led licensing and restraint programmes". |
| 11 | Hero bullet: "four proven levers ... community-led remote licensing and road upgrades" | Unsupported as "proven" | Licensing evidence is licence counts and process evaluation; the unit of outcome is not injuries. |

## 6. Open questions and data checks to run

1. State-level First Nations counts (BITRE/AIHW request): compare NT/WA/SA (completeness 91–98%) with NSW/Vic/Qld (78–87%). Similar rises support "real".
2. First Nations population by remoteness and age by year (ABS) to compute remote vs urban rates and a directly age-standardised ratio; use matching age bands and report non-Indigenous population by age.
3. Not-stated counts by state, remoteness and year (we only have the national total residual).
4. Motorcyclists by age, remoteness and state; half-year timing of the 2020 rise (`raw` sheet shows 186 to 297 in 2019 H2 to 2020 H2).
5. Request AIHW's latest Indigenous-identification completeness estimate and any correction factors after 2011–12; I found none.
6. Repeat the First Nations rates with both denominators (669,900 and 806,090) in the sensitivity note, and show 2011–16 and 2016–21 separately.
7. Confirm outcome data for On the Right Track (2023 evaluation PDF), Driving Change (any crash or offence follow-up), and Buckle-Up Safely (12-site trial results); none found.
8. Link crash, licence and hospital data (as NSW has begun) so licensing programmes can be evaluated on injuries.

## 7. References

[V] = opened and cited claim read; [S] = search snippet or metadata only. Wayback = read through the Internet Archive copy because the agency site blocked direct access.

1. [V] BITRE (2023), First Nations hospitalised injuries from road crashes, Australia 2011–2021 (workbook; own analysis). Local: `Datas/First-Nations-hospitalised-injuries-2023.xlsx` (AIHW National Hospital Morbidity Database).
2. [V] BITRE, Data dictionary: Hospitalised injuries from road crashes, September 2023 (series breaks Vic 2012, NSW 2017). Local: `Datas/hospitalised-injury-data-dictionary-september-2023.pdf`.
3. [V] ABS, Estimates and projections, Aboriginal and Torres Strait Islander Australians (2011 806,090; 2016 898,515; 2021 983,709; back-cast; no identification change; median age 24.0 vs 38.9; age table). https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/estimates-and-projections-aboriginal-and-torres-strait-islander-australians/latest-release
4. [V] ABS, Understanding change in counts of Aboriginal and Torres Strait Islander Australians: Census (649,171 to 812,728; 56.5% non-demographic). https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/census-population-and-housing-understanding-increase-aboriginal-and-torres-strait-islander-counts/latest-release
5. [V] ABS, Identification as an Aboriginal and/or Torres Strait Islander person in the Census over time, 2011 to 2021 (newly identified 11.5% and 15.8%; 7.5% stopped). https://www.abs.gov.au/articles/identification-aboriginal-andor-torres-strait-islander-person-census-over-time-2011-2021
6. [V] ABS, Aboriginal and Torres Strait Islander people: Census 2021 (812,728; median age 24). https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/aboriginal-and-torres-strait-islander-people-census/2021
7. [V, Wayback] AIHW (2013), Indigenous identification in hospital separations data: quality report, summary (88% 2011–12; state and remoteness figures). https://www.aihw.gov.au/reports/indigenous-australians/indigenous-identification-in-hospital-separations/summary
8. [V] Nelson MA et al. (2020), Accuracy of reporting of Aboriginality on administrative health data collections using linked data in NSW. BMC Med Res Methodol. DOI 10.1186/s12874-020-01152-2
9. [V] Thompson SC, Woods JA, Katzenellenbogen JM (2012), The quality of indigenous identification in administrative health data in Australia: insights from studies using data linkage. BMC Med Inform Decis Mak. DOI 10.1186/1472-6947-12-133
10. [V, Wayback] AIHW (2019), Injury of Aboriginal and Torres Strait Islander people due to transport, 2010–11 to 2014–15 (INJCAT 179; 1.3 serious, 2.7 fatal; remoteness; no significant change; Vic, Tas, ACT excluded). https://www.aihw.gov.au/reports/injury/injury-indigenous-aus-transport-2010-11-2014-15/summary
11. [V, Wayback] AIHW, Injury in Australia, First Nations people and comparison pages (age-standardised injury hospitalisation ratio 1.9 to 2.2, 2013–14 to 2022–23; transport death ASR 15.0 vs 3.5; transport hospitalisation ASR 390 per 100,000, 2022–23). https://www.aihw.gov.au/reports/injury/injury-in-australia/contents/first-nations-people and https://aihw.gov.au/reports/injury/injury-in-australia/contents/first-nations-people/the-gap
12. [V, Wayback] AIHW/NIAA, Indigenous HPF Measure 1.03 Injury and poisoning (age-standardised injury hospitalisation +40% vs +23% to 2018–19; coding changes). https://www.indigenoushpf.gov.au/Measures/1-03-Injury-and-poisoning
13. [V, Wayback] AIHW, Transport accidents (about 3,400 First Nations transport hospitalisations 2021–22). https://www.aihw.gov.au/reports/injury/transport-injuries
14. [V] Falster MO et al. (2013), Disentangling the impacts of geography and Aboriginality on serious road transport injuries in NSW. Accid Anal Prev 54:32–38. DOI 10.1016/j.aap.2013.01.015
15. [V] Edmonston C, Siskind V, Sheehan M (2020), Understanding the roles of remoteness and Indigenous status in rural and remote road trauma in North Queensland. Int J Environ Res Public Health 17:1467. DOI 10.3390/ijerph17051467
16. [V] Pammer K et al. (2021), Keeping safe on Australian roads: overview of key determinants of risky driving, passenger injury, and fatalities for Indigenous populations. IJERPH 18:2446. DOI 10.3390/ijerph18052446
17. [V] Brameld K, Meuleners L (2018), Aboriginal Road Safety: a review of issues, initiatives and needs in Western Australia, Phase 1. Curtin-Monash Accident Research Centre for the WA Road Safety Commission. https://wa.gov.au/system/files/2021-08/AboriginalRoadSafetyReviewIssuesInitiativeNeedsWPhase1_1.PDF
18. [V] Möller H et al. (2025), Road transport injury in Aboriginal and Torres Strait Islander people in New South Wales, Australia. Aust N Z J Public Health 49:100270. DOI 10.1016/j.anzjph.2025.100270. News item (extra numbers: motorcycles, seatbelts, 15% pedestrians): [V] UNSW (15 Oct 2025), https://www.unsw.edu.au/news/2025/10/first-nations-road-toll-research-prompts-call-for-community-led-safety-initiatives
19. [V] Otieno L et al. (2026), Descriptive epidemiological profile of road traffic injuries in Aboriginal and Torres Strait Islander populations in South Australia. Injury Prevention. DOI 10.1136/ip-2025-046025
20. [V] McDermott KM et al. (2017), Characteristics of trauma mortality in the Northern Territory, Australia. Inj Epidemiol. DOI 10.1186/s40621-017-0111-1
21. [V] Senserrick T, Masterton G, Haghani M (2024), First Nations people are 3 times more likely to die on the road (The Conversation, republished UWA; 791 deaths, 12.7 vs 4.6 per 100,000, 2012–21; BITRE data). https://www.uwa.edu.au/news/article/2024/september/first-nations-people-are-3-times-more-likely-to-die-on-the-road-how-to-fix-australias-transport-injustice. Commentary, not peer-reviewed.
22. [V] AIHW/NIAA, Indigenous HPF Measure 2.13 Transport (406 deaths 2017–21; age-adjusted 12.0 vs 4.2; remoteness 6.2 to 26.2; 20–40% unlicensed). https://www.indigenoushpf.gov.au/Measures/2-13-Transport
23. [V, Wayback] National Road Safety Strategy, Fact sheet: Aboriginal and Torres Strait Islander road safety. https://www.roadsafety.gov.au/node/88
24. [V] Cullen P et al. (2016), Challenges to driver licensing participation for Aboriginal people in Australia: a systematic review. Int J Equity Health. DOI 10.1186/s12939-016-0422-9
25. [V] Cullen P et al. (2018), Communities driving change: evaluation of an Aboriginal driver licensing programme in Australia. Health Promot Int. DOI 10.1093/heapro/dax036
26. [V] Porykali B et al. (2021), The road beyond licensing: impact of a driver licensing support program on employment outcomes. BMC Public Health. DOI 10.1186/s12889-021-12218-1
27. [V, Wayback] The George Institute, Driving change project page (partners). https://www.georgeinstitute.org.au/projects/driving-change. [V] UNSW news (25 Sep 2017), Spotlight on Aboriginal road safety at The George Institute (400+ licences; 550 restraints). https://www.unsw.edu.au/newsroom/news/2017/09/spotlight-on-aboriginal-road-safety-at-the-george-institute
28. [V, Wayback] Cullen P et al. (2016), 'It's exactly what we needed': a process evaluation of the DriveSafe NT Remote driver licensing program. ACRS conference abstract. https://archive.acrs.org.au/article/its-exactly-what-we-needed-a-process-evaluation-of-the-drivesafe-nt-remote-driver-licensing-program. [S] Cullen P et al. (2017), J Transp Health 4. DOI 10.1016/j.jth.2016.07.004 (metadata only). [S] NT licence totals from news summary.
29. [V, Wayback] On The Right Track (SA DIT), Evaluation report and video (Sept 2023 totals; 2023 evaluation). https://dit.sa.gov.au/ontherighttrack/remote/evaluation_report_and_video. [S] 2023 evaluation PDF not read: https://dit.sa.gov.au/__data/assets/pdf_file/0007/1273156/On-The-Right-Track-Evaluation-Report-2022-2023.pdf
30. [V, Wayback] Austroads (2019), AP-R594-19, Improving driver licensing programs for Indigenous road users. https://austroads.com.au/publications/registration-and-licensing/ap-r594-19
31. [V] ALRC (2017), Pathways to Justice, Report 133, ch. 12 Fines and driver licences (Rec 12-2; NSW 2017 discretion; WDOs). https://www.alrc.gov.au/publication/pathways-to-justice-inquiry-into-the-incarceration-rate-of-aboriginal-and-torres-strait-islander-peoples-alrc-report-133/12-fines-and-driver-licences/increase-the-efficacy-of-fine-regimes-2/
32. [V] Keay L et al. (2012), Evaluation of an education, restraint distribution, and fitting program ... a cluster randomized trial. Am J Public Health. DOI 10.2105/ajph.2012.301030
33. [V] Hunter K et al. (2014), Buckle up safely (Shoalhaven). Traffic Inj Prev. DOI 10.1080/15389588.2013.833328
34. [V] Keay L et al. (2018), Overcoming barriers to use of child car seats in an urban Aboriginal community: formative evaluation ... Pilot Feasibility Stud. DOI 10.1186/s40814-018-0351-z
35. [V, Wayback] The George Institute, Buckle Up Safely: safe travel for Aboriginal children. https://www.georgeinstitute.org.au/projects/buckle-up-safely-safe-travel-for-aboriginal-children
36. [V] Margeson A, Gray S (2017), Interventions aimed at the prevention of childhood injuries in the Indigenous populations in Canada, Australia and New Zealand: a systematic review. IJERPH. DOI 10.3390/ijerph14060589
37. [V] Meuleners LB, Hendrie D, Lee AH (2011), Effectiveness of sealed shoulders and audible edge lines in Western Australia. Traffic Inj Prev. DOI 10.1080/15389588.2010.537001
38. [S] Curtin-Monash ARC, Evaluation of the effectiveness and cost effectiveness of the rural run-off-road crash program, Western Australia (search summary only). https://wa.gov.au/government/publications/evaluation-of-the-effectiveness-and-cost-effectiveness-of-rural-run-road-crash-program-western-australia
39. [S] BITRE (2025), Assessment of road improvements in remote and regional areas, Research Report 158. https://www.bitre.gov.au/publications/2025/assessment-road-improvements-remote-and-regional-areas
40. [S] BOCSAR (2021), CJB 243, impact of driver licence disqualification reforms (found via search; not opened). https://bocsar.nsw.gov.au/content/dam/dcj/bocsar/documents/publications/cjb/cjb201-250/cjb243-report-impact-of-driver-licence-disqualification-reforms-2021.pdf
41. [V] Ivers RQ et al. (2011), Buckle up safely: a cluster randomised trial protocol (28 Sydney preschools). BMC Public Health. DOI 10.1186/1471-2458-11-16
42. [V] BITRE, First Nations Peoples road deaths (2012–2021 tables, release 13 Dec 2023; source data for [21]). https://www.bitre.gov.au/resource/road-safety/first-nations-peoples-road-deaths
