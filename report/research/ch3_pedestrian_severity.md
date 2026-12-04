# Chapter 3 — Volume vs severity (pedestrians): causes and countermeasures

Research office note, 2 Dec 2026. Evidence grades A–D and [V]/[S] marks follow `RESEARCH_PLAN.md` (V = source opened and the cited number read; S = search snippet or secondary report only, confirm before it goes on the website). "Own analysis" = the research office's cuts of `Datas/hospitalisation_injury_publication_sep2023.xlsx` (sheet `raw`, Cause of injury = "Traffic", `Count of cases`, `Died_cases`, `Bed days`, `Hospitalisations`) and `knime/BeyondTheRoadToll/data/ardd_fatalities.csv` (Australian Road Deaths Database, deaths 2011–19). These are preliminary and unreviewed.

## 0. Summary for the minister (≤150 words)

Pedestrians are about 1 in 14 hospital admissions but 1 in 4 in-hospital road deaths. Two separate things are going on. Being a pedestrian multiplies the chance of dying in hospital by 2–4 times at every age, and age multiplies it again: 61 in 1,000 admitted pedestrians aged 75+ died. The best-evidenced cause is impact speed: a pedestrian meets the full energy of a vehicle with no protection. Ninety per cent of pedestrians aged 75+ who died on roads with a known limit were killed on roads limited to 60 km/h or less, and only 6% on roads limited to 40 or below. Best-supported measures are lower speeds with physical calming (Toronto: major and fatal pedestrian injuries down 67%), crossing refuges and kerb extensions, and pedestrian-detecting braking (now mandated for new cars from August 2024). Three claims on the site's takeaway card need correction (see section 5).

## 1. The problem in our data

From `KEY_NUMBERS.md` rows 12–42 and `severity.csv` (BITRE, Traffic crashes):

| Measure | Pedestrians | All road users | Period |
|---|---|---|---|
| Share of admissions | 7.3% (24,633 of 335,454) | | 2011–19 |
| Share of in-hospital deaths | 26.4% (538 of 2,041) | | 2011–19 |
| Share of bed days / admissions | 13.1% / 6.5% | | 2016–21 |
| Died in hospital per 1,000 admitted, all ages | 21.8 | 6.1 | 2011–19 |
| Same, aged 75+ | 61.3 (205 of 3,344) | 28.1 | 2011–19 |
| Average stay of survivors, 75+ | 19.2 days | 11.1 | 2016–21 |
| Pedestrians 65+ | 23.2% of admissions, 51.7% of in-hospital deaths | | 2011–19 |

Caveats from the plan apply: in-hospital deaths exclude people who die at the scene or on the way; 2020–21 death recording is incomplete (the raw sheet shows 0 deaths in 2021); bed days are comparable only from 2016; rates are per person admitted, not per head of population or per trip; Vic (2012) and NSW (2017) series breaks exist.

Own analysis, additional cuts used below (raw sheet, 2011–19 unless stated):

- Pedestrian penalty by age (pedestrian died per 1,000 admitted ÷ all road users, `severity.csv`): 0–7: 2.4×; 8–16: 2.0×; 17–25: 3.4×; 26–39: 3.1×; 40–64: 3.8×; 65–74: 3.1×; 75+: 2.2×. The penalty is large at every age and is not specific to old age. Age then adds its own gradient (pedestrians 17.7 per 1,000 at 40–64, 30.8 at 65–74, 61.3 at 75+).
- Admissions of pedestrians were flat before the pandemic: 2,754 (2011) to 2,713 (2019), −1.5% (`Hospitalisations`). The 15% fall to 2021 (2,334) is almost all 2020 (2,103) and 2021, when all road users were back to 39,505 (−0.9% on 2019) but pedestrians were not. There is no visible step at 2017 (2,743 in 2016, 2,714 in 2017). Pedestrians aged 75+ were 355 (2011), 346 (2019), 278 (2021) while the 75+ population rose about 26% (`ch2_age_roaduser.csv`: 1.44m in 2011–13, 1.81m in 2019–21), so the per-person admission rate for older pedestrians fell.
- Died per 1,000 admitted, pedestrians 75+: 70.4 (2011–13), 55.0 (2014–16), 58.4 (2017–19). Pedestrians 40–64: 17.3, 22.9, 13.1. All ages: 24.1 (2011) to 18.1 (2019). Severity per admission did not rise in this decade.
- Sex, pedestrians 75+: men 83.1 per 1,000 (135 of 1,624), women 40.7 (70 of 1,720).

## 2. Possible causes

### C1 Impact speed and the physics of an unprotected body   (Type: real-world)   Evidence grade: A   Fit with our data: consistent

