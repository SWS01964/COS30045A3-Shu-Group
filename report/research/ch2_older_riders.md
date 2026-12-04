# Chapter 2 — Older riders: causes and countermeasures

Research office note, 2 Dec 2026. Evidence grades A–D and [V]/[S] marks follow `RESEARCH_PLAN.md` (V = source opened and the cited claim read; S = search snippet only, confirm before it goes on the website). "Own analysis" means the research office ran the numbers on the BITRE raw sheet; it is preliminary and should be repeated in `DATA_CHECKS.md`.

## 0. Summary for the minister (≤150 words)

Hospital admissions of cyclists aged 65+ rose about 2.4 times between 2011–13 and 2019–21. About 30% of that is a bigger older population; the rest is a per-person rise of about 84%. No single cause is proven. The best-supported picture is that older Australians are riding more per person (participation surveys cannot confirm this), they are far more likely than younger riders to be admitted and fractured in any fall or crash, and e-bikes added to the rise after 2017. Single-bicycle falls are about 44% of older-cyclist admissions, a share that did not change, so they are a constant burden rather than the trend driver. Evidence that any countermeasure cuts older-rider injuries is thin. Separated routes work against motor-vehicle collisions (one strong Canadian study, mixed Cochrane evidence). Path maintenance, e-bike training and falls prevention are plausible but untested for cyclists. Missing e-bike and exposure data is the first thing to fix.

## 1. The problem in our data

From `KEY_NUMBERS.md` and `ch2_age_roaduser.csv` (BITRE "Traffic" hospitalisations, 3-year averages 2011–13 vs 2019–21):

| Group | Avg 2011–13 | Avg 2019–21 | Count change | Per-person change |
|---|---|---|---|---|
| Cyclists 65–74 | 281 | 669 | +138% | +78% |
| Cyclists 75+ | 98.7 | 238.7 | +142% | +92% |
| Cyclists 65+ combined | 379.7 | 907.7 | +139% (x2.39) | +84% (own sum: population 3.21m to 4.18m, +30%) |
| Cyclists 40–64 | 2,230 | 3,240 | +45% | +34.5% |
| Motorcyclists 65–74 / 75+ | 177 / 52 | 388 / 106 | +119% / +105% | +64% / +62% |
| Car drivers 65–74 / 75+ | 849 / 923 | 1,110 / 1,242 | | -2% / +7% |
| Pedestrians 65–74 / 75+ | 228 / 352 | 253 / 288 | | -17% / -35% |

Single years: cyclists 65–74 went 240 (2011) to 565 (2019) to 749 (2021); 75+ went 87 to 178 to 285. Cyclist admissions of all ages rose 51% from 2011 to 2021. Cyclists aged 65+ were 6.1% of cyclist admissions in 2011 and 12.7% in 2021 (own analysis).

Points that shape the causes:

- The rise is specific to two-wheelers. Older car drivers, passengers and pedestrians did not rise per person. This argues against a general "older people are admitted more readily" artefact.
- Cyclists aged 40–64 added more admissions (about +1,000 a year) than cyclists 65+ (about +530), so the older-rider surge is part of a wider middle-age and older cycling trend.
- Deaths do not mirror this. In UNSW's police-fatality series, deaths among cyclists aged 60+ per million people rose only 0.5% a year (essentially flat) over 1991–2022 [R4, V]. Per-person hospital admissions rose 78–92% in a decade. Admissions are growing faster than deaths, which fits more riding of ordinary severity, not a deadlier mix.
- Average stay per admitted older cyclist is flat (about 5.5 to 6.5 days across 2016–21; comparisons before 2016 are not valid after the 2015 coding change) (own analysis).
- Caveats: Vic (2012) and NSW (2017) breaks lower later counts, so the real rise is probably understated. These are counts of people hurt, not risk per trip. Residence, not crash location, is recorded for remoteness. "Traffic" means a public-road crash category derived from ICD-10-AM external-cause codes [R1, V]; off-road path and trail falls are outside our data (see C8).

## 2. Possible causes

### C1 More older people riding, or riding more (exposure / participation)   (Type: real-world)   Evidence grade: C   Fit with our data: partial, untested

- Mechanism: admissions are people hurt, so more riders or more kilometres ridden means more injuries even at constant risk per trip.
- Evidence for:
  - UNSW authors attribute the rise in older-cyclist deaths to population ageing and cohort effects "rather than a rise in cycling popularity", and note Australia lacks reliable participation data [R4, R5, V].
  - Austroads' 2019 survey (the last in the 2011–2019 series) says participation among those 50+ "has always been markedly lower than among younger age groups but has increased somewhat between 2017 and 2019", and concludes it has been "stable or increased, albeit off a low base" [R2, V].
  - A Monash/AIHW commentary cites survey evidence that older e-bike users ride often (88% weekly, one third daily) [R6, V]. Johnson and Rose's earlier Australian survey of 69 older e-bike users found 34% rode daily, and e-bikes mostly replaced car trips [R26, S, via a 2018 Belgian paper].
  - Cycling in the 2020–21 lockdown boom: record bicycle imports in 2020 [R18, S]. The 2019–21 average includes those two years.
