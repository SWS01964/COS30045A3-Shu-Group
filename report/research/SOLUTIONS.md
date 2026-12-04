# Solutions: what would lower the road injury toll in Australia

*Beyond the Road Toll (COS30045 A3). Research office, 2 December 2026. Extends `SYNTHESIS.md` §3–5 and `REPORT.md` §4. No website file was touched.*

**How to read this.**
- **Grades A–D** follow `RESEARCH_PLAN.md` §5: A = systematic review or several strong studies agreeing; B = one strong study or consistent robust observational evidence; C = descriptive data, agency reports, expert consensus; D = plausible, little direct evidence.
- **[V]** = source opened and figure read. **[S]** = snippet or secondary only, shown as "(unconfirmed)". Section 7 uses [V] sources and our own data only.
- **Tags:** SYN-n = `SYNTHESIS.md` §7; T2-Rn, T3-n, T3b-n, T4-Vn/Sn = the input files (section 10). **Who acts:** Federal, State, Council, Health system, Community organisations, Individuals.
- **Numbers.** "Typical year" = average of 2017–19 in the BITRE hospitalised-injury file; burden figures are from `T1_burden.md`, not recomputed. Scenarios are illustrative, not forecasts, and never added across measures, because target groups overlap.
- **Safe System.** The road, vehicle and speed limit should stop a mistake becoming a death. System changes matter most; personal actions lower personal risk. Nobody hurt on the road did something wrong by being there.

---

## 0. Two summaries

### 0.1 For the minister (148 words)

In a typical year (2017–19), 39,598 people were admitted to hospital after a road crash. They used 210,074 bed days, and about 200 more died in hospital. The social cost is about $9.5 billion a year (2020 dollars); hospital care is about $0.6 billion (2023–24 dollars), roughly 5% of it. Deaths fell from 2011 to 2021, then rose to 1,314 in 2025 (preliminary).

Our scenarios show that no single measure moves the national admission total by more than about 2%, even at half reach. Ten target groups cover 70.1% of admissions, so a package is needed, and better data to check it.

Priorities: (1) lower speeds with calming where people walk and ride; (2) Safe System upgrades with a regional and remote window; (3) a linked national serious-injury count with Indigenous status, e-bikes and exposure; (4) evaluated, community-controlled First Nations programmes; (5) keep cameras and post-crash care strong.

### 0.2 For readers (148 words)

Every year about 39,600 Australians are admitted to hospital after a road crash. Around 200 more die there. Road deaths fell from 2011 to 2021, but the number hurt did not, and deaths have since risen to 1,314 in 2025 (preliminary).

No single fix solves this. In our scenarios the best single measure, safer rural roads, could avert about 2% of all admissions even if it reached half the crashes it targets. So the answer is a package: slower streets where people walk, safer roads, safer vehicles, and better counting.

The biggest changes are made by councils, states and the federal government. You can still lower your own risk: slow down near people on foot, choose a car that brakes for pedestrians, stay strong and steady as you age, and ask your council to fix hazards. Where choices are limited, the ask is for better services and streets.

---

## 1. The size of the prize

### 1.1 What the toll is and costs (typical year, 2017–19)

| Item | Value | Note |
|---|---|---|
| Admissions | 39,598 a year (39,505 in 2021) | Traffic crashes; in-hospital deaths excluded |
| Bed days | 210,074 a year | Survivors' average stay 5.3 days |
| In-hospital deaths | 197.7 a year (5.0 per 1,000 admitted) | Within 30 days; incomplete for 2020–21 |
| Hospital cost | $0.56–0.61 billion (2023–24 dollars) | Bed days × $2,662–2,917 a patient day, public hospitals [T2-R3] |
| Medical-related cost | about $1.6 billion (2020 dollars) | $39,800 an admission, broader than hospital care [T2-R1] |
| Social cost | about $9.5 billion (2020 dollars); $11.9 billion in 2025 dollars | 39,598 × $241,100 a hospitalised injury, BITRE/ANU [T2-R1] |
| In-hospital deaths valued separately | $573 million (2020 dollars, $2.9 million each) to $1.16 billion (2025 dollars, $5.87 million) | Use one value, only for our dataset alone [T2-R1, R2] |

**Rules.**
- Hospital cost is part of social cost, so never add them. It is about 5% of the $11.9 billion (both in 2025 dollars).
- In-hospital deaths are not in the $9.5 billion. They are about 16.7% of BITRE's 1,187 road deaths a year (2016–20) and already inside BITRE's fatality total. Do not add them to it.
- **Road deaths** fell to 2021 and rose to 1,314 in 2025 (BITRE, December 2025 bulletin, preliminary) [T3-7]. The site's 2021 figure is 1,130 (our ARDD file); BITRE now shows 1,129 after revision. We keep 1,130 with that note and do not cite the Mid-term Review's death figures.

### 1.2 Burden per measure

Typical year 2017–19; groups overlap, so do not add rows. ‡ = fewer than 10 deaths a year. From `T1_burden.md` §3.

| Measure | Target group | Admissions a year (% national) | Bed days | In-hospital deaths |
|---|---|---|---|---|
| M1a | Pedestrians, cyclists, motorcyclists hit by car or heavy vehicle, Major Cities residents | 5,074 (12.8%) | 41,808 | 52.7 |
| M1b, M7b | All pedestrians | 2,696 (6.8%) | 29,066 | 54.7 |
| M2 | Car occupants and motorcyclists, Regional and Remote residents | 9,486 (24.0%) | 57,854 | 49.7 |
| M2 part | single-vehicle crashes / collisions with another motor vehicle | 5,041 (12.7%) / 3,119 (7.9%) | 29,979 / 20,405 | 25.7 / 22.0 |
| M3 | Reach only, not a burden: all motor-vehicle occupants and motorcyclists | 29,182 (73.7%) | 154,746 | 130.0 |
| M4 | Cyclists hit by car or heavy vehicle (65+: 146) | 1,614 (4.1%) | 6,916 | 6.7‡ |
| M5 | Cyclists, path-hazard crashes (65+: 421) | 3,940 (9.9%) | 10,958 | 3.3‡ |
| M6a | Pedestrians hit by car, pick-up or van | 2,368 (6.0%) | 24,642 | 44.3 |
| M6b | Car occupants in collision with car, pick-up or van | 10,427 (26.3%) | 39,906 | 35.7 |
| M7a | Pedestrians 65+ hit by a motor vehicle | 559 (1.4%) | 10,015 | 26.7 |
| M8 | First Nations car occupants / ages 17–64 (overlap) | 1,016 (2.6%) / 1,463 (3.7%) | not in file | not in file |
| M9 | All admissions and in-hospital deaths | 39,598 (100%) | 210,074 | 197.7 |
| M10 | Cyclists 65+, falls | 308 (0.8%) | 1,753 | 1.0‡ |
| M11 | Car passengers aged 0–7 | 336 (0.8%) | 1,126 | 1.3‡ |

**What stands out.**
- **Pedestrians** are 6.8% of admissions but 27.7% of in-hospital deaths, with a 10.7-day stay against 5.3 for all. They die in hospital 2.3–4.7 times as often as other road users depending on age, about 4.5 times overall [SYN-5]. Pedestrians 65+ hit by a motor vehicle are 20.7% of pedestrian admissions and 48.8% of pedestrian in-hospital deaths.
- Car occupants are 48.9% of admissions, motorcyclists 22.1%, cyclists 18.0%. Cyclists grew fastest (+37.8%, 2011–13 to 2019–21).
- **Residence is the patient's home, not the crash site**, so M1a and M2 only approximate the road environment. First Nations counts are lower bounds and the workbook has no death counts.

### 1.3 Overlap