- Mechanism: kinetic energy rises with the square of speed, a pedestrian has no structure around them, and a faster vehicle both has less time to stop and hits harder. Fatality risk rises roughly 11% in odds for every extra km/h.
- Evidence for:
  - Meta-analysis of 20 studies: odds of a pedestrian fatality rise 11% per 1 km/h (OR 1.11, 95% CI 1.10–1.12); risk of death is 5% at 30 km/h, 10% at 37, 50% at 59, 75% at 69, 90% at 80 [R4, V, abstract]. The Commonwealth's own 2021 regulation impact statement for AEB quotes this curve [R7, V, section 1.3.2].
  - In-depth German study: risk at 50 km/h more than twice that at 40 and more than five times that at 30 [R1, V, abstract]. US data: death risk 10% at 24.1 mph (38.8 km/h), 25% at 32.5 mph (52.3 km/h), 50% at 40.6 mph (65.3 km/h) [R3, V, abstract]. Converted by own interpolation, Tefft implies about 5% at 30, 11% at 40 and 22% at 50 km/h (US data, 1994–98, standardised to 2007–09 US vehicles).
  - Australian police-reported crashes from two jurisdictions: at a 1-in-100 fatal-crash threshold the "safe" limit was 40 km/h for pedestrian crashes, versus 50 for head-on and 60 for fixed-object crashes [R6, V]. This is the only Australian rate-by-limit pedestrian result found, from CASR Adelaide.
  - Adelaide in-depth study of 176 fatal pedestrian crashes: modelled reductions in fatal pedestrian crashes of 13% if all drivers obeyed the limit, up to 48% if all drove 10 km/h slower [R5, V, abstract].
  - Own analysis (ARDD, pedestrian deaths 2011–19, where the speed limit is recorded, n = 1,488): 68% (1,013) occurred where the limit was 60 km/h or less; 33% at 50 or less; 5% at 40 or less. For pedestrians aged 75+ (n = 369): 90% at 60 or less, 44% at 50 or less, 6% at 40 or less.
- Evidence against / limits: the posted limit is not the impact speed; drivers often brake before impact (and some exceed the limit). Older "steep" curves overstated risk because they over-sampled fatal cases [R2, V]. Almost all deaths happen on 50 and 60 km/h streets simply because that is where most pedestrians are; this does not prove lower limits are the only fix. The mix of 60 km/h arterials and 50 km/h local streets is itself informative (60 km/h zones were the single most common limit).
- Testable in BITRE data?: only indirectly. BITRE has no speed field. Counterparty and remoteness are weak proxies (pedestrian died per 1,000 admitted: Major Cities 21.8, Regional 19.6, Remote 11.2 on small numbers). The ARDD cut above is the real test and supports a speed link.

### C2 Older-age physiology and frailty   (Type: real-world)   Evidence grade: A for the association, C for specific mechanisms   Fit with our data: consistent

- Mechanism: for the same impact, older bodies have lower injury tolerance (bone density, thoracic wall, brain vulnerability), more comorbidity and medication, slower recovery, and complications in hospital. These raise both death and length of stay.
- Evidence for:
  - US data: a 70-year-old struck at a given speed has about the same death risk as a 30-year-old struck 11.8 mph (about 19 km/h) faster [R3, V, abstract].
  - Systematic review and meta-analysis of 12 studies of major trauma in older people: frailty was associated with in-hospital mortality (OR 1.12, 95% CI 1.05–1.19), length of stay (OR 2.04, 1.51–2.56), fewer discharges home (OR 0.58) and more complications (OR 1.17); frailty predicted outcome more consistently than age or injury severity in six studies [R26, V, abstract].
  - European crash data: elderly pedestrians and cyclists (60+) tended to sustain more severe injuries in some datasets [R32, V, abstract].
  - Own analysis: stays and death rates rise steeply with age for pedestrians (stay 4.2 days at 0–7, 11.9 at 40–64, 15.6 at 65–74, 19.2 at 75+; `severity.csv`). Older men died at twice the rate of older women (83 vs 41 per 1,000), which fits frailty and comorbidity differences but also different crash circumstances; not separable here.
- Evidence against / limits: the age effect alone cannot explain the pedestrian excess, because the pedestrian penalty (2–4×) exists at 8–16 and 17–25 years too. Specific mechanisms (osteoporosis, anticoagulants) were not tested in a pedestrian-specific source in this search; treat them as plausible (D). The Alqarni review's effect sizes are modest and from mixed trauma, not pedestrians only.
- Testable in BITRE data?: yes, partly (done). If frailty were the main driver, the ratio of older to younger pedestrians' death rates should be much larger than for car occupants; it is not (pedestrian 75+ ÷ 40–64 is 3.5×; all road users 75+ ÷ 40–64 is 6.1×). That suggests age adds risk for everyone and the pedestrian penalty is mostly something else (C1, C3). Cause of the 2.2× penalty at 75+ being smaller than at 40–64 (3.8×) is a ceiling effect: older car occupants are also frail.

### C3 Vehicle fleet change: SUVs, utes and taller, blunter front ends   (Type: real-world)   Evidence grade: B for the per-crash effect, D for explaining our 2011–21 trend   Fit with our data: untested/partial

- Mechanism: a high, flat or vertical bonnet strikes the torso rather than the legs, pushing the person forward and down, and raises head and chest injury.
- Evidence for:
  - Systematic review and meta-analysis (24 real-world studies): odds of death when hit by an SUV or light truck rather than a car were 1.44 higher for adults/all ages (95% CI 1.33–1.56) and 1.82 for children; odds of being killed or seriously injured were 1.24 [R11, V, abstract].
  - IIHS study of 17,897 US crashes: pickups, SUVs and vans with a leading-edge hood height above 40 inches were about 45% more likely to cause pedestrian death than low (30 inches or less), sloped vehicles; blunt-front medium-height vehicles 26% more likely [R12, V]. Another US hospital-linked study found SUVs struck 14.7% of pedestrians and cyclists but were involved in 25.4% of fatalities [R13, V, abstract].
  - Australian fleet: SUVs rose from 23.6% of new vehicle sales in 2011 to 51.0% in 2021; passenger cars fell from 55.7% to 21.4%; light commercials 18.0% to 23.7% [R14, V; secondary source reporting industry sales figures].