- Evidence against / limits:
  - National weekly participation fell from 18.2% (2011) to 15.5% (2017) to 13.8% (2019) [R2, R3, V]. For the 50+ group the weekly rate was 6.7% (2011), 6.2%, 5.4%, 5.6%, 6.6% (2019) [R2, Appendix A.5, V]. That is flat, not a 78–92% per-person jump. The 50+ band is too wide to see 65+ specifically, and "rode in the past week" misses distance and frequency.
  - Timing: for cyclists 65–74, 64% of the 2011–21 rise (325 of 509) was already in place by 2019. For 75+, 54% (107 of 198) came in 2020–21. Pandemic and e-bike effects therefore explain at most part of the story, and more of it for the oldest group (own analysis).
- Testable in BITRE data?: indirectly. Compare per-person rises across road users and age bands (done above). A plausible exposure signal is a stronger shift into spring and summer months and into weekend-type recreational riding, but BITRE has month only, not day. Ratio of older to 40–64 cyclist rises by month would show whether the growth is recreational. Participation itself cannot be tested without survey data (CWANZ's 2023 survey is the successor series [S]).

### C2 E-bike uptake   (Type: real-world, plus a measurement problem)   Evidence grade: C (for risk), D (for explaining our rise)   Fit: partial, untested

- Mechanism: e-bikes let older people ride further, faster and uphill, and bring in people with lower fitness and handling skill; heavier bikes are harder to mount, dismount and steady.
- Evidence for:
  - Import units rose from 54,378 (2017–18) to 359,858 (2021–22), industry estimate from Border Force data, assuming 80% of the relevant import code is e-bikes [R18, V]. Households owning an e-assist bike were only 2.7% in 2019 [R2, V]. Earlier years have no reliable series; none found.
  - Older Australians adopt e-bikes for longer distances and less effort [R26, S; R15 Belgian, V]. A Victorian survey (RACV/Monash 15/02) found e-bike riders were older, had less riding experience and "potentially lower cycling proficiency", and recommended training for older riders [R25, S].
  - Netherlands, Germany and Switzerland: e-bike casualties are older with more comorbidity. Dutch trauma centre (78 e-bikers vs 91 cyclists): no overall severity difference, but more thoracic and soft-tissue injury [R16, V]. German and Swiss series report worse injuries after age adjustment [S, from search results; not opened].
  - The Dutch case-control study by Schepers, Klein Wolt, Helbich and Fishman found health status did not explain crash likelihood or severity, except that balance problems and anti-epileptic drugs raised crash risk, and older women had higher risk on e-bikes (falls when mounting and dismounting) [R17, V via Bicycle Network summary; paper S].
  - Belgian older e-bike users: 27.5% had crashed, "most often on uneven or slippery surfaces" [R15, V].
- Evidence against / limits:
  - Most of the 65–74 rise predates the e-bike boom (see C1). The 2015 coding edition, not e-bikes, dates the 2016 bed-day break.
  - The Dutch work finds e-bikes are not clearly more dangerous than ordinary bikes once rider health is considered [R17].
  - Hospital coding: AIHW says e-bikes are treated as motorcycles in ICD-10-AM coding and cannot be separately identified; new placeholder codes begin in 2026 [R19, S]. If coders put e-bike crashes under motorcycle codes, e-bikes would inflate our "Motorcyclist" series, not "Pedal cyclist". Coding practice in 2011–21 is unknown. This could mean e-bike effects hide inside the older-motorcyclist rise (C7).
  - Federal rules: pedelecs limited to 250 W and 25 km/h assist from May 2012 [R20, S]. The rules did not make e-bikes faster in the study period, so "higher-speed e-bike presentations" is not established.
- Testable in BITRE data?: only weakly. If e-bikes are coded as motorcycles, older "Motorcyclist" non-collision falls in Major Cities should rise faster after 2017 than older motorcyclist crashes involving cars. Own preliminary look: older motorcyclist non-collision share rose from 40% to 44%, with Major Cities and Regional rising similarly. Not conclusive. Ask AIHW/BITRE how coders treated e-bikes before 2026.

### C3 Frailty and injury vulnerability   (Type: real-world)   Evidence grade: C   Fit: consistent for the level, not the trend

- Mechanism: for the same fall or crash, older people are more likely to fracture (bone density, anticoagulants, balance, reaction time), to be admitted at a lower injury threshold, and to stay longer.
- Evidence for: AIHW's report on cyclists, 1999–00 to 2015–16: cyclists aged 45+ were more likely to have life-threatening injuries, longer stays and transfers; fractures were 55% of cyclist admissions and older riders fracture the femur and pelvis more often [R7, S]. Monash researchers say older cyclists "may need hospital care for injuries that are less severe in younger riders" and cannot confirm cause from hospital data [R6, V]. UNSW authors cite frailty as a reason older riders die more often from serious injury [R5, V].
- Evidence against / limits: frailty explains why older riders are over-represented, not why numbers rose. The age mix of cyclists changed, but frailty at a given age did not change much in ten years. Average stay did not rise (section 1). The AIHW data are not matched on crash mechanism, so claims about "identical falls" (site card) are not supported by these sources.
- Testable in BITRE data?: partly. Stay length and died-in-care by age for cyclists (2016–21); flat stays support "more people, not worse injuries".

### C4 Single-bicycle crashes and path/surface hazards   (Type: real-world)   Evidence grade: C   Fit: consistent for the level; the trend is not specific to single-bike crashes

- Mechanism: loss of balance, mounting and dismounting, surface defects, kerbs, bollards, tree roots, gravel and conflicts on shared paths cause falls with no other vehicle.
- Evidence for:
  - UNSW (Boufous and Olivier, *Injury Prevention* 2024, 1,294 cyclist deaths 1991–2022): single-bicycle deaths rose 4.4% a year among cyclists 60+, versus 2.0% for multi-vehicle crashes. Single-vehicle crashes were about 1 in 10 older-cyclist deaths in the 1990s and nearly 1 in 3 since 2010 [R4, R5, V]. This is about deaths, not admissions.
  - ACT emergency-department study of 313 adult cyclists: 52.0% injured in single-vehicle crashes; shared paths had 11.8 crashes per 1,000 cyclists vs 5.8 on cycle lanes; mean injury severity score was higher on shared paths (4.4) and in traffic (4.0) than on cycle lanes (3.3) [R14, V]. Not specific to older riders.
  - Dutch in-depth study of 41 crashes of cyclists aged 50+: riders 75+ fall from their bikes more often than 50–74 year olds; narrow cycle paths or traffic lanes and other road-user behaviour contributed [R13, V via abstract]. Netherlands, so transfer is partial.
  - Belgian older e-bike riders' crashes were mostly on uneven or slippery surfaces [R15, V].
- Evidence against / limits:
  - In our data the no-collision share of older-cyclist admissions is the same at both ends: 147 of 327 (45%) in 2011 and 452 of 1,034 (44%) in 2021. Single-bicycle falls rose in step with everything else; they are the largest single category, not the one that is accelerating (own analysis).
  - UNSW's own explanation (more dedicated infrastructure raises single-vehicle deaths) is a hypothesis; it does not show that infrastructure causes the deaths [R5, V].
  - Our "Traffic" cases exclude off-road path falls. AIHW says nearly 6 in 10 hospitalised cyclists were hurt on-road, so about 4 in 10 are outside our data [R7, S]. Shared-path crashes are partly invisible to us.
- Testable in BITRE data?: yes, partly. Counterparty "Non-collision transport accident" and "Fixed or stationary object" among cyclists 65+. Own preliminary result: fixed-object collisions rose from 20 to 65 a year (+225%) and collisions with other cyclists from 21 to 66 (+216%), faster than the +139% total. If the faster growth in cyclist-cyclist and fixed-object crashes holds in confirmed data, it points to path conflict and furniture hazards, not motor traffic.

### C5 Collisions with motor vehicles and gaps in the separated network   (Type: real-world)   Evidence grade: B (route risk), C (older riders)   Fit: partial

- Mechanism: painted lanes beside parked cars, higher-speed rural roads, and junction conflicts expose riders to cars; separation removes the conflict.
- Evidence for:
  - Teschke et al. 2012 (*Am J Public Health*; case-crossover, 690 injured cyclists in Toronto and Vancouver, 14 route types, reference: major streets with parked cars and no bike infrastructure): cycle tracks adjusted OR 0.11 (95% CI 0.02–0.54); major streets without parked cars 0.63 (0.41–0.96); major streets with bike lanes 0.54 (0.29–1.01); local streets 0.51 (0.31–0.84); streetcar or train tracks 3.0 (1.8–5.1); downhill 2.3 (1.7–3.1); construction 1.9 (1.3–2.9) [R8, V]. Canada; transfer is plausible for city routes but not for Australian regional roads.
  - Beck et al. 2019 (*AAP*, Victoria, 60 riders with a passing-distance sensor, 18,527 passes): median passing distance 173 cm; 5.9% closer than 100 cm; passing distances 27 cm less on roads with a bike lane and no parked cars, and 40 cm less with a bike lane and parked cars, relative to roads with no bike lane and no parked cars [R10, abstract V; the 27 and 40 cm figures S].
- Evidence against / limits:
  - The Teschke cycle-track estimate is imprecise (CI 0.02–0.54, small number of tracks) and compares route segments, not total injuries to a population. It says nothing about older riders or single-bike falls [R8].
  - The Cochrane review of cycling infrastructure (Mulvaney et al. 2015; 21 controlled before–after studies; search to March 2015) found no robust effect: cycle lanes RR 1.21 (0.70–2.08); cycle routes and networks RR 0.40 (0.15–1.05), very low quality; narrative evidence that cycle tracks and lanes continued across side roads "may increase" injury collisions; "lack of high quality evidence" for firm conclusions [R9, V via abstract summary].
  - Car counterparties make up about a fifth of older-cyclist admissions: 74 of 327 (23%) in 2011 and 216 of 1,034 (21%) in 2021 (own analysis). Collisions with heavy vehicles are rare (8.7 a year). Even perfect protection from cars would remove at most about a fifth to a third of older-cyclist admissions (cars plus the "other and unspecified" category).
- Testable in BITRE data?: yes. Car-counterparty cases by remoteness and by age. Regional older cyclists rose +106% in count versus +155% in Major Cities (own analysis; residence-based), so the rise is largest where separated infrastructure is most likely to exist, which complicates a "missing network" story.

### C6 Cohort and ageing-in-saddle effect (fit, active boomers continuing to ride)   (Type: real-world)   Evidence grade: D (hypothesis)   Fit: consistent, untested

- Mechanism: the cohort entering their late 60s in 2011–21 stayed physically active and kept cycling, including road-club and recreational riding, so the stock of older riders grew faster than the age band's population.
- Evidence for: cyclists 40–64 rose +45% (+34.5% per person) while under-40s were flat per person (17–25: -1%; 26–39: +1%) (own reading of `ch2_age_roaduser.csv`). AIHW reports the 45–64 share of injured cyclists went from 7% (1999–00) to 26% (2015–16) [R7, S], so the age wave started before 2011. UNSW authors point to ageing, not new riders, for deaths [R4, V].
- Evidence against / limits: no direct measure of cohort exposure found; the participation survey's 50+ band is flat (C1).
- Testable in BITRE data?: coarsely. Age bands are 40–64, 65–74, 75+. A rolling per-person rate by band and year would show whether the 65–74 rate in 2021 matches the earlier 40–64 rate carried forward. Low resolution.

### C7 Older motorcyclists: a common ageing explanation?   (Type: real-world)   Evidence grade: D   Fit: partial

- Mechanism: returning riders in later life, larger bikes, and an ageing rider pool.
- Evidence for: older motorcyclists rose +64% and +62% per person, and their mix of crash types is similar to older cyclists (no-collision 40% to 44%; car-involved 29% in both periods) (own analysis). Motorcycles registered rose from 4.1% of vehicles in 2011 and roughly 680,000–709,000 [R27, S] to about 914,000 in 2021 (third-party reproduction of ABS, S), about +30%. A BITRE information sheet reports most increases among 65+ road users were drivers or motorcyclists (chart caption, S).
- Evidence against / limits: I found no Australian study of older-rider returning rates or age-of-licence-holder trends. Registrations are bikes, not riders. A shared cause for both groups is a hypothesis; the common feature may simply be two-wheelers with no protective shell.
- Testable in BITRE data?: yes. Older motorcyclists by counterparty, remoteness and sex (done above, no sharp divergence). Regional older motorcyclists rose +123%, close to Major Cities +118%.

### C8 Measurement and coding   (Type: measurement)   Evidence grade: C   Fit: mostly minor for the trend, important for interpretation

- Series breaks: Vic (2012) and NSW (2017) lower later counts, so the true rise is likely larger [site notes; KEY_NUMBERS].
- Coding: the BITRE dictionary says road user and counterparty are "derived from the ICD-10-AM coding of external cause of injury", and the data span editions 6 to 11 (e.g. 9th edition from 1 July 2015) [R1, V]. Changes that bear on older cyclists specifically: none found.
- E-bike coding (C2) and off-road exclusion (C4) are the two real measurement risks. A 2018 validation study (Beck and colleagues) compared ICD-10 external-cause codes for pedal cyclists with self-reported crash details in 141 cyclists; I did not open it, so I cannot say how accurate the counterparty field is [S, via search; Injury Prevention 24:157].
- Admission practice: the "older car and pedestrian admissions did not rise" control (section 1) argues against a general change in admitting older people. A change specific to older cyclists is not plausible on current evidence.
- Testable: yes. The control comparison above. State series for Vic and NSW (6-monthly, one-way blocks) can show whether the cyclist 65+ rise is similar across states.

## 3. Ranking of causes

| Cause | Grade | Likely share of the problem | Why |
|---|---|---|---|
| Population ageing (more people in the band) | C | Contributing: about 30% of the count rise (our arithmetic: population +30% of x2.39) | Pure arithmetic from ABS ERP; does not explain the per-person rise |
| C1 More riding per older person | C | Major (probably) | Only explanation that fits a rise in counts without a rise in deaths; but the survey shows flat 50+ weekly participation, and exposure data are missing |
| C3 Frailty / low threshold for admission | C | Contributing (level, not trend) | Explains why cyclists 65+ are so often admitted and fractured; no sign stays are lengthening |
| C2 E-bikes | C/D | Contributing after 2017; unclear overall | Large import growth from 2017–18; most of the 65–74 rise earlier; coding may hide them in "Motorcyclist" |
| C4 Single-bicycle falls and path hazards | C | Major in level (about 44% of admissions); contributing to trend | Share stable; cyclist-cyclist and fixed-object collisions rising faster |
| C5 Collisions with vehicles and network gaps | B/C | Contributing (about 21% of admissions) | Strong route-risk evidence but limited to part of the problem |
| C6 Cohort effect | D | Unclear | Plausible; no direct measure |
| C7 Common motorcycle cause | D | Unclear | Parallel pattern, no mechanism established |
| C8 Measurement | C | Minor for trend; understates | Breaks lower later counts; e-bike and off-road gaps |

## 4. Countermeasures

### S1 Physically separated cycle routes and junction design   Evidence grade: B (collision risk on routes); C (for older riders and total injuries)
- What and who acts: state road agencies and local councils build separated tracks, protected intersections and connect gaps; federal active-transport funding can co-fund.
- Effect: Teschke adjusted OR 0.11 (0.02–0.54) vs busy streets with parked cars and no bike infrastructure [R8, V]; the Cochrane review finds no firm effect and flags possible increases at side-road junctions [R9, V]. UNSW authors expect segregated lanes to cut multi-vehicle deaths but not necessarily single-vehicle deaths [R5, V].
- Australian applicability and examples: Melbourne's MetreBox data show passing distances shrink beside painted lanes with parked cars [R10]. No Australian before–after evaluation of separated tracks found.
- Cost, time, equity, risks: high capital cost, years to deliver; benefits go to suburbs that get routes; poor design (side-road crossings) can add risk.
- Addresses: C5 (and part of C4 if conflicts with pedestrians are reduced).
- Website line: "Separated routes cut collisions with cars; they do not by themselves stop falls, so path quality and junction design matter as much."

### S2 Path surface, width and furniture standards and maintenance, and shared-path design   Evidence grade: D (no intervention evaluation found)
- What and who acts: local councils and state agencies audit paths for surface defects, kerb edges, bollards, pinch points; provide wider paths and separation of walkers from riders on busy shared paths.
- Effect: none measured. Descriptive support: loss of control on straight sections 49.2% and hitting objects 20.0% of single-cyclist crashes in the ACT PEDAL study (report summary, S); the ACT paper's own conclusion calls for clearer criteria for shared or segregated paths [R14, V]; Dutch in-depth study lists narrow facilities [R13, V].
- Cost, time, equity: low to moderate, fast (months), spread evenly across councils; poorer councils may need grants.
- Addresses: C4.
- Website line: "Fixing broken path edges, bollards and narrow bottlenecks is cheap and quick, but nobody has yet measured how many falls it prevents."

### S3 Minimum passing distance laws and enforcement   Evidence grade: C
- What and who acts: states legislate and police; all jurisdictions now have a rule (SA Oct 2015, Tasmania 27 Sep 2017, Victoria 26 Apr 2021, Queensland trial from 2014 then permanent 2016) [R12, S].
- Effect: Queensland evaluation (Haworth et al.): non-compliance 12.1% at low-speed sites and 20.9% at high-speed sites; 52.5% of motorists and 94.7% of cyclists agreed with the rule; authors judged it "premature to draw conclusions regarding the road safety benefits" [R11, V]. A later CARRS-Q update puts overall non-compliance at about 16% [S].
- Cost and risk: low cost; enforcement is hard because drivers cannot judge distance and sensors did not meet evidentiary standards [S].
- Addresses: C5 (side-swipes and rear-end only; a small slice).
- Status: already in force everywhere, so not a new lever. Website line: "Passing-distance rules are law in every state; the evidence on injury cuts is still thin."

### S4 Lower speed limits in built-up areas   Evidence grade: C for cyclists (B for pedestrians)
- What and who acts: local and state governments set 30–40 km/h in shopping strips and residential streets.
- Effect: Cochrane (narrative): 20 mph zones may reduce cycle collisions, very low certainty [R9, V]. Pedestrian data (US): average risk of severe injury (AIS 4+) reaches 25% at 24.9 mph and 50% at 33.0 mph (about 40 km/h and 53 km/h) [R23, S]; applies to pedestrians, not older cyclists.
- Addresses: C5 only. No older-cyclist-specific effect size found.
- Website line: "Slower streets protect all road users; the evidence that it cuts older-cyclist injuries specifically is limited."

### S5 Skills training and e-bike guidance for older riders, plus power and speed rules   Evidence grade: D
- What and who acts: state road safety agencies, councils, bicycle groups, health and aged-care providers run mounting, braking and balance courses; the federal government sets the e-bike definition (250 W, 25 km/h assist; EN 15194 reference) [R20, S].
- Effect: the German SiFAr trial (127 people 65+, cycle training) found improved cycling skills in those who felt they needed it; I did not find its fall or injury results [R24, S]. A Victorian study recommended training for older e-bike riders [R25, S]. No Australian trial or injury-outcome evaluation found.
- Cost, time, equity: low per participant, quick; reaches only people who sign up.
- Addresses: C2, C3.
- Website line: "Training for older and returning riders is promising, but we found no study showing it reduces injuries."

### S6 Falls prevention and bone health   Evidence grade: A (falls in general); D (link to cycling)
- What and who acts: health systems (GPs, community health, PHNs), aged care, states fund balance and strength programmes, osteoporosis screening and treatment.
- Effect: Cochrane (Sherrington et al. 2019): exercise lowers the rate of falls by 23% (RR 0.77, 95% CI 0.71–0.83, 59 studies, high certainty) and may lower fall-related fractures (RR 0.73, 0.56–0.95, low certainty) in community-dwelling older people [R21, S].
- Applicability: balance and strength programmes are standard in Australia; whether they cut falls from bicycles is unknown.
- Cost: low to moderate; benefit spills over to all falls, which are many more than cycling injuries.
- Addresses: C3.
- Website line: "Strength and balance programmes cut falls in older people by about a quarter; riders benefit too, but cycling falls have not been studied separately."

### S7 Helmets (already mandatory)   Evidence grade: A for head injury
- Effect: meta-analysis of 40 studies (about 64,000 injured cyclists): helmet wearers had about 51% lower odds of head injury [R22, S]. This reduces severity, not crash frequency. Australia already requires helmets in every jurisdiction (not sourced here). Effect of upgraded helmet or e-bike helmet standards: no evidence found. Visibility aids: no evidence found.
- Website line: "Helmets cut head injury by about half; the Australian rule is already in place, so the open question is quality and use among older riders."

### S8 Fix the data (exposure and e-bike coding)   Evidence grade: n/a (enabler)
- What and who acts: federal (Austroads/CWANZ survey continuity, AIHW/IHACPA coding). New e-bike codes start in the 13th edition of ICD-10-AM from 2026 [R19, S]. The national participation survey moved to CWANZ [S] and no 65+ breakdown has been found.
- Cost: low. Without it, no minister can tell whether older riders are being hurt more per ride or just riding more.

## 5. Fact-check of the current site

| # | Claim on site | Verdict | Reason and source |
|---|---|---|---|
| 1 | Hero bullet: cyclist admissions aged 65+ "more than doubling even after accounting for an ageing population" | **Needs correction** | Counts rose 2.39 times (+139%). After accounting for population growth, the combined 65+ rate rose about +84% (65–74 +78%, 75+ +92%), not more than doubling (own calculation from `ch2_age_roaduser.csv`). Suggested: "admissions more than doubled, and rose about 80–90% per person." |
| 2 | Ch2 heading "Cycling injuries have more than doubled among over-65s" | Verified for counts | +138% and +142% (3-year averages). Suggested: "Cyclist admissions" instead of "cycling injuries" (admissions, not all injuries). |
| 3 | Takeaway: "Landmark … (Teschke et al., AJPH) found physically separated cycle tracks cut injury risk by roughly 89% (odds ratio 0.11) compared with busy streets without bike lanes" | **Needs correction** | OR 0.11 (95% CI 0.02–0.54) is correct [R8, V]; but the comparison is "major streets with parked cars and no bike infrastructure", it is an odds ratio per route segment in injured cyclists in Toronto and Vancouver, the interval is wide, and Cochrane finds no robust effect and possible junction increases [R9]. It is not an 89% fall in injuries. |
| 4 | "Monash's MetreBox study (Beck et al.) showed painted lanes alongside parked cars leave drivers passing an average of 40 cm closer" | Verified with a qualification | 40 cm (lane with parked cars) and 27 cm (lane, no parked cars) relative to roads with neither [R10, abstract V; numbers S]. The comparison group should be named. This is passing distance, not injuries. |
| 5 | "MUARC and AIHW trauma studies show older riders suffer longer stays and higher severity from identical falls" | **Unsupported as worded** | AIHW: 45+ more likely to have life-threatening injuries and longer stays [R7, S] but not "from identical falls"; no MUARC/VISU source found. |
| 6 | "…a large share involving single-vehicle surface hazards" | Partly supported | Single-vehicle crashes: nearly 1 in 3 older-cyclist deaths since 2010 [R4]; 52% of ACT adult cyclist injuries [R14]; about 44% of our older-cyclist admissions are no-collision (own analysis). "Surface hazards" supported only by Belgian older e-bike riders [R15] and small studies. |
| 7 | "…growing higher-speed e-bike presentations (VISU)" | **Unsupported** | National data cannot identify e-bikes [R19, S]; Australian pedelecs are limited to 25 km/h assist [R20, S]; no VISU source found. |
| 8 | "Smooth, well-lit separated paths, safer turning intersections, and e-bike speed/helmet standards directly curb severe trauma" | **Needs correction** | No intervention study shows path smoothness or lighting reduces older-rider trauma; separated routes have mixed evidence (S1); standards: no evidence found. "Directly curb" overstates. |
| 9 | Card heading "Physically separate riders from traffic — and maintain smooth paths" | Needs balance | Collisions with cars are about a fifth of older-cyclist admissions; no-collision falls about 44% (own analysis). |
| 10 | Pillar 01: "Build physically separated bike networks — replacing painted door-zone lanes and connecting suburban 'missing middle' feeder routes to main paths" | Partly supported | Separated tracks: Teschke [R8]; painted lanes beside parked cars: Beck [R10, S]. "Door-zone" injuries not researched here; "missing middle" is a design claim with no source found. Our data show the largest older-cyclist rise in Major Cities (+155% vs Regional +106%), which fits an urban focus but is residence-based. |
| 11 | Ch2 notes: "Per-person rates adjust for ABS population in each age band" and "no national cycling exposure data exists" | Verified | Participation survey exists to 2019 (week/month/year participation) but no km-ridden data [R2]. Better wording: "no national data on distance ridden." |
| 12 | Ch2 board: Panel B "240 admitted in 2011, 749 in 2021" | Verified | `ch2_age_roaduser.csv`, cyclists 65–74. |

## 6. Open questions and data checks to run

1. Repeat the older-cyclist counterparty cut with confirmed code: no-collision, car, fixed object, cyclist–cyclist, pedestrian, 2011–13 vs 2019–21, ages 65–74 and 75+ separately. Preliminary: no-collision 45% to 44%, car 23% to 21%, fixed object 6% to 7% of cases, cyclist–cyclist 5% to 8%.
2. Compare the same cuts for cyclists 40–64 and for motorcyclists 65+. If all rise similarly, exposure or cohort is the story; if older cyclists alone shift toward falls and fixed objects, look at paths and e-bikes.
3. Year-by-year break: pre-2020 slope vs 2020–21 jump by age band (65–74: 64% of the rise before 2020; 75+: 46%). Does 75+ jump with the pandemic and e-bike boom?
4. Sex and remoteness: older women +156% vs men +135%; Major Cities +155% vs Regional +106%. Check whether this holds by counterparty.
5. Month profile: has the share in spring and summer months grown (recreational riding)?
6. Control groups: older car drivers, passengers and pedestrians (already flat per person); add older cyclists in state series to test the Vic and NSW breaks.
7. Stay length and in-hospital deaths for older cyclists, 2016–21 only; deaths are incomplete in 2020–21.
8. Ask AIHW/BITRE how e-bike crashes were coded in 2011–21 and whether any pedal-cycle-with-motor codes exist.
9. Find the Austroads 65+ participation rate (raw data from the NCPS 2011–2019 data set), and CWANZ 2023 older-rider results.
10. Open the primary papers still held only as snippets (AIHW cyclist report; Sherrington; Olivier and Creighton; Schepers 2020; Tefft) before any appears on the website.

## 7. References

R1 [V] BITRE, *Data dictionary: Hospitalised injuries from road crashes*, September 2023 (local copy `Datas/hospitalised-injury-data-dictionary-september-2023.pdf`; https://bitre.gov.au/sites/default/files/documents/hospitalised-injury-data-dictionary-september-2023.pdf). Road user and counterparty "derived from ICD-10-AM coding of external cause"; ICD-10-AM editions 6–11.
R2 [V] Munro C. *National Cycling Participation Survey 2019*. Austroads. Weekly participation 15.5% (2017) to 13.8% (2019); 50+ weekly 6.7/6.2/5.4/5.6/6.6% (2011–19), Appendix A.5; 2.7% of households with an e-assist bike. Text read from https://www.cycle-helmets.com/ncp-2019.pdf; Austroads page https://austroads.gov.au/publications/active-travel/ap-c91-19
R3 [V] Bicycle Network, "2019 national cycling participation survey results". 18.2% (2011), 15.5% (2017), 13.8% (2019). https://www.bicyclenetwork.com.au/newsroom/2019/09/26/2019-national-cycling-participation-survey-results/
R4 [V] Boufous S, Olivier J. "Age, crash type and the changing patterns of cycling fatalities in Australia between 1991 and 2022." *Injury Prevention* 2024;30(2):167–170. DOI 10.1136/ip-2023-045003; PMID 38220219 (abstract via Europe PMC).
R5 [V] UNSW Newsroom, "Cycling deaths on the decline, but not in all age groups", Jan 2024. https://www.unsw.edu.au/newsroom/news/2024/01/cycling-deaths-on-the-decline--but-not-in-all-age-groups
R6 [V] Johnson M, Monash Lens/The Conversation, "Cycling deaths and injuries on the rise in Australia", 9 May 2019. https://lens.monash.edu/@politics-society/2019/05/09/1374867/three-charts-on-the-rise-in-cycling-injuries-and-deaths-in-australia (secondary report of AIHW data, 1999–00 to 2015–16).
R7 [S] AIHW, *Pedal cyclist injury deaths and hospitalisations 1999–00 to 2015–16*, 2019. https://www.aihw.gov.au/reports/injury/pedal-cyclist-injury-deaths-hospitalisations ; media release https://aihw.gov.au/news-media/media-releases/2019/may-1/rising-rates-of-injury-and-death-among-cyclists-ov (pages blocked when opened; details from search snippets and SBS coverage https://www.sbs.com.au/news/older-riders-push-rise-in-cyclist-injuries).
R8 [V] Teschke K et al. "Route infrastructure and the risk of injuries to bicyclists: a case-crossover study." *Am J Public Health* 2012;102(12):2336–2343. DOI 10.2105/ajph.2012.300762; PMID 23078480 (abstract via Europe PMC).
R9 [V] Mulvaney CA et al. "Cycling infrastructure for reducing cycling injuries in cyclists." *Cochrane Database Syst Rev* 2015(12):CD010415. DOI 10.1002/14651858.CD010415.pub2 (abstract via Europe PMC summary).
R10 [V abstract; S numbers] Beck B et al. "How much space do drivers provide when passing cyclists? Understanding the impact of motor vehicle and infrastructure characteristics on passing distance." *Accid Anal Prev* 2019;128:253–260. DOI 10.1016/j.aap.2019.03.007. The 27 cm and 40 cm figures: Monash coverage found via search (https://monash.edu/news/articles/more-than-a-stripe-of-paint-needed-to-keep-cyclists-safe, page blocked).
R11 [V] Haworth N, Schramm A, Heesch K, Watson A, Debnath A, Kaye S-A. "Evaluation of the minimum passing distance road rule trial in Queensland, Australia." TRB 96th Annual Meeting 2017 (conference paper). https://eprints.qut.edu.au/110773
R12 [S] Bicycle Network passing-distance pages and news: https://bicyclenetwork.com.au/newsroom/2021/04/23/minimum-passing-distance-laws-locked-in/ (Victoria 26 April 2021; SA Oct 2015; Tasmania 27 Sep 2017; Qld trial 2014, permanent 2016 per QUT news). Dates for NSW, ACT, WA, NT not confirmed.
R13 [V abstract] Boele-Vos MJ et al. "Crashes involving cyclists aged 50 and over in the Netherlands: an in-depth study." *Accid Anal Prev* 2017;105:4–10. DOI 10.1016/j.aap.2016.07.016.
R14 [V] De Rome L, Boufous S, Georgeson T, Senserrick T, Richardson D, Ivers R. "Bicycle crashes in different riding environments in the Australian Capital Territory." *Traffic Inj Prev* 2014;15(1):81–88. DOI 10.1080/15389588.2013.781591. (Search results gave 2013; the journal record says 2014.)
R15 [V] Van Cauwenberg J et al. "E-bikes among older adults: benefits, disadvantages, usage and crash characteristics." *Transportation* 2018;46(6):2151–2172. DOI 10.1007/s11116-018-9919-y (Flanders, Belgium; 357 older e-bike users).
R16 [V] Verstappen EMJ et al. "Bicycle-related injuries in the emergency department: a comparison between E-bikes and conventional bicycles." *Eur J Trauma Emerg Surg* 2021;47:1853–1860. DOI 10.1007/s00068-020-01366-5 (Netherlands).
R17 [S paper; V secondary] Schepers P, Klein Wolt K, Helbich M, Fishman E. "Safety of e-bikes compared to conventional bicycles: what role does cyclists' health condition play?" *J Transp Health* 2020;19. DOI 10.1016/j.jth.2020.100961 (not opened). Summary read: http://bicyclenetwork.com.au/newsroom/2020/10/22/e-bikes-good-option-for-those-older-and-less-healthy/
R18 [V] The Latz Report, "Our first look at six years of e-bike import data" (BIA/Border Force data; trade analysis, not peer reviewed). https://thelatzreport.com.au/news/trade/our-first-look-at-six-years-of-e-bike-import-data/ . Record 2020 bicycle imports: [S] https://flowmountainbike.com/features/stats-with-latz-import-data-reveals-covid-boom-bust-and-e-bikes-ascendancy/
R19 [S] AIHW, *E-scooter and e-bike injuries and deaths in Australia*: data limitations and identification notes. https://www.aihw.gov.au/reports/injury/e-scooter-e-bike-injuries-deaths-in-australia/contents/summary (pages blocked; "treated as motorcycles", new codes from 2026, taken from search summaries; WA coding document suggests an activation date of 1 Oct 2026, unresolved).
R20 [S] Bicycle Industries Australia submission describing ADR Amendment 6 (pedalec, May 2012). https://infrastructure.gov.au/sites/default/files/documents/adrhr-bicycles-industries-australia.pdf
R21 [S] Sherrington C et al. "Exercise for preventing falls in older people living in the community." Cochrane 2019, CD012424. https://pubmed.ncbi.nlm.nih.gov/30703272/
R22 [S] Olivier J, Creighton P. "Bicycle injuries and helmet use: a systematic review and meta-analysis." *Int J Epidemiol* 2017;46:278–292.
R23 [S] Tefft BC. "Impact speed and a pedestrian's risk of severe injury or death." *Accid Anal Prev* 2013. https://pubmed.ncbi.nlm.nih.gov/22935347/ (United States; pedestrians).
R24 [S] Safer cycling in older age (SiFAr) randomised controlled trial. *BMC Geriatr* 2023. https://pubmed.ncbi.nlm.nih.gov/36882759/ (Germany).
R25 [S] RACV Research Report 15/02, Monash University, e-bike rider survey (Victoria). https://researchmgt.monash.edu/ws/portalfiles/portal/33966117 (link returned 404 on opening; details from search summary).
R26 [S] Johnson M, Rose G. "Extending life on the bike: electric bike use by older Australians." *J Transp Health* 2015;2:276. DOI 10.1016/j.jth.2015.03.001 (cited in other papers; not opened).
R27 [S] ABS Motor Vehicle Census 2011 (motorcycles 4.1% of registered vehicles); about 914,000 motorcycle registrations in 2021 is a third-party reproduction of ABS. https://www.abs.gov.au/AUSSTATS/abs@.nsf/7d12b0f6763c78caca257061001cc588/db874793f9b4083fca257a61001705eb!OpenDocument
R28 Own analysis from `Datas/hospitalisation_injury_publication_sep2023.xlsx` (raw sheet, cause "Traffic", measure Hospitalisations; totals reconcile with `ch2_age_roaduser.csv`: 327 in 2011 and 1,034 in 2021 for cyclists 65+) and `data/processed/ch2_age_roaduser.csv`. Not independent, preliminary.