- Added separately, the ten sizeable groups (M1a, M1b, M2, M4, M5, M6a, M6b, M7a, M10, M11) total 36,807 admissions a year. Counted once each they are **27,746 (70.1%)**, with 147,728 bed days and 145.3 in-hospital deaths (73.5%).
- All of M6a and M7a sit inside M1b; M10 sits inside M5; a quarter of M2 is also in M6b.
- **29.9% of admissions (11,853 a year, 52.3 in-hospital deaths) are in none of the ten groups.** That is a reason for better data (E1).

### 1.4 What the scenarios show

Admissions averted = typical-year admissions in the group × reach × effect. Effects are the low and high values in `SYNTHESIS.md` §3. Reach is the share of the group's injuries at treated sites or with treated vehicles; it is an input, not a forecast of funding. Dollars are T2's, 2025 prices.

**At 25% reach:**

| Scenario | Group (a year) | Effect used | Admissions averted a year | % of national | In-hospital deaths averted | Social cost averted |
|---|---|---|---|---|---|---|
| M1a urban calming | 5,074 | −9.7% to −14.0% casualty crashes | 123–178 | 0.3–0.4 | 2.2 | $18–53 m |
| M1b pedestrians | 2,696 | −9.7% to −23.8% | 65–160 | 0.2–0.4 | 2.3 | $10–48 m |
| M2 single-vehicle, regional and remote | 5,041 | −25.5% to −35.5% | 321–447 | 0.8–1.1 | 1.6 | $47–134 m |
| M2 collisions, regional and remote | 3,119 | −40% injury crashes at converted junctions | 312 | 0.8 | 3.6 | $46–94 m |
| M6a pedestrian AEB (US effect) | 2,368 | −29% to −30% injury crashes | 172–178 | 0.4 | not given | $25–53 m |
| M7a pedestrians 65+ | 559 | −15% to −45% (secondary Austroads factors) | 21–63 | 0.1–0.2 | not given | $3–19 m |
| M10 cyclists 65+ falls (hypothetical) | 308 | −17% to −29% (falls in older people in general) | 13–22 | 0.0–0.1 | not given | $2–7 m |

- **Largest:** at 50% reach, M2 single-vehicle crashes avert 643–895 admissions a year (1.6–2.3% of national); M2 collisions 624 (1.6%); M1a 246–355 (0.6–0.9%). **Smallest:** M10 and M7a, 13–63 a year at 25% reach.
- In-hospital deaths averted stay small: at 50% reach, M2 collisions 7.2 a year, M1a 4.5, M2 single-vehicle 3.3.
- No scenario for M3 (speed is not in the data), M4 (the effect is a per-segment odds ratio), M5 (no effect measured), M6b, M8 (outcome is licences), M9, M11 (outcome is restraint use).
- Hospital cost averted is a small share of social cost averted: about 5% for the whole typical year and roughly 6–34% across these scenarios (groups with longer stays have higher shares). Most of the value is lost earnings, household output and care.
- **Key honest message: in our scenarios no single measure moves the national total by more than about 2% (best case 2.3%, at 50% reach), and results cannot be summed. A package, and better data to see what works, are needed.** Judge post-crash care by deaths and disability, because it raises admissions by creating survivors.

### 1.5 The ageing outlook to 2031

If 2019–21 admission rates stay the same, ageing alone raises admissions of pedestrians aged 65+ from 541 to 773 a year (+43%) and cyclists aged 65+ from 908 to 1,220 (+34%); together about 1,450 to 1,990 (+37.5%) [T4-V13, ABS 2022-base medium series]. The 65–74 population grows 26.1% and the 75+ population 57.6%. ABS scenarios give 743–781 and 1,161–1,234. This is "if rates stay the same", not a forecast: rates could rise (more older riding, e-bikes) or fall (safer streets). Ageing did not cause the 2011–21 rise; it is a reason older-pedestrian and older-rider measures matter more each year.

---

## 2. Solution packages, one per chapter

Each package gives who is hurt, what works (grade, effect, setting), what Australia already does, the gap and ask by who acts, cost and return, an indicator, and the illustrative impact with its reach. "(unconfirmed)" marks status resting on a snippet [S].

### 2.1 Chapter 1: the national picture, roads and data

**Who is hurt.** 39,598 admissions, 210,074 bed days and 197.7 in-hospital deaths a year. Admissions rose 16.1% from 2011 to 2021 while population rose 15.0%; about 93% of the rise is more people [SYN-5]. Car occupants and motorcyclists living in regional and remote areas are 9,486 admissions (24.0%) and 49.7 deaths a year.

**What works.**
- *M2 roundabouts at high-speed junctions (A).* Fatal crashes about −65%, injury crashes about −40%; 44 studies, international [SYN-29].
- *M2 sealed shoulders and edge lines (B).* WA, about 1,000 km: all run-off-road crashes −35.5%, fatal and serious −25.5%, benefit-cost ratio (BCR) 2.1, preliminary [SYN-63]. Each extra star roughly halves fatal and serious risk (C, modelled) [SYN-30].
- *M3 cameras (B).* Fatal and serious crashes −11–44% near sites, 35 studies, a range not a pooled effect [SYN-24].

**Already in place.** NRSS 2021–30: 50% fewer deaths and 30% fewer serious injuries by 2030, the serious-injury target being interim [SYN-7]. The Mid-term Review was released on 17 September 2026 (secondary source, unconfirmed [T3b-2a]); the fate of the 30% target is not verified. The Data Hub carries an AIHW hospitalised-injury series, 2011–21, any admission, about two-year lag, no Indigenous status [T3b-1]. Black Spot $150 million in 2026–27 (unconfirmed [T3-18]). Phone and seatbelt cameras run or announced in every state (unconfirmed [T3-21]).

**Gap and ask.**
- **Federal:** a ring-fenced stream for regional, remote and community-access roads, because standard appraisal undervalues low-traffic remote roads [SYN-64]; report star-rating progress by state.
- **Federal and State:** fund a linked police–hospital–death series with Indigenous status, e-bike and e-scooter codes and distance travelled. Linked estimates were about 9% lower than hospital-only in seven jurisdictions, not WA [SYN-11].
- **State:** keep cameras funded and publish hours and results; NT and SA complete detection; publish admission-rule notes so Queensland, Tasmania and NT counts can be compared.

**Cost and return.** Perth roundabout $250,000 (single lane) to $1.35 million (two lane), 2023–24 [T2-R7]. Sealed shoulder $100,000–500,000 a km; edge lines under $100,000 a km; roadside barrier $100,000–500,000 a km (WA bands, 2021) [T2-R6]. Black Spot BCR 7.7 and a camera package of at least 10 are unconfirmed. *Scale check:* M2 single-vehicle at 25% reach averts about $47–134 million of social cost a year (2025 dollars); this is not a BCR.

**Indicator.** M2 single-vehicle admissions, regional and remote residents: 5,041 a year (2017–19), 5,107 (2021).

**Illustrative impact.** M2 single-vehicle at 25% reach: 321–447 admissions a year (0.8–1.1%); at 50%: 643–895 (1.6–2.3%). M2 collisions at 25%: 312. Not additive.

### 2.2 Chapter 2: older riders

**Who is hurt.** Per-person admissions of cyclists aged 65+ rose about 84% from 2011 to 2021 [SYN-5]. Falls with no collision are 44% of older-cyclist admissions; cars about one in five. A typical year has 421 older-cyclist admissions in path-hazard crashes (M5), 146 hit by a car or heavy vehicle (M4; 7.8-day stay) and 308 in falls (M10). E-bikes cannot be seen in our data, and participation surveys are flat (50+ weekly riders 6.7% to 6.6%) [SYN-37], so more riding is likely but not measured.