- Evidence against / limits: all the severity studies are US or European; the Australian SUV mix and speeds differ. The new-sales share is not the in-use fleet, which turns over slowly. Our own series shows no rise in in-hospital deaths per admitted pedestrian between 2011 and 2019 (24.1 to 18.1 per 1,000), while SUV sales share was doubling; the effect, if present, is not visible in these data (small yearly death counts, 50–70).
- Testable in BITRE data?: weakly. BITRE counterparty merges "car, pick-up truck or van". A fall or rise in died per 1,000 admitted for car-counterparty pedestrian crashes by year with confidence intervals is the only check, and it would be confounded by AEB, speed and admission practice. A vehicle-type linkage (police crash plus hospital data) is needed.

### C4 Crash setting: roads, crossing design, light, and time to cross   (Type: real-world)   Evidence grade: C (setting), D (crossing time as cause of older deaths)   Fit with our data: partial

- Mechanism: wide, high-speed arterial roads with long crossing distances and few refuges expose slower walkers for longer; night reduces visibility; slow walkers may be caught mid-crossing when signals change.
- Evidence for:
  - Own analysis (ARDD, 2011–19): of pedestrian deaths with a recorded road type (n = 762 of 1,505, over half are missing), 207 were on local roads, 210 on arterials, 147 on highways, 97 on collectors and 92 on sub-arterials. Among 75+ (n = 197 with road type): local 70, arterial 57, collector 27, highway 24, sub-arterial 17. Older pedestrians are killed on local streets as often as on arterials.
  - Own analysis: 47% of all pedestrian deaths were at night but only 18% (69 of 377) of those aged 75+, against 60% (254 of 423) at 40–64. So night visibility matters for working-age pedestrians but is a minor factor for older ones. The ARDD "Night" classification was not checked.
  - A Sydney autopsy series of 52 older pedestrians killed: the extent of Alzheimer-type brain pathology tended to be higher in people hit in low-complexity situations or by reversing vehicles; reported only as trends (p<0.2) [R33, V, abstract].
  - Signal design: WA Main Roads (Jan 2026) uses 1.2 m/s as the standard design speed, described as the 15th percentile of pedestrian walking speeds, and permits 1.0 m/s (5th percentile) where more than 15% of users are children, elderly or mobility impaired, or within 250 m of a school, aged-care facility or hospital [R22, V]. A Melbourne field study cited in a search result found a 15th percentile crossing speed of 1.25 m/s [R23, S].
- Evidence against / limits: no Australian study found linking measured crossing time to older pedestrian deaths; this stays a hypothesis. ARDD tells us where deaths occurred, not where people walk (no exposure). Reversing and driveway crashes (mostly children) are likely excluded by the "Traffic" definition and are not relevant to the 75+ pattern.
- Testable in BITRE data?: no (no road type, time or crash location; remoteness is residence). ARDD can add road type, light and limit for deaths, not for survivors. State workbooks cannot cross-tabulate.

### C5 Counterparty: heavy vehicles, buses and trains   (Type: real-world)   Evidence grade: C   Fit with our data: consistent, but a minority of cases

- Mechanism: greater mass, higher and flatter front, blind spots in front and at the side, and longer stopping distance.
- Evidence for:
  - `severity.csv` (2011–19): pedestrians hit by a heavy vehicle or bus died at 52.7 per 1,000 admitted (57 of 1,081) against 20.5 for cars (442 of 21,583). Trains: 125 per 1,000 but on 14 deaths.
  - Own analysis, pedestrians 75+: heavy vehicle or bus 147.5 per 1,000 (18 of 122); car, pick-up or van 59.2 (176 of 2,972); survivors' stay 2016–21 was 26.9 days after a heavy vehicle (60 survivors) against 19.3 after a car (1,660). Cars account for 86% of older pedestrian in-hospital deaths and 89% of admissions.
  - Own analysis (ARDD 2011–19): bus, rigid or articulated truck involvement in 16% (244 of 1,505) of pedestrian deaths and 13% (50 of 377) of those aged 75+.
- Evidence against / limits: counts are small; heavy vehicles and trains together account for about 13% of pedestrian in-hospital deaths (71 of 538) from 4.8% of admissions. Cars cause the overwhelming bulk. TfL reports falls in London fatal collisions where direct vision was a contributing factor (12 in 2018, 6 in 2021, 3 in 2023 provisional), but this is agency reporting, not an independent evaluation [R30, S]. The research office found no Australian direct-vision evaluation.
- Testable in BITRE data?: yes (done above). A confirming result would be heavy-vehicle severity gaps persisting after stratifying by age; the 75+ cut shows they do.

### C6 Behavioural and individual factors (alcohol, cognition, hearing/vision)   (Type: real-world)   Evidence grade: C for alcohol (working-age men), D for the rest   Fit with our data: weak for older pedestrians

- Evidence for: BITRE monograph on male pedestrian fatalities 1998–2002 reported about 70% of killed males over the BAC that would bar them from driving [R31, S, snippet]; mostly working-age men. A Sydney series links dementia pathology to some crash situations (C4) [R33, V].
- Evidence against / limits: nothing found tying alcohol to the older pedestrian pattern; the older male excess may reflect other things. No Australian evidence located on hearing or vision impairment, footpath quality or medication in older pedestrian crashes. Treat these as unsupported until a source is opened. Equity: framing these as "pedestrian fault" is not supported and the Safe System starting point is that people make errors.
- Testable in BITRE data?: no. ARDD has no BAC or impairment fields.

### C7 Measurement: what in-hospital death counts, and the 15% fall   (Type: measurement)   Evidence grade: C   Fit with our data: consistent (own analysis)

- Mechanism: BITRE counts people who reach hospital and died during the stay. Most road deaths happen elsewhere. Pedestrians who die might be more likely to survive transport and die in hospital than car occupants, which would inflate their share of in-hospital deaths relative to their share of all road deaths.
- Evidence (own analysis, ARDD vs BITRE, both 2011–19; definitions differ: ARDD is deaths within 30 days wherever they occur):
  - Pedestrians were 13.7% (1,505 of 10,957) of all road deaths but 26.4% of in-hospital deaths. A fair "1 in 7 road deaths, 1 in 4 hospital deaths".
  - In-hospital deaths as a share of ARDD deaths: pedestrians 36% (538 of 1,505), all road users 19% (2,041 of 10,957). Aged 75+: pedestrians 54% (205 of 377), all road users 43% (596 of 1,379). Aged 40–64: pedestrians 26%, all road users 15%.
  - The Commonwealth RIS gives 13% of road fatalities as pedestrians, 75.8% involving a light vehicle, and an average 175 pedestrian deaths a year in 2017–19, and notes pedestrians travel few kilometres relative to other groups [R7, V]. Per kilometre walked, risk is much higher than the headline.
- The 15% fall is mainly pandemic-year (see section 1). Pre-2020 admissions were flat and per-person older-pedestrian admissions fell, not the same as "safer". There is no exposure data on walking.
- Limits: comparison across ARDD and BITRE is approximate (different definitions, coding and transfer rules). "Pedestrian" excludes people injured off-road (driveways, car parks), which are not "Traffic".
- Testable in BITRE data?: yes (done). A sensitivity check: restrict to Major Cities, where ambulance times are shortest, and compare.

## 3. Ranking of causes

| Cause | Grade | Likely share of the problem | Why |
|---|---|---|---|
| C1 Impact speed | A | Major | Meta-analysis; Commonwealth RIS adopts it; 90% of 75+ pedestrian deaths on roads limited to 60 or below |
| C2 Age and frailty | A (association) | Major for the age gradient, not the pedestrian penalty | Frailty meta-analysis; penalty exists at every age |
| C3 SUV/ute front ends | B per crash, D for trend | Contributing, unclear | Meta-analysis odds 1.44; no visible rise in severity 2011–19 in our data |
| C5 Heavy vehicles, trains | C | Minor-contributing (about 13% of deaths) | Rates 2.6× car, but few cases |
| C4 Setting, crossing time, light | C/D | Contributing, unclear | Local roads as important as arterials; night minor for 75+; crossing time unproven |
| C7 Measurement | C | Contributing to the "1 in 4" headline | Pedestrians are 1 in 7 road deaths; higher fraction die in hospital |
| C6 Alcohol, cognition, senses | C/D | Minor for 75+, unclear | Working-age evidence only |

## 4. Countermeasures

### S1 Lower urban speeds (30–40 km/h) where people walk, with physical calming   Evidence grade: B

- What and who: state road agencies and councils set limits; states legislate defaults. Target shopping strips, school and aged-care frontages, hospital precincts, residential streets. Pair with raised crossings, narrowing and enforcement.
- Effect: Toronto, 40 to 30 km/h on local roads, quasi-experimental with comparators: pedestrian collisions −28% (IRR 0.72, 95% CI 0.58–0.89), major and fatal injuries −67% (IRR 0.33, CI 0.13–0.85), against a non-significant −31% on comparators [R15, V]. Bristol city-wide 20 mph (stepped-wedge, 2008–16): fatal injuries −63% (CI −2% to −86%, wide) [R16, V]. Edinburgh: 10% greater casualty reduction on streets moved to 20 mph than those staying at 30 (95% CI −19% to 0%); a similar fall in control zones, so the effect is modest [R17, V]. Belfast: no significant collision difference vs control; casualties −22% at year 3 (p = 0.06) [R18, V]. London 20 mph zones (observational, 1987–2006): casualties −42% in the least deprived and −38% in the most deprived quintile, largest numbers saved in deprived areas [R27, V]. Wales default 20 mph (Sept 2023): collisions on 20/30 mph roads −22.5% (Q2 2023–Q4 2024) vs −0.2% on other roads, early and uncontrolled; the Welsh Government's final evaluation is due in 2029 [R20, V]. Spain's 2021 30 km/h limit: DGT reports a 14% fall in urban crashes in the first eight months; no independent evaluation found [R21, S].
- Australian applicability and examples: Yarra's 12-month 30 km/h trial (control area at 40) cut speeds only slightly: the share of vehicles over 40 km/h fell 11% and over 50 km/h 25% relative to control, no significant change at 30; MUARC estimated about a 4% fall in pedestrian injury risk and public support rose 17% [R19, V]. Limit signs alone move speeds little; physical calming and enforcement matter. Federal RIS and Austroads treat 30 km/h as the point above which fatality risk climbs sharply [R7, V; R24, V via NZTA].
- Cost, time, equity, risks: low for signs, moderate for calming; months to a few years. Benefits fall most on older and lower-income neighbourhoods where pedestrian counts are high. Risks: compliance, bus and emergency vehicle access, public acceptance.
- Addresses: C1, C2, C3, C5.
- Website line: "Slower streets where people walk save lives: Toronto's 30 km/h limits cut major and fatal pedestrian injuries by two-thirds."