**What works.**
- *M4 separated, connected routes (B for route risk; no Australian injury evaluation).* Odds ratio 0.11 (0.02–0.54) per route segment against major streets with parked cars and no bike facilities, Toronto and Vancouver [SYN-32]. Cochrane found no robust effect and possible junction harm [SYN-33].
- *M5 path hazard audits (D).* No effect measured. ACT: 11.8 crashes per 1,000 cyclists on shared paths against 5.8 on lanes [SYN-35].
- *M10 strength and balance (A for falls in general; D for cycling falls).* Falls −23% (rate ratio 0.77, 0.71–0.83), 59 studies [SYN-39].

**Already in place.** Active Transport Fund, $100 million to 2028–29 plus $50 million a year (unconfirmed [T3-19]). No path-audit policy or older-rider cycling programme found (unconfirmed). Queensland requires EN 15194 e-bikes (from 1 July 2026) and, from 31 August 2026, riders aged 16+ with at least a Learner licence, with a medical exemption [T4-V5]. The ACCC opened a national e-bike safety consultation in October 2026 [T4-V1].

**Gap and ask.**
- **Council:** audit busy shared paths for surfaces, edges, bollards and pinch points; evaluate injuries before and after.
- **State and Council:** tie cycling funds to separation standards, width for mixed speeds, protected junctions and injury evaluation.
- **Health system and Community organisations:** strength-and-balance classes that reach older riders, with evaluation of cycling falls; pilot e-bike trial-and-skills courses.
- **Federal:** an ACCC national e-bike standard; national counts of distance ridden by age. **State:** tell older riders who gave up a licence about Queensland's exemption.

**Cost and return.** Protected on-road cycleway $0.5–2.5 million a km; off-road path $0.5–2.0 million a km (Victoria, 2025) [T2-R8]. Cost-benefit studies including health and travel time: Cairns 7.4, David Low Way 4.3, Veloway 1 Stage D 0.4 [T2-R15–17]. No BCR for M5 or M10.

**Indicator.** Cyclists 65+ in path-hazard crashes: 10.8 → 14.5 per 100,000 aged 65+ (2017–19 → 2021).

**Illustrative impact.** M10 is hypothetical: at 25% reach, 13–22 admissions a year (0.0–0.1%), about $2–7 million. No scenario for M4 or M5.

### 2.3 Chapter 3: pedestrians

**Who is hurt.** 2,696 admissions (6.8%), 29,066 bed days, 54.7 in-hospital deaths (27.7%); about 1 in 7 of all road deaths [SYN-5]. Pedestrians 65+ hit by a motor vehicle: 559 admissions, a 17.6-day stay, 26.7 deaths, 45.5 per 1,000 admitted.

**What works.**
- *Lower impact speed (A).* Fatality risk about 5% at 30 km/h, 13% at 40, 29% at 50 [SYN-18, SYN-7].
- *M1 40 km/h limits (B).* Victoria's new limits: casualty crashes −9.7%, pedestrian crashes −23.8% [SYN-21]. Melbourne strips: casualty −14%, fatal and serious −17% [SYN-22]. Toronto −67%, not significant against comparators [SYN-19]. Signs alone moved speeds little in Yarra [SYN-20].
- *M7 crossings (C).* Austroads factors: raised platform 20%, kerb extension 35%, refuge 15–45%, signals 45%, not additive, originals not opened [SYN-25]. No injury effect found for longer walk times.
- *M6 pedestrian-detecting braking (B, US police data).* 25–27% fewer pedestrian crashes, 29–30% fewer injury crashes; no effect in unlit dark, at 80 km/h or more, or when turning [SYN-27]. Mandate modelled at 582 lives over 35 years, BCR 1.7–2.1 [SYN-16].