### S2 Safer crossings: refuges, kerb extensions, raised platforms, signalised crossings   Evidence grade: B/C

- What and who: councils on local roads, state agencies on arterials; fund through Black Spot and state programs.
- Effect: Austroads' pedestrian facility tool crash reduction factors (as reproduced by NZTA): raised platform 20%, kerb extension 35%, refuge 15% with parking or 45% without, kerb extension plus refuge 45%, signals 45%, grade separation 85%; combined factors are not additive [R24, V]. FHWA reports about 46% fewer pedestrian crashes with raised medians or refuges at marked crossings [R25, S, snippet]. Austroads' framing: a Safe System crossing either separates people from vehicles or keeps impact speed at or below 30 km/h [R24, V].
- Applicability: Austroads tool is Australasian. Original studies behind each factor were not opened. An Austroads review of pedestrian planning guidance was published in January 2026 [R34, V, abstract only; full text not read].
- Cost, time, equity: moderate; 1–3 years; target busy local shopping streets and around aged care, where our data say older people are hurt.
- Addresses: C1, C4.
- Website line: "Refuges, kerb extensions and raised crossings cut pedestrian crashes by roughly a fifth to a half, depending on design."

### S3 Crossing time for slower walkers; leading pedestrian intervals   Evidence grade: D (older-specific), C (LPI)

- What and who: state signal authorities. Apply WA's rule (1.0 m/s near aged care, hospitals, schools and where over 15% of users are older, children or mobility impaired) and extend elsewhere [R22, V]. LPI gives pedestrians a head start before turning traffic.
- Effect: FHWA reports about 13% fewer pedestrian-vehicle crashes at intersections with LPIs (Goughnour et al.; report FHWA-HRT-18-044) [R25, S]. I did not find any study of crossing-time changes and older pedestrian injury.
- Cost, time: low; weeks. Trade-off: slightly longer vehicle delay. A trial with before-and-after pedestrian speed measurements would build the local evidence.
- Addresses: C4.
- Website line: "Longer green-walk times near aged-care homes and hospitals are cheap and already permitted in WA; their effect on injuries is untested."

### S4 Pedestrian-detecting autonomous emergency braking   Evidence grade: B

- What and who: Commonwealth vehicle standards; ANCAP incentives; fleet purchasing by governments.
- Effect: in US police-reported crashes AEB with pedestrian detection was associated with 25–27% fewer pedestrian crashes and 29–30% fewer pedestrian injury crashes; no evidence of effect in dark conditions without street lighting, at speed limits of 50 mph (80 km/h) or higher, or when the vehicle was turning [R10, V, abstract]. Commonwealth RIS: mandatory AEB (rear-end and pedestrian) modelled over 35 years at 582 lives saved and 20,524 serious injuries avoided, benefit-cost ratio 1.7 (likely) to 2.1 (best); research it commissioned found AEB reduced injury risk for pedestrians, "mitigating elderly pedestrian fatalities" [R7, V].
- Australian applicability: ADR 98/00 (car-to-car) from 1 March 2023 for new models and 1 March 2025 for all vehicles; ADR 98/01 adds pedestrian detection from 1 August 2024 for new models and 1 August 2026 for all vehicles [R8, R9, V]. Cyclist detection (proposed ADR 98/02) was at consultation stage in the sources found [S, not opened]. The remaining policy issue is fleet turnover (new vehicles only), darkness and turning performance, and light vehicles already on the road.
- Cost, time, equity: borne by buyers; benefits arrive over 10–20 years of fleet turnover; older, cheaper cars will lack it, which is a poorer-household equity gap.
- Addresses: C1 (lowers impact speed), C3.
- Website line: "From August 2026 every new car sold in Australia must brake for pedestrians; the gain builds slowly as old cars leave the road."

### S5 Safer vehicle fronts (lower, more sloped bonnets; pedestrian ratings)   Evidence grade: B (association), D (intervention effect)

- What and who: Commonwealth standards and ANCAP; manufacturers. Effect: IIHS found sloped fronts reduced risk for mid-height vehicles but not for the tallest, so height limits matter [R12, V]; Robinson et al. estimate 44% higher odds of death with SUVs/light trucks [R11, V]. I did not verify any current Australian pedestrian-protection design rule or ANCAP weighting, so "safer SUV front-end standards" on the site cannot yet be assessed. Time: 10+ years. Addresses: C3.
- Website line: "Taller, blunter vehicle fronts are linked to higher pedestrian death risk; design standards could limit it."

### S6 Heavy-vehicle direct vision and safety permits   Evidence grade: D

- What and who: Commonwealth/states (vehicle standards and operator permits); councils (fleets). Effect: London's Direct Vision Standard reported fatal collisions with vision as a factor halving 2018–21 and halving again by 2023, on small numbers and with agency data [R30, S]. Applicability to Australia unknown. Addresses: C5. A minority of cases, so lower priority for this chapter.

### S7 Geriatric trauma care and rehabilitation pathways   Evidence grade: D

- What and who: state health systems and trauma networks. Frailty screening and geriatric co-management are widely recommended because frailty predicts stay and death [R26, V]. I found no study that quantifies a change in older pedestrians' death or stay from such care; one 2026 US propensity-matched report found mixed results [S, from search; not opened]. For a stay of 19 days against 11, this is a hypothesis worth a funded pilot with evaluation, not a proven fix. Addresses: C2.
- Website line: "Specialist care for frail trauma patients may shorten stays and save lives; Australian evidence is still thin."

### Not researched

Level-crossing safety (only 14 pedestrian in-hospital deaths from train collisions in 9 years), reduced-speed enforcement and speed cameras, lighting upgrades, and driveway and reversing crashes (mostly children and probably excluded from "Traffic").

## 5. Fact-check of the current site takeaway card

| Claim | Verdict | Source and corrected figure |
|---|---|---|
| "Pedestrian fatality risk stays around 5–10% at 30 km/h" | Verified (lower end) | 5% at 30 km/h [R4, V]; UNSW researcher quoted about 6% [R28, V]. 10% is reached near 37 km/h. |
| "Climbs to 13–40% at 40 km/h" | Needs correction | Meta-analysis interpolates to about 13% at 40 km/h (own interpolation from R4's points: 5% at 30, 50% at 59); Tefft implies about 11% (own extrapolation, US). No modern source supports 40%. Use "about 10–15%". |
| "and exceeds 80% at 50 km/h" | Needs correction | Modern estimate is about 30% (R4 interpolation: 29%; UNSW quotes about 33% [R28, V]; Tefft about 22%). The >80% figure belongs to older severity-biased curves [R2, V], and still appears on a council page [R29, V] and in Spanish government messaging [R21, S]. Use "about 1 in 4 to 1 in 3". |
| Attribution to "Austroads; MUARC" | Unsupported | I could not open any Austroads or MUARC document giving this triple (Austroads sites blocked). The modern curve is Hussain et al. (UNSW, Monash-affiliated co-authors, AAP 2019) [R4, V]; the Commonwealth RIS uses it [R7, V]. The Australian rate-by-limit study is CASR Adelaide [R6, V], not MUARC. Cite R4 and R7. |
| "Older pedestrians even more vulnerable" | Verified | Tefft: a 70-year-old at a given speed has the death risk of a 30-year-old at 11.8 mph (about 19 km/h) faster [R3, V]. Our data: 61 per 1,000 at 75+ vs 17.7 at 40–64 [severity.csv]. |
| "High, blunt-front SUVs strike above the centre of gravity" | Needs correction (wording) | Direction supported (SUV/light truck death odds 1.44 [R11, V]; hood above 40 inches about 45% higher fatality risk [R12, V]). The IIHS page I opened does not mention "centre of gravity"; the mechanism reported in a news summary is that the vehicle strikes the torso and pushes the person forward and down [S]. Evidence is US/European. Say "taller, blunter fronts are linked to higher death risk" and drop "centre of gravity". |
| "Lowering default limits to 30 km/h ... is the single fastest severity lever" | Unsupported (as stated) | No comparison of levers was found. Limit cuts work best with calming (Toronto −67% major/fatal [R15]); signs alone changed speeds little in Yarra [R19]. Edinburgh and Belfast effects were modest [R17, R18]. |
| "Signal timings toward 1.0 m/s walking speeds (from the 1.2 m/s standard)" | Verified in part | WA Main Roads Jan 2026: 1.2 m/s standard; 1.0 m/s allowed where over 15% of users are children, elderly or mobility impaired, or within 250 m of an aged-care facility, hospital or school [R22, V]. It is a conditional allowance, not a general standard. A search result says Austroads' 2016 guide uses 1.2 m/s, but I could not open Austroads to confirm [R23, S]. Reword: "near aged care, hospitals and shops." |
| "Pedestrian AEB linked to 20–27% fewer pedestrian crashes" | Needs correction | 25–27% [R10, V]. |
| "~29–30% fewer injury crashes" | Verified | 29–30% pedestrian injury crashes [R10, V]. |
| "mainly below 40 km/h" | Unsupported | R10 reports no evidence of effect at limits of 50 mph (80 km/h) or higher, in the dark without lighting, or when turning; it does not give a 40 km/h boundary. |
| "Accelerating pedestrian-detecting AEB" / "Accelerate vehicle safety rules for pedestrian- and cyclist-detecting AEB" (Pillar 02) | Needs correction | Pedestrian detection is already mandated: ADR 98/01 from 1 Aug 2024 (new models), 1 Aug 2026 (all) [R9, V]. Cyclist detection was only proposed in the sources found. The live issues are fleet turnover and performance in darkness and high speed. |
| "At 50 km/h a crash that leaves a driver unharmed is routinely fatal for an older pedestrian or cyclist" (Pillar 03) | Needs correction | Average death risk at 50 km/h is about 20–30% for all ages; older people are higher but no source gives "routinely". Our data: 6.1% of admitted 75+ pedestrians died in hospital (61 per 1,000), plus those who die at the scene. Suggest: "can be fatal". Cyclists not checked here (see Chapter 2). |
| "Extend pedestrian crossing phases ... add refuge islands" (Pillar 01) | Verified (refuges); untested (phases) | Refuge CRFs 15–45% [R24, V]; crossing-time effect on injuries not found. |
| Chapter 3 board: 7.3%, 26.4%, 13.1% vs 6.5%, 61 vs 28, 19 vs 11 days | Verified | `KEY_NUMBERS.md` rows 12–36, own recomputation from raw sheet matches (24,633 cases and 538 deaths for pedestrians 2011–19). |
| Board: "1 in 4 of those who die in hospital" | Verified, add context | 26.4% in hospital; pedestrians are 13.7% of all road deaths (own analysis, ARDD). |

## 6. Open questions and data checks to run

1. Re-run, for the data-checks file: pedestrian died per 1,000 admitted by age and counterparty (2011–19) with Wilson intervals; heavy vehicle vs car gap at 75+ was 147.5 vs 59.2 on 18 and 176 deaths.
2. Pedestrian stay by age and counterparty 2016–21 (done for 75+ only: car 19.3, heavy 26.9, 2/3-wheel 39.4 days).
3. Test whether the pedestrian penalty (2–4×) holds in Major Cities only, to remove ambulance-time and selection effects.
4. Check whether older-pedestrian admissions per person (not per 1,000 admitted) are falling in all states, using the state workbook (6-monthly, no cross-tabs), and look for NSW (2017) and Vic (2012) breaks in the pedestrian series.
5. ARDD deeper: pedestrian deaths by age, limit, road type, light, state and year; confirm the ARDD "Night" definition; compare ARDD with BITRE death counts by age (36% of ARDD pedestrian deaths appear as in-hospital deaths; 54% at 75+).
6. Check what share of 75+ pedestrian deaths in ARDD happened at an intersection or crossing (field not in the file we have; needs the ARDD "Crash Type"/location fields).
7. Cases still to source: the Austroads guide's actual walking-speed text (AGTM Part 9; the Austroads site blocked access); the Austroads/MUARC claim of the 5–10%, 13–40%, >80% figures; Australian pedestrian-protection design rules; the cyclist AEB decision (ADR 98/02); any Australian evaluation of geriatric trauma co-management; Australian evidence on alcohol and cognition in older pedestrian deaths.
8. Whether "Traffic" excludes driveway, footpath and car-park pedestrian injuries (affects children, and the 0–7 age group) needs confirming against the BITRE definitions.

## 7. References

[V] = opened and cited claim read; [S] = snippet/secondary only.

- R1 Rosén E, Sander U. Pedestrian fatality risk as a function of car impact speed. Accid Anal Prev 2009;41(3):536–42. doi:10.1016/j.aap.2009.02.002 [V, abstract via Europe PMC]. "Fatality risk at 50 km/h more than twice 40 km/h and more than five times 30 km/h."
- R2 Rosén E, Stigson H, Sander U. Literature review of pedestrian fatality risk as a function of car impact speed. Accid Anal Prev 2011. doi:10.1016/j.aap.2010.04.003 [V, abstract]. Pre-2000 studies overestimated risk through sample bias.
- R3 Tefft BC. Impact speed and a pedestrian's risk of severe injury or death. Accid Anal Prev 2013. doi:10.1016/j.aap.2012.07.022 [V, abstract]. US data.
- R4 Hussain Q, Feng H, Grzebieta R, Brijs T, Olivier J. The relationship between impact speed and the probability of pedestrian fatality... systematic review and meta-analysis. Accid Anal Prev 2019. doi:10.1016/j.aap.2019.05.033 [V, abstract].
- R5 Anderson RW, McLean AJ, Farmer MJ, Lee BH, Brooks CG. Vehicle travel speeds and the incidence of fatal pedestrian crashes. Accid Anal Prev 1997. doi:10.1016/s0001-4575(97)00036-5 [V, abstract]. Adelaide, 176 crashes 1983–91.
- R6 Doecke SD, Kloeden CN, Dutschke JK, Baldock MRJ. Safe speed limits for a safe system. Traffic Inj Prev 2018. doi:10.1080/15389588.2017.1422601 [V, abstract].
- R7 Department of Infrastructure, Transport, Regional Development and Communications. Reducing Trauma from Light Vehicles: Autonomous Emergency Braking, Final Regulation Impact Statement (INFRA/VSS01/2021, July 2021), Tables 1–3, sections 1.3.2. https://legislation.gov.au/F2021L01518/asmade/2021-11-05/supportingmaterial1/original/pdf [V].
- R8 Vehicle Standard (ADR 98/00 – Advanced Emergency Braking...) 2021, cl. 3.1. https://legislation.gov.au/F2021L01518/asmade/2021-11-05/text/original/pdf [V].
- R9 Vehicle Standard (ADR 98/01 – Advanced Emergency Braking...) 2021, cl. 2.1, 3.1. https://legislation.gov.au/F2021L01519/asmade/2021-11-05/text/original/pdf [V].
- R10 Cicchino JB. Effects of automatic emergency braking systems on pedestrian crash risk. Accid Anal Prev 2022. doi:10.1016/j.aap.2022.106686 [V, abstract]. US.
- R11 Robinson E, Edwards P, Laverty A, Goodman A. Do SUVs and LTVs cause more severe injuries to pedestrians and cyclists than passenger cars? Inj Prev 2026. doi:10.1136/ip-2024-045613 [V, abstract].
- R12 IIHS. Vehicles with higher, more vertical front ends pose greater risk to pedestrians, 14 Nov 2023. https://www.iihs.org/news/detail/vehicles-with-higher-more-vertical-front-ends-pose-greater-risk-to-pedestrians [V]. US.
- R13 Edwards M, Leonard D. Effects of large vehicles on pedestrian and pedalcyclist injury severity. J Safety Res 2022. doi:10.1016/j.jsr.2022.06.005 [V, abstract]. US.
- R14 CarExpert. How the car market has changed 2011–2021. https://carexpert.com.au/car-news/how-the-car-market-has-changed-2011-2021 [V, secondary; industry sales data].
- R15 Fridman L et al. Effect of reducing the posted speed limit to 30 km per hour on pedestrian motor vehicle collisions in Toronto. BMC Public Health 2020. doi:10.1186/s12889-019-8139-5 [V, abstract].
- R16 Bornioli A et al. Effects of city-wide 20 mph speed limits on road injuries in Bristol. Inj Prev 2020. doi:10.1136/injuryprev-2019-043305 [V, abstract].
- R17 Kokka KK et al. Effect of 20 mph speed limits on traffic injuries in Edinburgh. J Epidemiol Community Health 2024. doi:10.1136/jech-2023-221612 [V, partial abstract].
- R18 Hunter RF et al. 20 mph speed limit in Belfast, 3-year follow-up. J Epidemiol Community Health 2022. doi:10.1136/jech-2022-219729 [V, abstract].
- R19 Lawrence B, Fildes B, Thompson L, Cook J, Newstead S. Evaluation of the 30 km/h speed limit trial in the City of Yarra. Traffic Inj Prev 2020;21(S1):S96–101. https://research.monash.edu/en/publications/evaluation-of-the-30kmh-speed-limit-trial-in-the-city-of-yarra-me/ [V].
- R20 Senedd Research. What impact has 20mph had on road safety in Wales? https://research.senedd.wales/research-articles/what-impact-has-20mph-had-on-road-safety-in-wales/ [V].
- R21 DGT / FEMP first-year 30 km/h results, reported via motor.es. https://www.motor.es/noticias/la-dgt-asegura-que-limitar-a-30-kmh-en-zona-urbana-ha-bajado-la-siniestralidad-un-14-202286927.html [S].
- R22 Main Roads Western Australia. Guidelines for Pedestrian Crossing Facilities at Traffic Control Signals, Jan 2026, section 6.1.2. https://www.mainroads.wa.gov.au/globalassets/technical-commercial/technical-library/road-and-traffic-engineering/traffic-management/traffic-signals/guidelines-for-pedestrian-crossing-facilities-at-traffic-signals-v2.pdf [V].
- R23 Study of Melbourne crossing speeds (author cited as Truong), TRID 1589071, https://trid.trb.org/View/1589071 [S, search snippet; page not opened].
- R24 NZTA, Pedestrian network guidance: Safe System and safety benefits (reproduces Austroads AP-R625-20 crash reduction factors; cites Austroads AP-R611-20). https://nzta.govt.nz/walking-cycling-and-public-transport/walking/walking-standards-and-guidelines/pedestrian-network-guidance/design/crossings/introduction/safe-system-and-safety-benefits/ [V via web archive copy].
- R25 FHWA Proven Safety Countermeasures (medians and refuge islands, 46%) and Goughnour et al., FHWA-HRT-18-044/18-060 (LPI, 13%). https://www.fhwa.dot.gov/publications/research/safety/18060/index.cfm [S; page opened but percentage not read there].
- R26 Alqarni AG, Gladman JRF, Obasi AA, Ollivere B. Does frailty status predict outcome in major trauma in older people? Age Ageing 2023. doi:10.1093/ageing/afad073 [V, abstract].
- R27 Steinbach R et al. The impact of 20 mph traffic speed zones on inequalities in road casualties in London. J Epidemiol Community Health 2011. doi:10.1136/jech.2010.112193 [V, abstract].
- R28 UNSW Newsroom, Car crash deaths: speed limit in busy pedestrian areas too high, Feb 2019. https://www.unsw.edu.au/newsroom/news/2019/02/car-crash-deaths--speed-limit-in-busy-pedestrian-areas-too-high [V; news release, quotes researchers].
- R29 Orange City Council (NSW), How does speed affect chances of survival? https://yoursay.orange.nsw.gov.au/future-city-making-the-cbd-more-walkable/news_feed/how-does-speed-affect-chances-of-survival [V; shows the older figures still in circulation, source not named].
- R30 Transport for London, Direct Vision Standard strengthened, Oct 2024. https://tfl.gov.uk/info-for/media/press-releases/2024/october/world-leading-direct-vision-standard-for-hgvs-strengthened-in-the-capital-helping-to-reduce-road-danger-and-save-lives [S; page blocked, figures from a search summary]. Agency press release, not an independent evaluation.
- R31 BITRE (formerly ATSB/FORS) Monograph 14, Male pedestrian fatalities. https://www.infrastructure.gov.au/department/media/publications/monograph-14-male-pedestrian-fatalities [S, snippet].
- R32 Leo C et al. Differences in age and sex in pedestrian and cyclist accidents. Front Bioeng Biotechnol 2021. doi:10.3389/fbioe.2021.677952 [V, abstract]. Austria, Netherlands, Sweden.
- R33 Gorrie CA, Brown J, Waite PM. Crash characteristics of older pedestrian fatalities: dementia pathology may be related to "at risk" traffic situations. Accid Anal Prev 2008. doi:10.1016/j.aap.2007.10.006 [V, abstract]. Sydney, 52 cases.
- R34 Austroads. Strategic Review of Pedestrian Planning Guidance, AP-R749-26, 16 Jan 2026 (abstract only). https://austroads.gov.au/publications/network/ap-r749-26 [V, overview page via web archive].