**Already in place.** *Vehicles [V, legislation].* ADR 98/01 (pedestrian AEB): new models from 1 August 2024; "all vehicles" from 1 August 2026 means categories MA, MB, MC and NA (cars and light goods vehicles) only, no retrofit [T3-1]. ADR 98/02 (also detects bicycles) and ADR 107/00 (lane keeping), made 12 March 2026: new models 1 March 2028, all 1 March 2029 [T3-3, T3-4]. Motorcycle ABS (ADR 33/01): new models from November 2019, all from November 2021 [T3-6]. *Speed.* No state has a 30 or 40 km/h default on local streets (unconfirmed, apart from NSW's 40 km/h high-pedestrian zones [T3-11]). WA allows 1.0 m/s walk timing only near aged care, hospitals and schools or where over 15% of users are children, older or mobility-impaired [SYN-26].

**Gap and ask.**
- **State:** make 40 km/h the default in shopping strips and around schools and aged care; fund councils to build calming that makes the limit self-enforcing.
- **Council:** refuges, kerb extensions and raised crossings near aged care, hospitals and shops; trial longer walk times and report injuries.
- **Federal and State fleet buyers:** buy five-star vehicles with pedestrian- and cyclist-detecting braking now; fund used-car safety information. Mandates reach the fleet over 10–20 years.
- **Federal:** test pedestrian AEB in the dark and when turning; examine front-end design (SUVs were 60.7% of 2025 new sales [T4-V10]; overseas, odds of pedestrian death are 1.44 times higher [SYN-28]; our data show no Australian trend).

**Cost and return.** Perth: raised intersection with signals $1.27 million; calming on 690 m $650,000; refuge or kerb extension $100,000–500,000 [T2-R6, R7]. No unit cost for area-wide 40 km/h; Austroads finds all 12 speed-reduction scenarios above 1 [T2-R14].

**Indicator.** Pedestrians 65+ hit by a motor vehicle: 14.3 → 10.9 per 100,000 aged 65+.

**Illustrative impact.** At 25% reach: M1b 65–160 admissions a year (0.2–0.4%), $10–48 million; M7a 21–63; M6a (US effect) 172–178. These overlap.

### 2.4 Chapter 4: riders after 2020

**Who is hurt.** Cyclist admissions: 7,112 a year (2017–19), 8,163 in 2021. In April–December 2020, 69.5% of the rise (1,238 admissions) was falls with no collision; collisions with cars rose 5.9%; women +40.8%, ages 8–16 +41.1% [SYN-5]. Motorcyclists: 8,762 admissions and 28.0 deaths. Victoria recorded more speeding [SYN-46]. About 70–92% of April's fall in crash admissions is also seen in other hospital activity.

**What works.** M4 and M5 as in 2.2; M1 as in 2.3. M3 cameras −11–44% near sites [SYN-24]; Victoria's pandemic review urged steady enforcement when roads empty (association, not an effect size) [SYN-46]. Victoria's pop-up lanes (94.6 km): volumes about +6%, 65% of 702 users felt safer, 9% worse; only 7.7 km was separated and no injury evaluation exists [SYN-47] (D for injuries).

**Already in place.** Cameras (2.1); motorcycle ABS (2.3); pop-up permanence patchy (unconfirmed [T3-28]); 2026 e-bike rules (2.2).

**Gap and ask.**
- **State and Council:** keep pop-ups where they work, close gaps with separated links, evaluate injuries before and after; audit shared-path hazards where falls dominate.
- **State:** keep enforcement running and publish results through shocks.
- **Federal:** count distance cycled and ridden, with e-bike codes, to separate "more riding" from "riskier riding"; fund a study of the motorcyclist rise, which has no published explanation.

**Indicator.** Cyclists hit by a car or heavy vehicle: 6.5 → 6.3 per 100,000.

**Illustrative impact.** M1a at 25% reach: 123–178 admissions a year (0.3–0.4%), $18–53 million. No scenario for M3, M4 or M5.

### 2.5 Chapter 5: First Nations people and remote communities

**Who is hurt.** First Nations people had 1,840 admissions a year in 2017–19 (4.6% of national; counts are lower bounds) and 2,220 in 2021. On recorded rates the First Nations rate was about 1.5 times the non-Indigenous rate in 2021 (1.52 crude, 1.49 age-standardised). Part of the rise reflects counting: the per-person rise lies between about +14% and +56%, 57–76% of the rise in counts remains after corrections, and remote areas rose 41% [SYN-5]. Motorcyclists (187 to 520) supply 31.6% of the rise; no published study explains it. Distance, high-speed rural roads and licensing barriers explain higher risk; they do not explain the specific rise.

**What works.**
- *M8 licensing support (C for licences gained; **D for injuries: no study shows fewer crashes or injuries**).* Driving Change (NSW; The George Institute with 12 partners, not all community-controlled): supervised practice, odds ratio 2.4 (1.9–3.1) for gaining a licence; no comparison group [SYN-56]. DriveSafe NT Remote (NT Government): learner licences +24% against +13% [SYN-57]. On the Right Track (SA Government, Aboriginal staff): 528 learner and 155 provisional licences, 2017–21 [SYN-58].
- *Fines and suspension (C).* ALRC Recommendation 12-2 [SYN-60]; NSW disqualification reform did not change reoffending [SYN-61].
- *M9 trauma care (B).* Victoria: adjusted odds of in-hospital death 0.62 (0.48–0.80) for major trauma [SYN-41]; remote retrieval delays documented, no effect size [SYN-65].
- *M11 child restraints (B for restraint use; not First Nations-specific).* Sydney trial 43% against 31% optimally restrained; Shoalhaven pilot odds ratio 2.06 (1.09–3.90) [SYN-62]. First Nations children 0–7 are 76 admissions a year and have not risen.

**Already in place (unconfirmed [T3-25]).** Licensing programmes in NSW, Queensland, SA and the NT are **government-run**; Driving Change was led by The George Institute with partners. WA funds an Aboriginal corporation (Judumul) and a council-led programme, the only community-controlled delivery found. The NRSS has no First Nations numeric target, and a baseline was not found published [T3b-3].

**Gap and ask.**
- **State:** fund Aboriginal community-controlled organisations to design and deliver licensing and road-safety support. This follows self-determination and Closing the Gap Priority Reform One [CtG] (unconfirmed). It is a direction, not a result: **no study yet shows fewer injuries**, so build in independent evaluation of licences, crashes and hospital outcomes. Replace licence suspension for unpaid fines with hardship discretion and work-and-development orders.
- **Federal and State:** record Indigenous status in crash data; set a First Nations target and baseline with First Nations organisations; fund a remote and community-roads stream (2.1).
- **State and Health system:** publish retrieval-time targets for remote road crashes; fund restraint fitting through Aboriginal community-controlled health services.
- **Community organisations:** lead design, hiring and governance, with funding cycles long enough to measure outcomes.

**Cost and return.** No cost data for M8. Rural road costs as 2.1. Trauma service: $7,600 per life year gained (95% CI $5,524–19,333; 2012 dollars; one Melbourne centre) [T2-R18]. No BCR for M8 or M11.

**Indicator.** First Nations car-occupant admissions: 108.8 → 117.7 per 100,000 First Nations people (approximate).

**Illustrative impact.** None for M8 or M11: the studies measure licences and restraint use, not injuries.

---

## 3. Updated ranked platform

**Method.** The formula is unchanged from `SYNTHESIS.md` §3: injuries × evidence × equity, each scored 3, 2 or 1, then multiplied. Scores are analyst judgement, not data. Ties go to the stronger evidence, and are otherwise left tied. Evidence and equity scores are unchanged.

**What is new is the injuries score**, now tied to T1 and to what is already in place. **3** = large group (about 10% or more of admissions, or 25% or more of in-hospital deaths) and a clear gap. **2** = mid-size group (3–10% of admissions or 10–25% of deaths), or a large group with a smaller gap. **1** = small group (under 3% of admissions and under 10% of deaths), or a large group where the measure is mostly in place.

| Rank (old) | Measure | Inj. | Evid. | Equity | Score (old) | Already in place and marginal gain | Cost or BCR |
|---|---|---|---|---|---|---|---|
| 1= (1) | M1 Lower speeds with calming | 3 | 3 | 3 | 27 (27) | No state default of 30 or 40 km/h (unconfirmed). Pedestrians are 27.7% of in-hospital deaths. Large gain | Calming $0.3–1.3 million a project; Austroads: 12 of 12 scenarios above 1 |
| 1= (2) | M2 Safe System upgrades | 3 | 3 | 3 | 27 (27) | Black Spot and state programmes (unconfirmed); appraisal undervalues remote roads. Large gap in the remote and community stream | WA 2.1; Black Spot 7.7 (unconfirmed) |
| 3= (4) | M4 Separated cycle routes | 2 | 2 | 3 | 12 (12) | Active Transport Fund (unconfirmed). 65+ group rising fast. Gain depends on separation and junction standards | 0.4–7.4 incl. health and time |
| 3= (5) | M7 Safer crossings | 2 | 2 | 3 | 12 (12) | Only WA timing rule verified. Pedestrians 65+: 26.7 in-hospital deaths a year | $100,000–500,000 a crossing treatment |
| 3= (6) | M9 Post-crash care | 2 | 2 | 3 | 12 (12) | Trauma systems exist; no remote road-crash retrieval targets found (unconfirmed) | $7,600 per life year (one centre) |
| 6 (3) | M3 Cameras | **1** (2) | 3 | 2 | **6** (12) | In place in most states; gap is NT and SA coverage and continuity. Value of keeping it cannot be sized | At least 10 (unconfirmed) |
| 7 (8) | M11 Child restraint, Aboriginal services | 1 | 2 | 3 | 6 (6) | No state programme found (unconfirmed). 0.8% of admissions | none Australian |
| 8 (7) | M6 Vehicle safety, fleet turnover | **1** (2) | 2 | 2 | **4** (8) | Mostly mandated (2.3). Remaining gain: turnover speed, used-vehicle information, heavy and light commercial vehicles | 1.7–2.1 (modelled) |
| 9 (9) | M5 Path hazard audits | 2 | 1 | 2 | 4 (4) | None found (unconfirmed). Cheap; grade D, so evaluate | none found |
| 10 (11) | M8 Community-controlled licensing | 1 | 1 | 3 | 3 (3) | Government-run in four states; one community-controlled example. No injury evidence | none found |
| 11 (10) | M10 Falls and older-rider support | **1** (2) | 1 | 2 | **2** (4) | No road-safety programme found (unconfirmed). 0.8% of admissions today; all cyclists 65+ are projected +34% by 2031 at constant rates | none found |
| E | E1 Measure serious injury and exposure | not scored | | | do first | A hospital series exists; linkage, exposure, Indigenous status and e-bike detail missing | low cost, 2–5 years |

*Added, not scored:* a national e-bike safety standard (ACCC consultation, October 2026 [T4-V1]) sits beside M6; no injury evidence yet.

**What changed from `SYNTHESIS.md` §3, and why.**
1. **M3, M6 and M10 score lower on injuries.** M3 and M6 are mostly in place, so the marginal gain of the *ask* is smaller. They do not matter less: cutting cameras would cost lives. The ranking says where the next dollar goes. M10's group is only 0.8% of admissions; re-score if cycling-fall evidence appears.
2. **M4, M7 and M9 move up** (3=) as M3 and M6 drop. Their scores are unchanged.
3. **M1 and M2 stay tied.** M2's single-vehicle scenario is larger at 25% reach (321–447 against 123–178), but residence is not crash site, so its size is probably overstated. M1 has the clearer gap and the pedestrian death burden.
4. **E1 is reworded.** The line that no national data source reports the agreed measure is wrong [T3b-1].
5. **M6 facts updated** (ADR 98/02, 107/00, 98/01 scope). The platform is a package: in our scenarios no single measure moves the national total by more than about 2%.

---

## 4. What you can do

Personal actions lower personal risk. They do not replace safe streets. Where choice is limited (no safe crossing, no bike path, no licence pathway, an older cheaper car), the right ask is for services and infrastructure. Grade = strength of evidence that the action itself lowers injury. Non-Australian evidence is flagged; "(unconfirmed)" items rest on snippets and stay off the website.

### 4.1 Graded actions by group

| Group | Action | Grade | Evidence |
|---|---|---|---|
| Older riders and walkers | Strength and balance exercise, such as a community class; families can go to the first session | A (falls in general) | Falls −23% [SYN-39]; cycling falls and pedestrian injury not measured |
| Older riders, e-bike riders | Wear a well-fitted helmet, including on an e-bike | B (unconfirmed) | Head and brain injury risk 63–88% lower, US-led case-control studies [T4-S1]; required in all jurisdictions [T4-V1] |
| | Check an e-bike meets EN 15194 and 250 W; try it somewhere quiet first; use low assist on shared paths | C / D | ACCC reports hazards in non-compliant e-bikes [T4-V1]; no trial of rider training |
| Cyclists | Prefer separated paths or quiet streets where you can | B | Odds ratio 0.11 per route segment [SYN-32]; Cochrane weak [SYN-33] |
| | Front white and rear red light at night | B (unconfirmed) | Danish experiment of permanent running lights: 19% fewer injury accidents, self-reported [T4-S2] |
| Pedestrians | Use signals, refuges and raised crossings where they exist | C | Factors apply to the crossing, not to personal choice [SYN-25]; many streets lack one |
| | Reflective clothing or lights in the dark | C detection, D injury | Cochrane: 42 trials on driver responses, none on injuries [T4-V2]. Drivers must see people |
| Drivers | Stay at or under the limit; 40 km/h or less where people walk and shop | A | Risk 13% at 40, 29% at 50 [SYN-7, SYN-18] |
| | Choose a car with pedestrian-detecting braking and a high safety rating | B | US: 25–27% fewer pedestrian crashes, not in unlit dark [SYN-27] |
| | If you mostly drive in town, think twice about tall, blunt-fronted vehicles | B per crash (overseas) | Odds of pedestrian death 1.44 [SYN-28]. Many people need a ute for work; not blame |
| Motorcyclists | Choose a bike with ABS (required on new bikes above 125 cc from 2019, all from 2021 [T3-6]); wear rated protective clothing | B / C (unconfirmed) | US fatal crash rates 37%, then 22% lower with ABS [T4-V6, V7]; boots relative risk 0.46 [T4-S6] |
| Parents | Approved restraint for age and size, every trip; a trained fitter checks it | B (fitting help) | Sydney trial 43% against 31% optimally restrained [SYN-62]; legal in every state |
| Regional and remote (asks) | Ask about licensing support, ideally community-controlled; ask council or state for sealed shoulders, edge lines and safer junctions | C licences, D injuries; B (as infrastructure) | [SYN-56]; WA −25.5% fatal and serious run-off-road [SYN-63]. Requests to government |
| | Know your nearest trauma and retrieval service; carry a charged phone or beacon | D | No study tests beacons. Distance is a system gap, not a risk taken |
| Anyone | Report hazards to your council; ask for a speed or crossing review; back local groups and the E1 data ask | civic action | Not injury evidence |

### 4.2 Common advice with weak or mixed evidence

| Advice | What the evidence shows | Grade |
|---|---|---|
| "Wear hi-vis and you will be safe" | No trial measured injuries; 42 show it helps drivers detect people [T4-V2] | C / D |
| "Bike lights prevent crashes" | Required at night; one Danish experiment, 19% fewer injury accidents [T4-S2]; no Australian study | B |
| "Take a bike skills course" | Child training showed no injury benefit [SYN-49]; adult evidence not found | D |
| "Older people should stay off the road" | Not supported and not fair. The evidence supports changing the street | n/a |
| "Body armour prevents fractures"; "rear-facing is five times safer" | No association found in one study [T4-S6]; five-fold estimate not significant on re-analysis [T4-S10] | C |
| "Falls programmes reduce falls" | Exercise does (23%). Named programmes: no effect when delivery was weak (US); NSW study measured behaviour only (unconfirmed [T4-S4]) | A / C |

---

## 5. Emerging risks and future-proofing

Our hospital data end in 2021. These risks have grown since.

- **E-bikes.** BITRE data have no e-bike category, and ACCC says official e-bike injury reporting "is incomplete and inconsistent" [T4-V1]. AIHW appears to group e-bike injuries with mopeds and motorised bicycles; edition and 2026 changes are unconfirmed [T3b-4]. ACCC: sale and import "tripled" from 2020 to 2025. Victoria: 693 emergency presentations in 2025 against 150 in 2021 (+360%; not all departments captured); 1,097 presentations and 819 admissions in 2020–2025 [T4-V1]. St Vincent's Sydney: trauma-team presentations 45 (2023), 103 (2024), 200 (2025), more than half admitted [T4-V3, hospital release]. No Australian study reports older e-bike riders separately; the 84% older-cyclist rise is not shown to be e-bikes (C for the risk, D for "explains our rise").
- **E-scooters.** Victoria, 2017–18 to 2022–23: 1,680 emergency presentations, highest at ages 15–24 [T4-V4]; 4,694 in 2022–2025, over a third admitted [T4-V9, news summary]. State rules conflict across sources (unconfirmed). This mostly adds young people to hospital load (C).
- **Vehicle size.** SUVs were 733,831 of 1,209,808 new vehicles sold in 2025 (60.7%) [T4-V10]. New sales are not the fleet. Overseas the odds of pedestrian death are 1.44 times higher [SYN-28]; our pedestrian death rate per admission shows no rise 2011–19, so this is not shown to drive our trend (D). ANCAP's 2026 protocols add night and rain AEB tests; no front-end height limit found (unconfirmed).
- **Ageing.** See 1.5.

**Which measures these risks strengthen.**

| Measure | Effect | Why |
|---|---|---|
| M1, M7 | Strengthened | Ageing adds about 230 pedestrian and 310 cyclist admissions a year aged 65+ by 2031 at constant rates; the 75+ group grows 58% and has the highest pedestrian rate. E-bikes and scooters gain from slower streets |
| M4 | Changed | Routes must carry e-bikes and scooters at mixed speeds; width and junctions matter more |
| M5 | Strengthened | Higher speeds on shared paths make edges and fixed objects worse (still D) |
| M6 | Strengthened, changed | SUV share; ANCAP 2026 tests; slow turnover. A national e-bike standard belongs here |
| M9 | Strengthened | More older patients; most St Vincent's e-bike cases admitted |
| M10 | Strengthened | Falls are 44% of older-cyclist admissions; exercise works (A); e-bike skills untested (D) |
| E1 | Strengthened most | E-bikes and e-scooters are invisible in our data; add codes to hospital and police records |
| M3, M8, M11 | Unchanged | No direct link |

---

## 6. Indicator framework

Each indicator can be tracked from a BITRE-type series. **Sources:** B = BITRE hospitalised road-crash injuries, national file (traffic cause); B+ABS = the same counts per ABS estimated resident population (June quarter), computed each year and averaged for 2017–19; BFN = BITRE First Nations workbook, with the ABS back-cast First Nations population. 2021 is COVID-affected, so it is a marker, not a trend. Deaths in the file are complete only to 2019.

| Indicator | Measure | Source | 2017–19 | 2021 | Direction | Data gap |
|---|---|---|---|---|---|---|
| Urban pedestrian, cyclist, motorcyclist admissions hit by car or heavy vehicle (Major Cities residents), a year | M1 | B | 5,074 | 4,613 | Down | Speed, street location, exposure |
| Pedestrian admissions per 100,000 | M1 | B+ABS | 10.8 | 9.1 | Down | Walking exposure |
| Single-vehicle admissions, car occupants and motorcyclists, regional and remote residents, a year | M2 | B | 5,041 | 5,107 | Down | Crash location, star rating |
| Collisions with another motor vehicle, same group, a year | M2 | B | 3,119 | 3,183 | Down | Junction type |
| Car-occupant and motorcyclist admissions per 100,000 (reach only) | M3 | B+ABS | 116.9 | 110.6 | Down | Speed, compliance, camera coverage |
| Cyclists hit by car or heavy vehicle per 100,000 | M4 | B+ABS | 6.5 | 6.3 | Down | Kilometres cycled, route type |
| Same, aged 65+, per 100,000 aged 65+ | M4 | B+ABS | 3.7 | 5.3 | Down | Kilometres by age |
| Cyclists, path-hazard crashes, per 100,000 | M5 | B+ABS | 15.8 | 18.1 | Down | Exposure; hazard type; e-bike share |
| Same, aged 65+ | M5 | B+ABS | 10.8 | 14.5 | Down | Exposure by age |
| Pedestrians hit by car, pick-up or van per 100,000 | M6 | B+ABS | 9.5 | 8.0 | Down | Fleet share with AEB |
| Pedestrians 65+ hit by motor vehicle per 100,000 aged 65+ | M7 | B+ABS | 14.3 | 10.9 | Down | Crossing type |
| First Nations car-occupant admissions, a year | M8 | BFN | 1,016 | 1,158 | Down | Licence status, vehicle access, Indigenous status in crash data |
| Same, per 100,000 First Nations people | M8 | BFN | 108.8 | 117.7 | Down | Lower bound; approximate population |
| In-hospital deaths per 1,000 admitted, national | M9 | B | 5.0 | not comparable | Down | Linked 30-day deaths, disability, retrieval times |
| Same, Remote residents | M9 | B | 4.5 | not comparable | Down | Time to hospital; deaths before arrival |
| Cyclists 65+ in non-collision crashes per 100,000 aged 65+ | M10 | B+ABS | 7.9 | 10.5 | Down | Kilometres by age; e-bike share |
| Car passengers aged 0–7 admitted per 100,000 aged 0–7 | M11 | B+ABS | 13.3 | 11.6 | Down | Restraint use and fit |
| First Nations children 0–7 admitted, a year | M11 | BFN | 76.3 | 86.0 | Down | Restraint use; no rate possible |
| Admissions with residence "missing", % | E1 | B | 2.6 | 1.6 | Down | Is itself the data-quality indicator |
| Admissions with counterparty "other and unspecified", % | E1 | B | 11.4 | 11.8 | Down | Linked police-hospital record |
| Road deaths, a year | all | ARDD; BITRE bulletin | not in inputs | 1,130 (BITRE 1,129 after revision); 1,314 in 2025, preliminary | Down | 2025 subject to revision |

A fall in an indicator is not proof a measure worked: exposure is not recorded, and better post-crash care raises admissions by creating survivors. E1 comes first because most other rows cannot be read without it.

---

## 7. Website-ready copy v2

Only [V] sources and our own data. Source tags are short forms of the entries in section 10. Own-data figures come from `DATA_CHECKS.md` and `T1_burden.md`. Nothing here uses the claims `REPORT.md` §4.4 lists as unsupported.

### 7.1 Per-chapter "What the evidence says works" cards

**Chapter 1**
- Kicker: What the evidence says works
- Heading: Count serious injuries nationally and fix the roads where they happen
- Bullet 1: A national hospital series exists (AIHW, 2011–21, about two years behind). No national series links it to police records, and it has no Indigenous status or e-bike detail. The strategy's interim target of 30% fewer serious injuries by 2030 cannot be fully checked without that link. [Data Hub; NRSS 2021–30; Austroads 2023]
- Bullet 2: Converting junctions to roundabouts cut fatal crashes by about 65% and injury crashes by about 40% across 44 studies, mostly overseas. Austroads estimates each extra road star roughly halves the risk of death or serious injury (a modelled estimate). [Elvik 2017; Austroads AusRAP]

**Chapter 2**
- Kicker: What the evidence says works
- Heading: Separate riders from traffic, fix path hazards, and measure the results
- Bullet 1: In two Canadian cities, cycle tracks carried about one-ninth the injury odds per route segment of busy streets with parked cars and no bike facilities (odds ratio 0.11; range 0.02–0.54). A Cochrane review found the wider evidence weak. Cars feature in about one in five older-cyclist admissions. [Teschke et al. 2012; Mulvaney et al. 2015; BITRE data]
- Bullet 2: About 44% of older cyclists' admissions are falls with no collision, yet no study has tested whether fixing path surfaces, edges and bollards prevents them. Strength and balance exercise cuts falls in older people by 23% generally; cycling falls are unstudied. [BITRE data; Sherrington et al. 2019]

**Chapter 3**
- Kicker: What the evidence says works
- Heading: Slower streets, safer crossings, and braking that detects pedestrians
- Bullet 1: A pedestrian's risk of dying is about 5% when hit at 30 km/h, 13% at 40 and 29% at 50. Victorian roads with newly set 40 km/h limits saw 23.8% fewer pedestrian crashes. Signs alone changed speeds little in a Melbourne trial, so pair limits with calming. [Hussain et al. 2019; NRSS 2021–30; MUARC 2026; Lawrence et al. 2020]
- Bullet 2: New car models must detect pedestrians and brake from 1 August 2024, and every new car and light goods vehicle from 1 August 2026. US police data link this to 25–27% fewer pedestrian crashes, but not in unlit dark, at 80 km/h or more, or when turning. [ADR 98/01; Cicchino 2022]

**Chapter 4**
- Kicker: What the evidence says works
- Heading: Safer riding after 2020: connected routes, calmer streets, steady enforcement
- Bullet 1: From April to December 2020, about 70% of the rise in cyclist admissions was falls with no collision; collisions with cars rose 6%. Victoria's 94.6 km of pop-up lanes raised riding about 6%, and 65% of 702 users said safety improved. Injuries were not evaluated. [BITRE data; MAV 2023]
- Bullet 2: Victorian roads with newly set 40 km/h limits had 9.7% fewer casualty crashes. Near speed cameras, fatal and serious crashes fell 11–44% in before-and-after studies, and Victoria's pandemic review urged keeping enforcement going when roads empty. [MUARC 2026; Wilson et al. 2010; MUARC Report 366]

**Chapter 5**
- Kicker: What the evidence says works
- Heading: Licensing support with evaluation, safer rural roads, and better data
- Bullet 1: In NSW, supervised driving practice gave 2.4 times the odds of gaining a licence (Driving Change, led by The George Institute with partners). Government-run services in the NT and SA also helped people gain licences. No study has measured fewer crashes or injuries, so fund community-controlled delivery with evaluation. [Cullen et al. 2018; Cullen et al. 2017; SA DIT 2023]
- Bullet 2: Sealing shoulders and adding edge lines on rural roads in Western Australia cut run-off-road crashes by 35.5% and serious ones by 25.5% (preliminary), at a benefit-cost ratio of 2.1. BITRE argues remote roads need equity-weighted appraisal. [Curtin-Monash ARC 2016; BITRE 2025]

### 7.2 Closing section

**Heading:** What the evidence says would lower the injury toll

**Intro:** Road deaths fell between 2011 and 2021 but have risen since, to 1,314 in 2025 (preliminary). About 39,500 people were still admitted to hospital in 2021, and the per-person rate did not improve. Most of the rise in admissions is population growth; the rest falls mainly on cyclists, motorcyclists and drivers. In our scenarios, even at half reach, no single measure cuts admissions by more than about 2%, so a package is needed. Each action carries an evidence label.

**Pillar 01 · Councils: streets where people walk and ride**
- Set 30–40 km/h with physical calming in shopping strips and around schools and aged care. Signs alone change speeds little. (strong evidence)
- Add refuges, kerb extensions and raised crossings where older people cross, and trial longer walk times near aged care. (some evidence)
- Audit shared paths for broken edges and bollards, and measure injuries before and after any fix. (unproven)

**Pillar 02 · State and federal governments: roads, vehicles and numbers**
- Count serious injuries nationally by linking hospital and police records, with Indigenous status and e-bikes recorded, so the 2030 target can be checked. (data step)
- Fund roundabouts, flexible barriers and sealed shoulders, with a stream for regional, remote and community access roads. (strong evidence)
- Keep cameras and enforcement running through shocks, and speed up fleet turnover to cars that detect pedestrians and cyclists. (some evidence)

**Pillar 03 · Communities and the health system: led by those most affected**
- Fund Aboriginal community-controlled licensing and road-safety programmes, with independent evaluation of crashes and injuries, not only licences. (unproven)
- Offer strength and balance classes to older Australians. They cut falls by about a quarter; cycling falls are unstudied. (strong evidence)
- Publish retrieval-time targets for road crashes in remote areas, and judge post-crash care by deaths and disability, not admissions. (some evidence)

### 7.3 "What you can do" box

Heading: What you can do. Streets and vehicles matter most; these lower your own risk.

| Action (≤20 words) | Evidence |
|---|---|
| Slow down where people walk: a pedestrian's risk of dying is about 13% at 40 km/h, 29% at 50. | strong |
| Join a strength and balance class. Exercise cut falls by 23% in older people overall; cycling falls are untested. | strong |
| Choose a car that brakes for pedestrians. US data link this to 25–27% fewer pedestrian crashes, not in unlit dark. | some |
| Prefer separated tracks: per route segment, injury odds were about one-ninth those of busy streets with parked cars (Canada). | some |
| Have a fitter check your child's seat. A Sydney trial found fitting help raised correct use from 31% to 43%. | some |
| Reflective clothing and lights help drivers notice you at night. No trial shows fewer injuries, and drivers must still look. | unproven |
| Report broken paths and unsafe crossings to your council. It is civic action; no study shows it prevents injuries. | unproven |

*Source tags:* [Hussain 2019; NRSS 2021–30]; [Sherrington 2019]; [Cicchino 2022; ADR 98/01]; [Teschke 2012]; [Keay 2012]; [Kwan and Mapstone 2006]; [civic action, no source].

### 7.4 "Size of the prize" figure: content specification

**Purpose.** Show how large each target group is and how little any one measure could take off the national total.

**Headline claim (15 words).** In our scenarios, even at half reach, no single measure cuts admissions over about 2%.

**Data table.** Typical year 2017–19. Scenario = admissions averted a year, with share of all national admissions (39,598) in brackets.

| Measure | Target group | Admissions a year | Bed days a year | Scenario at 25% reach | At 50% reach (headline check) |
|---|---|---|---|---|---|
| M1 | Urban pedestrians, cyclists, motorcyclists hit by car or heavy vehicle | 5,074 | 41,808 | 123–178 (0.3–0.4%) | 246–355 (0.6–0.9%) |
| M1/M7 | All pedestrians | 2,696 | 29,066 | 65–160 (0.2–0.4%) | 131–321 (0.3–0.8%) |
| M2 | Regional and remote car occupants and motorcyclists, single-vehicle | 5,041 | 29,979 | 321–447 (0.8–1.1%) | 643–895 (1.6–2.3%) |
| M2 | Same group, collisions with another motor vehicle | 3,119 | 20,405 | 312 (0.8%) | 624 (1.6%) |
| M4, M5 | Cyclists hit by car or heavy vehicle (1,614); cyclists in path-hazard crashes (3,940) | 1,614; 3,940 | 6,916; 10,958 | no scenario | no scenario |
| M6 | Pedestrians hit by car, pick-up or van (US effect) | 2,368 | 24,642 | 172–178 (0.4%) | 343–355 (0.9%) |
| M7 | Pedestrians 65+ hit by motor vehicle | 559 | 10,015 | 21–63 (0.1–0.2%) | 42–126 (0.1–0.3%) |
| M10 | Cyclists 65+, falls (hypothetical) | 308 | 1,753 | 13–22 (0.0–0.1%) | 26–45 (0.1%) |

**Source CSVs.** `processing/research_checks/out/sol_burden_summary.csv` (groups, admissions, bed days) and `sol_scenarios.csv` (use the rows with reach 0.25 and 0.5; fields `adm_averted_low`, `adm_averted_high`, `pct_of_national_adm_low`, `pct_of_national_adm_high`). The M1b/M7b pedestrian group is one group; show it once (the table row uses M1b; M7b on the same group gives 101–303 at 25% reach, 0.3–0.8%, and 202–607 at 50%, 0.5–1.5%, still under 2%).

**Suggested encoding.** Horizontal bars sorted by admissions a year, one row per measure. On the same axis, overlay a range bar for admissions averted at 25% reach, with a tick at the 50% upper bound, and a reference line at 2% of national admissions (about 790 a year). Do not stack or total the bars. Mute "no scenario" rows; hatch M10 (hypothetical) and M6 (US effect).

**Caveat line.** Illustrative scenarios, not forecasts. Groups overlap: the ten sizeable groups in this report (not all shown) together cover 70.1% of admissions (36,807 if added separately, which double-counts), and effects are not additive. M6 uses a US effect; M10 is hypothetical; "reach" is the share of the group's injuries at treated sites or in treated cars.

**Alt text.** Bar chart of nine groups of people hurt on the road each year, from 5,074 urban road users to 308 older cyclists, with ranges for how many hospital admissions each measure might avert in our scenarios. Even if a measure reached half its group, the best case is about 900 admissions a year, 2.3% of 39,598. In our scenarios no single measure passes 2.3% of the national total.

---

## 8. Corrections and updates to SYNTHESIS.md and the live site

| # | Item | Old | New | Source |
|---|---|---|---|---|
| 1 | Pedestrian death rate (SYNTHESIS §0) | "about 4.5 times as often as other road users, at every age" | 2.3–4.7 times depending on age; about 4.5 times overall (4.52, 4.10–4.98) | SYN-5 |
| 2 | E1 and ch1 card bullet 1 | "no national data source reports the agreed measure" | A national hospital series exists (AIHW, any admission, 2011–21, about two-year lag, no Indigenous status). Missing: linkage to police data, exposure, Indigenous status, e-bike detail | T3b-1 |
| 3 | M6 and ch3 card bullet 2: ADR 98/01 | "all new vehicles from 1 August 2026" (our reading) | From 1 August 2026 for categories MA, MB, MC, NA (cars and light goods vehicles); not motorcycles, buses or heavy trucks; no retrofit | T3-1 |
| 4 | M6: ADR 98/02, ADR 107/00, motorcycle ABS | "at consultation; unconfirmed"; "industry reports 2028 and 2029"; ABS absent | Both ADRs made 12 March 2026: new models 1 March 2028, all 1 March 2029 (98/02 detects bicycles too). ADR 33/01 ABS in force: November 2019 new, November 2021 all | T3-3, T3-4, T3-6 |
| 5 | Road deaths (§6 #34, ref 68) and ch1 headline | 1,306 in 2025 (ACRS summary of the Mid-term Review) | 1,314 in 2025 (BITRE, December 2025, preliminary). 2021: ARDD file 1,130, BITRE now 1,129. Keep "the road toll fell 2011–21", add "deaths have since risen". Do not cite the Mid-term Review's death figures | T3-7 |
| 6 | Ch5 card heading and bullet 1; T4 §2.7 | "Community-controlled licensing"; "2.4 times as likely"; "community-run" programmes | NSW, Qld, SA and NT programmes are government-run; Driving Change was led by The George Institute with partners. Say "2.4 times the odds". Community-controlled delivery is a recommended direction, with evaluation | SYN-56–58; T3-25 |
| 7 | Passing-distance claim (§6 #10) | "remove, or confirm" | Confirmed from the abstract: against roads with no lane and no parked cars, a bike lane without parked cars −27 cm, with parked cars −40 cm (60 cyclists, 18,527 passes). May be restored with that qualifier | T3-9 |
| 8 | E-bike coding | "coded as motorcycles: unconfirmed" | Partly supported: AIHW groups e-bikes with motor scooters, mopeds and motorised bicycles (snippet). Name no edition or date | T3b-4 |
| 9 | Mid-term Review; First Nations baseline | undated; "due late 2025" | Released 17 September 2026, independent review by EY (secondary). Fate of the 30% target not verified; successor plan "in development". Baseline not found published | T3b-2, T3b-3 |
| 10 | M3 and M1 status | "kept at full strength"; "already used in Victorian strips" | Add NSW's 2020 sign removal and reversal. Add that no state has a 30 or 40 km/h default | T3-20; T3 §2 |
| 11 | Platform ranking (§3) | M3 third, M6 seventh, M5 ninth, M10 tenth | M3 sixth, M6 eighth, M5 ninth, M10 eleventh; M4, M7, M9 tied third | Section 3 |
| 12 | Minister's brief; ageing | no scenario message; no outlook | Add: in our scenarios no single measure moves national admissions by more than about 2%; ten groups cover 70.1%; pedestrians 65+ 541 → 773 and cyclists 65+ 908 → 1,220 by 2031 at constant rates | T1; T4-V13 |
| 13 | T3 Data Hub "9,395 in 2023" | key figure | Drop; use 2021 = 39,505 | T3b-1 |

---

## 9. Limitations

- **Scenarios** are illustrative: effects come from different settings, assume the effect applies to all admissions in the reached group, and cannot be added. Residence is not crash site. Six measures have no scenario.
- **Costs.** One social-cost study; price years differ and only CPI moves them; public hospitals only; no Australian hospital cost per road-crash admission; no unit cost for area-wide 30/40 km/h; no BCR for M5, M8 or M10; several BCRs unconfirmed.
- **Policy landscape.** Federal and AIHW sites were blocked, so most state and funding items are snippets. The Mid-term Review was not opened.
- **Data.** Hospital data end in 2021; e-bikes and e-scooters are invisible; in-hospital deaths are incomplete for 2020–21 and miss deaths before arrival; no exposure data. First Nations counts are lower bounds with no death counts.
- **Personal advice** rests partly on snippets and US or European studies. The **ageing projection** holds 2019–21 rates fixed in wide age bands. **Scoring** in section 3 is analyst judgement.

---

## 10. References

[V] = opened and read; [S] = snippet or secondary only. Entries tagged SYN-n, T2-Rn, T3-n, T3b-n and T4-Vn/Sn keep the numbers, URLs and DOIs of the lists in `SYNTHESIS.md` §7 and `report/research/solutions/`; only those cited here are named.

**Own data.** `T1_burden.md` and `processing/research_checks/out/sol_*.csv` [V] (BITRE hospitalised-injury file; ABS population). SYN-5 `DATA_CHECKS.md` Parts 1–2 [V, re-derived].

**From SYNTHESIS §7 (all [V]).** SYN-7 NRSS 2021–30. SYN-11 Austroads AP-R694-23. SYN-16 AEB Regulation Impact Statement. SYN-18 Hussain et al. 2019. SYN-19 Fridman et al. 2020. SYN-20 Lawrence et al. 2020. SYN-21 MUARC 2026. SYN-22 Stephan et al. 2019. SYN-24 Wilson et al. 2010 (Cochrane). SYN-25 NZTA reproducing Austroads AP-R625-20. SYN-26 Main Roads WA 2026. SYN-27 Cicchino 2022 (US). SYN-28 Robinson et al. 2026. SYN-29 Elvik 2017. SYN-30 Austroads AusRAP. SYN-32 Teschke et al. 2012. SYN-33 Mulvaney et al. 2015 (Cochrane). SYN-35 De Rome et al. 2014. SYN-37 Munro 2019. SYN-39 Sherrington et al. 2019 (Cochrane). SYN-41 Cameron et al. 2008. SYN-46 MUARC Report 366. SYN-47 MAV 2023. SYN-49 Richmond et al. 2014. SYN-56 Cullen et al. 2018. SYN-57 Cullen et al. 2017. SYN-58 SA DIT 2023. SYN-60 ALRC 2017. SYN-61 BOCSAR CJB 243. SYN-62 Keay et al. 2012; Hunter et al. 2014. SYN-63 Meuleners et al. 2011; Curtin-Monash ARC 2016. SYN-64 BITRE 2025 RR158. SYN-65 Brameld and Meuleners 2018.

**From T2.** R1 BITRE/ANU *Social Cost of Road Crashes* 2022 [V]; R2 Office of Impact Analysis, Value of statistical life, Jan 2026 [V]; R3 IHACPA NHCDC 2023–24 [V]; R6 Main Roads WA Treatment Resource Guide 2021 [V]; R7 Main Roads WA Black Spot 2023–24 [V]; R8 Infrastructure Victoria 2025 [V]; R12 AEB RIS [V]; R14 Austroads AP-R754-26 [V]; R15–17 Qld TMR cycleway evaluations [V]; R18 Dinh et al. 2016 [V, abstract].

**From T3 and T3b.** T3-1 ADR 98/01 (F2021L01519), T3-3 ADR 98/02 (F2026L00284), T3-4 ADR 107/00 (F2026L00278), T3-6 ADR 33/01 (F2017L01554), all legislation.gov.au [V]; T3-7 BITRE Road Deaths Australia, December 2025 [V]; T3-9 Beck et al. 2019, doi:10.1016/j.aap.2019.03.007 [V, abstract]; T3-11 Transport for NSW speed zones [V]; T3-18, T3-19, T3-20, T3-21, T3-25, T3-28 [S] (Black Spot, Active Transport Fund, NSW camera signs, phone and seatbelt cameras, state licensing pages, pop-up lanes). T3b-1 National Road Safety Data Hub, hospitalised injuries, Wayback 20260214 [V]; T3b-2 and 2a AfMA 24 Sep 2026 and ACRS 23 Sep 2026 [S, secondary]; T3b-3 First Nations baseline [not found; no URL]; T3b-4 AIHW technical note [S].

**From T4.** V1 ACCC e-bike consultation paper, Oct 2026 [V]; V2 Kwan and Mapstone 2006 (Cochrane) [V]; V3 St Vincent's Hospital Sydney, Feb 2026 [V, hospital release]; V4 Monash Lens, Feb 2025 [V]; V5 Queensland Government e-bike rules [V]; V6, V7 Teoh 2011 and 2022 [V, abstracts, US]; V9 UNSW Newsroom, June 2026 [V, news summary]; V10 FCAI, Jan 2026 [V]; V13 ABS Population Projections via ABS Data API [V]; S1 Thompson et al. (Cochrane helmets); S2 Madsen et al. 2013; S4 Stepping On; S5 MUARC used-car ratings; S6 de Rome et al. 2011; S10 CHOP rear-facing re-analysis [all S].

**Other.** CtG: National Agreement on Closing the Gap (2020), Priority Reform One [S; named in the brief, not opened here].
