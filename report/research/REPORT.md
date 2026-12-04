
# Beyond the Road Toll: causes of, and evidence-based responses to, hospitalised road-crash injury in Australia, 2011–2021

**Team Shu**, COS30045 Data Visualisation, Swinburne University of Technology

**2 December 2026**

---

## Abstract

**Background.** Road deaths in Australia fell 11.5% between 2011 and 2021, but hospital admissions after road crashes rose 16.1%, to 39,505 a year. We asked why five patterns in the national hospitalisation data arise, and which responses have credible evidence behind them.

**Methods.** We used BITRE hospitalised injury data (national, state and First Nations workbooks, September 2023), ABS population estimates and the Australian Road Deaths Database. The processing workflow (KNIME, 112 nodes) was reproduced independently in pandas and matched on every output. Statistical checks included direct age standardisation, shift-share decomposition, state per-person rates, difference-in-differences against other hospital activity, Wilson intervals, and bounds for First Nations identification and denominators. A structured evidence review checked each cited claim against its source and graded it A to D.

**Results.** Population growth accounts for 93% of the rise in admissions; ageing lowered expected admissions, and deaths avoided could account for about 1%. Cyclists and motorcyclists supplied 75% of the rise. Per-person admissions of cyclists aged 65 and over rose about 84%, with an unchanged mix of crash types. Pedestrians died in hospital 2.3 to 4.7 times as often as other road users, depending on age (5.4 times in Major Cities). In April 2020, 70–92% of the fall in crash admissions was matched by other hospital activity, and 70% of the later cyclist rise was falls without a collision. The First Nations rate moved from 0.97 to 1.52 times the non-Indigenous rate; 57–76% of the rise in counts survives population and identification corrections (25% under the most extreme assumption).

**Conclusions.** The best-evidenced responses are lower speeds with physical calming, Safe System road upgrades, sustained camera enforcement and pedestrian-detecting braking. Two enablers underpin them: a national count of serious injury, exposure and Indigenous status, and evaluated, community-controlled programmes for First Nations people. Exposure, e-bike use and admission practice cannot yet be resolved.

---

## Key findings

- **The paradox is mostly arithmetic.** Admissions rose 16.1% and population 15.0%; the per-person rate moved from 152.3 to 153.8 per 100,000 (+1.0%). Population growth at constant rates accounts for 93.1% of the rise (Section 3.1).
- **Two popular explanations fail.** Ageing lowered expected admissions (age-standardised rate +2.2%, against +1.0% crude). Deaths turned into survivors could account for only about 0.9% of admissions (Section 3.1).
- **Riders supply the rise.** Cyclists and motorcyclists were 38.0% of 2011 admissions but 74.8% of the rise. Car drivers added a further 43.5%, while pedestrians and car passengers fell (Section 3.1).
- **Older cyclists are a per-person surge, not only an ageing effect.** Counts rose 2.4 times; per-person rates rose about 84%. Falls without a collision are 44% of admissions, and the mix of crash types did not change (Section 3.2).
- **Pedestrians are a severity problem.** They are 7.3% of admissions but 26.4% of in-hospital deaths (13.7% of all road deaths). Their in-hospital death rate is 2.3 to 4.7 times that of other road users depending on age (about 4.5 times overall), and 5.4 times in Major Cities. Speed is the best-evidenced cause (Section 3.3).
- **April 2020 was partly a hospital effect, and the cyclist rise was falls.** 70–92% of the April fall in crash admissions also appears in other hospital activity. From April to December 2020, 69.5% of the rise in cyclist admissions was falls without a collision; collisions with cars rose 5.9% (Section 3.4).
- **The First Nations rise is real in part.** The ratio to non-Indigenous people went from 0.97 to 1.52 (crude). Age does not explain it. About 57–76% of the rise in counts survives population growth and identification corrections; the per-person rise lies between about +14% and +56% (Section 3.5).
- **Evidence-based priorities.** Lower speeds with physical calming, Safe System road upgrades and sustained camera enforcement rank first. A national count of serious injury, exposure and Indigenous status is the enabler for everything else. Licensing programmes for First Nations people have raised licence numbers, but no study yet shows fewer crashes or injuries (Section 4).

---

## 1 Introduction

### 1.1 Deaths and serious injury

Road safety in Australia is usually reported through deaths. Deaths are well recorded, nationally consistent and the subject of the National Road Safety Strategy's headline target [1]. Between 2011 and 2021 the annual number of road deaths in the Australian Road Deaths Database fell from 1,277 to 1,130 (−11.5%) [2,3]. Over the same decade the number of people admitted to hospital after a road crash rose from 34,033 to 39,505 (+16.1%) in the BITRE hospitalised injury data [3,4]. In 2021 about 35 people were admitted for every person killed.

A hospital admission is a different measure from a death, and it is less visible. An admitted person may recover within days or live for years with disability. The strategy that targets a 50% cut in deaths also sets an interim target of a 30% cut in serious injuries by 2030, with a baseline of 40,472 (the three-year average of hospital cases) [1]. The Australian Government has acknowledged that no national data source reports the agreed measure of serious injury [5]. The measure itself is agreed: any confirmed hospital admission, of any length of stay [6]. The gap is in the data source, not the definition.

### 1.2 Why the hospitalisation burden matters

Admissions are the larger part of the harm that road crashes cause to health services, families and workplaces. They are also where the pattern of harm differs most from the pattern of deaths. People on bicycles and motorcycles, older people and pedestrians appear far more often among the admitted than among the dead, and the groups that dominate deaths are not the same groups that dominate admissions. A strategy built only on deaths can improve while the larger, non-fatal burden is unchanged.

### 1.3 The project and its five findings

*Beyond the Road Toll* is a data-visualisation project that tells the story of hospitalised road-crash injury in Australia from 2011 to 2021 in five chapters. Each chapter rests on one pattern in the BITRE data:

1. **The national paradox.** Deaths fell 11.5% while admissions rose 16.1% to 39,505, and the crude per-person rate did not improve (152.3 to 153.8 per 100,000).
2. **Older riders.** Admissions of cyclists aged 65 and over rose from 379.7 to 907.7 a year (2011–13 to 2019–21 averages, +139%), about 84% per person.
3. **Volume versus severity.** Pedestrians are 7.3% of admissions (2011–19) but 26.4% of in-hospital deaths, and the burden is worst for older pedestrians.
4. **The 2020 natural experiment.** Crash admissions in April 2020 were 32.4% lower than in April 2019, yet cyclist admissions rose 15.9% in April and stayed high for the rest of the year.
5. **First Nations people.** The recorded hospitalisation rate for First Nations people rose from 144.8 to 225.7 per 100,000 between 2011 and 2021, while the non-Indigenous rate stayed near 149.

### 1.4 Aims

This report has two aims, and only two.

1. **Explain causes.** For each of the five patterns, set out the plausible causes, weigh the evidence for and against each, and say which are real-world causes and which are artefacts of how the data are recorded. A government should not fund a remedy for a counting artefact.
2. **Ground solutions.** Identify countermeasures with verified evidence of effect, state how strong that evidence is, where it was gathered and whether it transfers to Australia, and rank them. These findings are used to ground the recommendations on the project website.

### 1.5 Perspective

The report is written from the perspective of a government that wants fewer people hurt on the roads, everywhere and at every age: in cities, regions and remote communities. That perspective determines which questions are asked (what would lower injuries, for whom, at what cost, how fast) and how solutions are framed (who acts, who benefits). It does not relax the evidence standard. Acting on weak evidence wastes money and leaves harm unreduced, so the report says plainly where evidence is weak, mixed or missing. The remainder of the report is written neutrally.

An equity rule applies throughout. The report asks who carries the burden (older people, pedestrians, cyclists, First Nations people, remote residents) and describes structural causes and conditions, never the behaviour of a group.

---

## 2 Data and methods

### 2.1 Data sources

**BITRE hospitalised injury data.** The main data are three workbooks from the Bureau of Infrastructure and Transport Research Economics (BITRE), released in September 2023 and derived from hospital records compiled by the Australian Institute of Health and Welfare [4]. The national workbook has one row per combination of year, month, ABS remoteness area, age group, sex, road user (12 categories) and counterparty (10 categories), with counts of cases, bed days, in-hospital deaths and hospitalisations. The state and territory workbook is a set of separate one-way tables by six-month period (state, road user, sex, age and counterparty), so no cross-tabulation is possible. The First Nations workbook gives one-way tables by age, road user, remoteness and counterparty for First Nations and non-Indigenous patients, with small cells suppressed ("n.p.") [7]. The "Traffic" cause covers crashes on public roads; the same workbook carries other causes (medical events, all other trauma events, non-traffic crashes, other transport) that we use as comparators. Counts are hospitalisations (cases minus in-hospital deaths), not people. Remoteness and state refer to the patient's residence, not the crash location. The licence of these files could not be confirmed (a catalogue listing reportedly states "No Licence Provided"), so the source is cited and raw files are not redistributed.

**Population.** The Australian Bureau of Statistics (ABS) estimated resident population (ERP) supplies the denominators [8]: national population by single year of age (30 June, 2011–2021), state and territory totals, and the First Nations population by five-year age group and by remoteness. First Nations denominators use the ABS back-cast series based on the 2021 Census (806,090, 898,515 and 983,709 for 2011, 2016 and 2021). The original Census-based estimate for June 2011 (669,900) is used as a sensitivity. The non-Indigenous population is the total ERP minus the First Nations ERP. ABS data are released under CC BY 4.0.

**Deaths.** The Australian Road Deaths Database (ARDD, BITRE, October 2023 extract) provides deaths within 30 days, with crash-location fields such as speed limit, road type and time of day [2]. Its licence is recorded as CC BY 3.0 AU, which could not be re-verified in the final data check. Definitions differ from the BITRE in-hospital deaths: the ARDD counts deaths wherever they occur; the BITRE series counts deaths during an admission.

### 2.2 Processing and validation

The BITRE and ABS files were cleaned and summarised in a KNIME 5.5.1 workflow of 112 native nodes plus six metanodes, organised by chapter (top-level clean-up, population and road deaths, then one block for each of chapters 1 to 5). The workflow writes seven output files that feed the website. We validated it in two ways [9].

First, the workflow was reproduced independently in a pandas reference script, and the two implementations were compared cell by cell. All seven output files were identical (maximum absolute difference 0). Cross-checking found and fixed three defects: an age-band pattern in KNIME that missed age 9 within the 8–16 band; a double count in the reference script caused by an ABS aggregate age code ("85 and over", code 8599) being added to the 75+ group; and a rounding difference (KNIME rounds halves to even). Suppressed cells ("n.p.") are treated as missing in both implementations, never as zero.

Second, the outputs were compared with anchors that are independent of both implementations. The national annual hospitalisations equal BITRE Table 1 in all 11 years (34,033 in 2011 to 39,505 in 2021), and the First Nations and non-Indigenous annual totals equal the First Nations workbook's Table 1 in all 11 years. Because BITRE changed its bed-day counting from 1 July 2015, length-of-stay analyses use 2016–21 only.

### 2.3 Statistical checks

The statistical checks were run in separate Python scripts (`processing/research_checks/data_checks.py` for chapters 1 to 4 and `processing/research_checks/data_checks_ch5.py` for chapter 5) and are documented in `DATA_CHECKS.md` [3]. All figures labelled "own analysis" in this report derive from them. Every number quoted in the earlier chapter drafts was re-derived: 396 numbers for chapters 1 to 4 (384 exact, 8 differing by one unit in the last digit, 4 corrected) and 113 for chapter 5 (108 exact, 1 rounding difference, 4 corrected). Where a chapter draft and these checks disagree, this report follows the checks.

- **Direct age standardisation.** Admission rates were standardised to the 2021 national ERP age structure in the BITRE age bands (0–7, 8–16, 17–25, 26–39, 40–64, 65–74, 75+), with Poisson 95% intervals. The one admission with a missing age was dropped.
- **Shift-share decomposition.** The 2011-to-2021 change in admissions (+5,472) was apportioned by road user, age, remoteness and sex, and separated into population growth (holding the 2011 age structure), a shift in age structure, and a change in age-specific rates.
- **State per-person rates.** State workbook annual counts (the sum of two half-years) were divided by the state ERP at 30 June. State counts exclude people who died in hospital within 30 days and are 470 to 997 lower than the national series in every year, so state and national figures are compared as trends, not levels.
- **Difference-in-differences.** For March to June 2020, the percentage change from 2019 in traffic admissions was compared with the change in medical events and in all other trauma, and by road user against the pooled comparators. March to June 2019 against 2018 served as a placebo: year-to-year movement of 0.5 to 2.2% means differences under about 3 percentage points are noise.
- **In-hospital death rates.** Deaths per 1,000 admitted (2011–19) with 95% Wilson intervals, and ratios of pedestrians to other road users with intervals by the log method. Average length of stay is survivors' bed days divided by survivors (2016–21); because the workbook is aggregated, stays have no variance and no interval.
- **First Nations.** Age-specific and age-standardised rates for First Nations and non-Indigenous people under three denominators (the main back-cast, a uniform split of five-year groups at band edges, and the 669,900 Census-based 2011 population). Identification was bounded by two routes: raising hospital completeness from the 88% measured in 2011–12 to 100%, and attributing the fall in "not stated" records to First Nations people under three scenarios. These bounds were then stacked, and compared with the per-person rise in remote areas, where identification was already near-complete.
- **Significance.** The z-tests reported treat admissions as independent, which they are not; with many categories tested, p between 0.01 and 0.05 is treated as weak evidence.

### 2.4 Evidence review

For each chapter a structured review was made of the peer-reviewed literature, systematic reviews and Australian agency reports (BITRE, Office of Road Safety, AIHW, Austroads, state road-safety agencies and research centres). For each pattern we listed candidate causes, searched for evidence for and against each, kept a cause only if it had a credible mechanism, and separated real-world causes from measurement causes. We then reviewed countermeasures, recording effect sizes, setting and transferability to Australia.

Every reference was marked as opened with the cited claim read, or as seen only in a search result or abstract snippet. A second pass opened the sources behind 52 snippet-only items for chapters 1 to 4 (30 confirmed, 3 corrected, 7 partial, 2 not found, 10 unreachable) and 9 for chapter 5 (7 confirmed, 1 corrected, 1 not found). It also spot-checked the highest-stakes claims: 13 of 14 passed for chapters 1 to 4, and all 9 held, with qualifiers, for chapter 5 [10,11]. Several government sites could not be reached directly, so some agency pages were read through web-archive copies, and some sources were read as abstracts only; this is stated where it matters. Items that could not be confirmed were excluded from the recommendations (Section 5).

### 2.5 Evidence grading

Each cause and countermeasure carries an evidence grade, defined in Appendix A: **A** (systematic review or several consistent high-quality studies), **B** (one strong controlled or quasi-experimental study, or consistent robust observational evidence), **C** (descriptive data, agency reports, expert consensus) and **D** (plausible mechanism with little direct evidence, labelled as a hypothesis). Separately, a confidence judgement (strong, moderate, weak, unproven) combines the grade with how well our own data fit the cause. Policy measures were ranked by scoring each as High (3), Medium (2) or Low (1) on marginal injuries prevented, strength of evidence and equity, and multiplying the scores. These scores are analyst judgement, not data; ties go to the stronger evidence.

### 2.6 Data caveats

These apply to every result below.

- **Series breaks.** Victoria (2012) and New South Wales (2017) stopped counting some emergency-department-only cases, which lowers later counts. BITRE confirms both changes [4].
- **Bed days** are comparable only from 2016.
- **In-hospital deaths** are incomplete for 2020–21 (the 2021 column shows no deaths); death analyses use 2011–19.
- **Residence, not crash location.** Remoteness and state are the patient's residence; some patients are hurt elsewhere.
- **Counts, not exposure.** There are no national data on kilometres travelled, walking or cycling distance; per-person rates are not per-trip or per-kilometre risk.
- **Admissions, not people.** One person may be admitted more than once, and transfers may inflate counts. Linked police and hospital data in seven jurisdictions (not Western Australia) were about 9% lower than hospital-only counts [12].
- **Indigenous identification.** First Nations status is recorded imperfectly in hospital records, and the quality has changed over time (Section 3.5).
- **Off-road crashes and e-bikes.** Crashes off public roads are outside the "Traffic" cause, and e-bikes cannot be identified in the 2011–21 data.

---

## 3 Results

Each subsection gives the pattern in the data, a table of candidate causes, and a short narrative that weighs them. In the tables, *type* distinguishes real-world causes from measurement artefacts. *Grade* is the evidence grade (Appendix A). *Confidence* combines the grade with the fit to our own data: **strong** (several consistent lines of evidence, including our data), **moderate** (good mechanism, partly supported), **weak** (mostly contradicted or minor) and **unproven** (plausible but untested). "Own analysis" refers to the checks in [3].

### 3.1 The national paradox

**The pattern.** Between 2011 and 2021 admissions rose 16.1% (34,033 to 39,505) and population rose 15.0% (22,340,024 to 25,685,412). The crude rate moved from 152.3 to 153.8 per 100,000 (+1.0%). It peaked at 161.1 in 2016 and fell to 148.0 in 2020. Deaths per 100,000 fell 23% (5.72 to 4.40), so admissions per death rose from 26.7 to 35.0. By road user, cyclist admissions rose 51.4%, car drivers 21.7% and motorcyclists 17.4%, while car passengers fell 7.4% and pedestrians 15.3%. By state of residence the paths diverged: New South Wales −15.2%, Queensland +65.2%, Tasmania +63.3% and the Northern Territory +55.7% [3].

**Table 3.1. Candidate causes of the national pattern.**

| Cause | Type | Grade | What our data showed | Confidence |
|---|---|---|---|---|
| Population growth | Real | C | Growth at constant age-specific rates accounts for 93.1% of the +5,472 rise (5,096 admissions); crude rate +1.0% | Strong |
| Ageing | Real | C | Overturned. The shift in age structure lowered expected admissions by 491 (−9.0% of the rise); the age-standardised rate rose 2.2% (150.4 to 153.8) | Weak (overturned) |
| Deaths becoming admissions (survivability) | Real | B (mechanism) | Weakens. About 339 avoided deaths a year (5.72 × 25.7 million = 1,469 expected, against 1,130 actual) is about 0.9% of 39,505. In-hospital deaths fell from 261 to 194. The Victorian trauma system cut adjusted in-hospital mortality (odds ratio 0.62) [13] | Weak (overturned) |
| More cyclists and motorcyclists hurt | Real | B (Victoria), C | Supports. Cyclists and motorcyclists were 74.8% of the rise from 38.0% of 2011 admissions; age-standardised cyclist rate +33.3%. In Victoria, cyclist serious injury rose 8% a year [14] | Strong for composition; unproven for why (more riding or riskier riding) |
| More car drivers, fewer passengers | Real | D | Consistent. Driver share of occupants 69.3% to 74.8%; drivers +21.7%, above population growth | Unproven |
| Series breaks and admission practice | Measurement | C (breaks), D (Qld, Tas, NT) | Mixed. Victoria −13.2% (2011 to 2012) and NSW −11.1% (2017 to 2018); BITRE confirms both are exclusions of emergency-department-only cases [4], and Transport for NSW dates the NSW change to mid-2017 [15]. Outside NSW and Victoria, admissions rose 38.9% and per-person rates 20.6%. Police-recorded serious injuries were flat in Tasmania (272 in 2011, 250 in 2021) while hospital counts rose 63%, and in the Northern Territory (about 500 in 2011, 489 in 2018) while hospital counts rose 82% over the same years [3, 17]; Queensland counts emergency short stays as admissions [16] | Moderate that the breaks understate; unproven that Qld, Tas and NT overstate |
| Deaths-focused policy and data | Real (governance) | C | Untestable in our data. The fatality target of the previous strategy was missed and no national data source exists for the agreed serious-injury measure [1,5] | Moderate |
| Regional roads and speed | Real | C | Weakens for the rise. Regional residents +9.0% and 17.3% of the rise; Major Cities residents +20.5% and 82.0% | Weak for the rise |
| Exposure beyond population | Real | D | Untested; no national distance data | Unproven |

**Per-person rates by state.** The flat national rate averages very different state paths (Table 3.2). Outside NSW and Victoria the per-person rate rose about 21%, led by Queensland, Tasmania and the Northern Territory; Western Australia fell 11%.

**Table 3.2. Admissions per 100,000 by state of residence (state workbook; own analysis).**

| State | 2011 | 2019 | 2021 | Rate change 2011–21 | Population change |
|---|---|---|---|---|---|
| NSW | 147.1 | 123.6 | 111.2 | −24.4% | +12.2% |
| Vic | 168.4 | 174.3 | 170.0 | +0.9% | +18.2% |
| Qld | 141.2 | 187.0 | 200.3 | +41.8% | +16.5% |
| WA | 146.3 | 132.9 | 129.8 | −11.3% | +16.8% |
| SA | 143.9 | 139.0 | 146.0 | +1.5% | +9.9% |
| Tas | 96.4 | 129.2 | 141.9 | +47.2% | +10.9% |
| ACT | 145.9 | 152.6 | 163.5 | +12.1% | +23.0% |
| NT | 197.2 | 266.1 | 286.1 | +45.1% | +7.3% |
| Excluding NSW and Vic | 142.0 | 163.2 | 171.3 | +20.6% | +15.2% |

**Weighing the causes.** The paradox is mostly arithmetic. The population grew 15% and admissions 16%, so the per-person rate barely moved. Two explanations that are plausible on first reading do not survive testing. Ageing is not a cause of the rise: older age bands have lower admission rates per head than young adults (65–74: 124.3; 75+: 130.3; 17–25: 281.3 per 100,000 in 2021), so population ageing lowered expected admissions, and within-age risk did not improve. The within-age rise sat in ages 40–64 (+10.7%) and 65–74 (+6.3%); every band under 40 and the 75+ band fell. The "deaths become admissions" explanation fails on scale: even if every avoided death had become an admission, the addition would be about 1% of admissions.

What measures that cut deaths (seatbelts, speed limits, better trauma care) have not done is cut the large non-fatal bulk, which is dominated by cyclists, motorcyclists and drivers hurt in falls and single-vehicle crashes. Victorian registry data show the same split: deaths fell about 4% a year while hospitalised major trauma was flat, and cyclist serious injury rose 8% a year [14]. Whether riders are more numerous or riskier cannot be separated without exposure data.

The national average also hides measurement problems. Counting-rule changes in Victoria and NSW hide part of the rise. In the other direction, Queensland, Tasmania and the Northern Territory may have widened admission practice. The evidence for that is circumstantial: no documented admission-policy change was found; average stays fell in Queensland (4.47 to 3.89 days, 2016–17 to 2020–21), but also in Victoria, Tasmania and South Australia and rose in NSW, so the stay data do not settle it. We therefore treat the +21% outside NSW and Victoria as a reason to fix measurement before funding a remedy for it.

### 3.2 Older riders

**The pattern.** Admissions of cyclists aged 65–74 rose 138% and of those aged 75 and over 142% (2011–13 to 2019–21 averages); combined, from 379.7 to 907.7 a year (+139%, a factor of 2.39). The 65+ population grew about 30%, so the per-person rate rose about 84% (+78% for 65–74 and +92% for 75+). In single years, cyclists 65–74 went from 240 to 749 and cyclists 75+ from 87 to 285 (2011 to 2021). Counts more than doubled; per-person rates rose by 80–90% [3].

**Table 3.3. Candidate causes of the older-cyclist rise.**

| Cause | Type | Grade | What our data showed | Confidence |
|---|---|---|---|---|
| More older people | Real | C | Population growth accounts for roughly the first 30% of a ×2.39 rise; the per-person rate rose about 84% | Strong (arithmetic) |
| More riding per older person | Real | C | Mostly supports. Admissions rose proportionally across crash types (falls 45.4% to 44.4% of admissions; car collisions 22.2% to 20.6%). Above-trend step in 2020–21: +16.8% and +19.9% for 65+ (75+: +25.6% and +33.1%) against +3.7% and +2.0% for ages 40–64. Against this, weekly participation among people aged 50+ was flat (6.7% to 6.6%) [18], and the seasonal shape moved away from summer | Moderate |
| E-bikes | Real and measurement | C (risk), D (this rise) | Weak. Older motorcyclists, where e-bikes might be coded, rose only before 2020 (100.6% of their rise by 2019). E-bike imports rose from 54,378 to 359,858 (2017–18 to 2021–22; trade estimate) [19]. Whether hospital data code e-bikes as motorcycles could not be confirmed | Unproven |
| Frailty | Real | C | Supports the level, not the trend. Cyclists aged 45+ more often have life-threatening injuries [20]; average stays are flat | Strong for level |
| Single-bike falls and path hazards | Real | C | Supports the level. Falls are 44–45% of older-cyclist admissions and their share is unchanged. Fixed-object collisions (+225%; 5.3% to 7.2%, p = 0.031) and cyclist–cyclist collisions (+216%; 5.5% to 7.3%, p = 0.045) are weak signals. In the ACT 52% of adult cyclist injuries were single-vehicle [21] | Moderate for level; weak for trend |
| Collisions with cars and network gaps | Real | B (route risk), C | Weakens for the trend. Car share 22.2% to 20.6%. Major Cities residents +155% against Regional +106% | Weak for trend; moderate for level (about one in five) |
| Cohort effect (active older riders continuing to ride) | Real | D | Consistent: cyclists 40–64 rose 34.5% per person while under-40s were flat | Unproven |
| Off-road scope and coding | Measurement | C | About 4 in 10 hospitalised cyclists are hurt off-road, outside our data [20]. "Other and unspecified" share stable (18.3% to 17.6%) | Moderate |

**Weighing the causes.** The best-fitting account is more riding at a roughly constant mix of crash types. The crash-type shares for cyclists 65+ barely moved (falls p = 0.59; car collisions p = 0.25), which fits a rise in exposure and does not fit a change in the hazard that dominates the trend. The riding is probably more year-round: the October–March share of older-cyclist admissions fell from 55.7% (2011–13) to 50.5% (2021) and the June–August share rose from 20.0% to 23.3%, and older admissions as a share of 40–64 admissions rose in every month. A step above the 2011–19 trend in 2020–21 (largest for the 75+ group) indicates a pandemic-era effect on top of a rise already under way: 58.8% of the 2011–21 rise had occurred by 2019 (75+: 46.0%). National participation surveys are flat and cannot confirm more riding, so this remains a probable but unmeasured cause.

Falls without a collision are the largest single type (44% of admissions), and older bodies are hurt more severely in any fall; but because the falls share is unchanged, falls are a constant burden, not the trend driver. Collisions with cars are about one in five. Fixed-object and cyclist–cyclist collisions grew faster than the rest, by about two percentage points of share each; with six categories tested, this is weak-to-moderate evidence of a small path-conflict effect. For scale, cyclists aged 40–64 supply more of the national rise (25.1%) than cyclists aged 65 and over (12.9%).

### 3.3 Pedestrians: volume and severity

**The pattern.** Pedestrians were 7.3% of admissions (24,633 of 335,454, 2011–19) but 26.4% of in-hospital deaths (538 of 2,041). In 2016–21 they accounted for 13.1% of bed days against 6.5% of admissions. Admissions were flat before 2020 (2,754 in 2011; 2,713 in 2019; 2,334 in 2021), and the per-person admission rate for older pedestrians fell. Table 3.4 gives in-hospital death rates by age.

**Table 3.4. Died in hospital per 1,000 admitted, 2011–19 (95% Wilson interval).**

| Age | Pedestrians | Other road users | Ratio (95% CI) |
|---|---|---|---|
| 0–7 | 16.0 (10.4–24.6) | 4.6 (3.1–6.8) | 3.45 (1.92–6.20) |
| 8–16 | 6.7 (4.2–10.5) | 2.9 (2.3–3.8) | 2.28 (1.34–3.87) |
| 17–25 | 15.0 (11.7–19.1) | 3.7 (3.3–4.2) | 4.02 (3.05–5.28) |
| 26–39 | 10.8 (8.2–14.2) | 3.1 (2.7–3.5) | 3.49 (2.57–4.74) |
| 40–64 | 17.7 (14.7–21.2) | 3.8 (3.4–4.2) | 4.68 (3.80–5.78) |
| 65–74 | 30.8 (24.6–38.5) | 7.4 (6.3–8.7) | 4.16 (3.15–5.48) |
| 75+ | 61.3 (53.7–69.9) | 21.9 (19.9–24.2) | 2.80 (2.37–3.30) |
| All ages | 21.8 (20.1–23.7) | 4.8 (4.6–5.1) | 4.52 (4.10–4.98) |

Pedestrians therefore died in hospital 2.3 to 4.7 times as often as other road users, depending on age (about 4.5 times overall), and the ratio is significantly above 1 in every age band. In Major Cities the overall ratio is higher, 5.41 (4.81–6.09), and significant at every age from 17 upwards (at ages 0–16 the intervals overlap because of small counts).

**Table 3.5. Candidate causes of the pedestrian severity pattern.**

| Cause | Type | Grade | What our data showed | Confidence |
|---|---|---|---|---|
| Impact speed and an unprotected body | Real | A | Supports. Ratio of 4.52 (4.10–4.98) to other road users, above 1 at every age (2.28–4.68) and 5.41 in Major Cities. Among pedestrian deaths aged 75+ with a known limit, 90% were on roads limited to 60 km/h or less and 6% at 40 km/h or less (n = 369). Odds of death rise 11% per km/h; risk is about 5% at 30, 13% at 40 and 29% at 50 km/h [1,22] | Strong |
| Age and frailty | Real | A (association) | Supports the gradient (pedestrians 17.7, 30.8 and 61.3 per 1,000 at 40–64, 65–74 and 75+). Within car crashes, 12.6 per 1,000 under 65 against 46.2 at 65+. Age does not create the pedestrian gap | Strong for gradient |
| Taller, blunter vehicle fronts | Real | B per crash (US, Europe), D here | Not visible. Pedestrian deaths per 1,000 admitted 22.7 (2011–13) to 19.9 (2017–19), intervals overlapping. Overseas, the odds of death when struck by an SUV or light truck are 1.44 (1.33–1.56) times those for a car [23] | Unproven for Australia's trend |
| Heavy vehicles and buses | Real | C | Supports, small share. 2.6 to 2.9 times the car death rate at both ages (under 65: 35.9 against 12.6; 65+: 119.8 against 46.2 per 1,000); stay 21.8 against 10.1 days; 71 of 538 pedestrian in-hospital deaths | Moderate |
| Crash setting, crossing time, light | Real | C/D | Partial. Among pedestrians aged 75+ with a road type recorded, deaths on local roads (70) were as many as on arterials (57); only 18% occurred at night, against 60% at ages 40–64. Crossing time is untested. WA allows a 1.0 m/s design walking speed only near aged care, hospitals and schools or where over 15% of users are children, older or mobility-impaired [24] | Weak |
| Alcohol, cognition, senses | Real | C/D | Untested; the evidence concerns working-age men | Unproven |
| What "in-hospital" counts | Measurement | C | Partly supports the headline. Pedestrians are 13.7% of all road deaths (1,505 of 10,957) but 26.4% of in-hospital deaths; in Major Cities 27.8% against 35.5% (2017–19). The rate excess is not an artefact | Strong that the headline is real but narrower |

**Length of stay.** Pedestrian survivors stayed longer than other road users in every age band (2016–21): 10.5 against 4.9 days overall, and 19.2 against 9.9 days at ages 75+. Pedestrians struck by a heavy vehicle or bus stayed 21.8 days against 10.1 after a car (75+: 26.6 against 19.0 days). These are means from aggregated cells, with no interval.

**Weighing the causes.** This chapter has the firmest causal account. A person on foot has no protective shell, and the energy of a collision rises steeply with speed. This is why the pedestrian excess is present at every age and in the cities, where ambulance times and rural road conditions cannot explain it. Age multiplies the excess: within car crashes older pedestrians die at 3.7 times the rate of younger ones. The "1 in 4" headline is correct for deaths in hospital, but most pedestrians who die do so before reaching hospital, and pedestrians are about 1 in 7 of all road deaths. Both figures should be stated. The in-hospital share is high partly because 35.7% of pedestrian deaths occur in hospital against 18.6% of all road deaths, and the gap shrinks in cities. Severity per admission shows no detectable trend (older pedestrians: 70.4, 55.0 and 58.4 per 1,000 across three periods, with overlapping intervals), and nothing in our data shows that SUVs worsened outcomes; the test has little power and no vehicle-type field.

### 3.4 The 2020 natural experiment

**The pattern.** In April 2020 there were 2,357 crash admissions, 32.4% below April 2019 (3,488) and the lowest of all 132 months. By road user, April admissions fell for pedestrians (−59.8%), car passengers (−52.7%), car drivers (−42.9%) and motorcyclists (−37.5%), and rose for cyclists (+15.9%, 667 to 773) [3]. Two stories were blended in the original chapter: the April trough, and the cyclist rise.

**Table 3.6. April 2020 against April 2019, and against other hospital activity (own analysis).**

| Group | April change | Difference from pooled comparators (points) |
|---|---|---|
| All road users (traffic) | −32.4% | −3.1 |
| Medical events (non-injury admissions) | −29.7% | – |
| All other trauma | −22.7% | – |
| Pooled comparators | −29.4% | – |
| Pedestrians | −59.8% | −30.5 |
| Car passengers | −52.7% | −23.3 |
| Car drivers | −42.9% | −13.5 |
| Motorcyclists | −37.5% | −8.2 |
| Pedal cyclists | +15.9% | +45.2 |

**Table 3.7. Candidate causes of the 2020 pattern.**

| Cause | Type | Grade | What our data showed | Confidence |
|---|---|---|---|---|
| Travel collapse (the fall) | Real | C | Supports for walkers and car occupants (differences from comparators −30.5, −23.3, −13.5 points). Corridor counts fell 27% in Victoria and 30–35% in South Australia [25]; Adelaide crashes fell about 7% [26] | Strong for walkers and car occupants |
| Hospital-wide activity (the fall) | Measurement | C | Strongly supports. Other trauma fell by 70% and medical admissions by 92% as much as crash admissions did; March–June gap only −1.0 point. National hospitalisations fell in 2019–20 [27] | Strong |
| Cycling boom (the rise) | Real | C | Supports. Falls were 69.5% of the +1,238 (April–December); car collisions +5.9%; women +40.8%, ages 8–16 +41.1%; still +13.8% in April–December 2021 (falls +23.6%, car collisions −0.1%). Bicycle imports +44.3% [19]; cycling sports-injury hospitalisations +21% [27] | Strong (moderate on size; no riding counts) |
| New or returning riders | Real | D | Partly. Within falls, mean stay 2.8 to 2.4 days; stay after car collisions unchanged (4.1). No experience field exists | Unproven |
| Faster driving on empty roads | Real | B (all trauma), D (cyclists) | Weakens for cyclists (cyclist–car collisions +5.9%; April −33%). Car-driver single-vehicle share 36.4% to 40.2% and motorcyclists 48.3% to 55.1%; this is also expected from fewer multi-vehicle crashes. A Victorian review reports more speeding and drink-driving [28] | Moderate for car occupants; weak for cyclists |
| Pop-up lanes drew riders | Real | C | Weak nationally. Cyclist admissions July–December 2020: Vic +40.5%, Tas +40.7%, NSW +24.6%, Qld +7.6%. Victoria's lanes raised volumes about 6% over 94.6 km [29] | Weak nationally |
| Alcohol and night changes | Real | C/D | Untestable | Unproven |
| Off-road riding outside "Traffic" | Measurement | D | Hypothesis supported. Non-traffic crashes +21.3% (March–June), +59.7% in June | Unproven |

**Weighing the causes.** The April fall in crash admissions is real for people on foot and in cars: pedestrians fell 30.5 points more than hospital activity generally. But 70–92% of the all-road-user fall was matched by falls in other hospital activity (other trauma and medical admissions fell 22.7% and 29.7% against 32.4%). The placebo year shows ordinary year-to-year movement of 0.5 to 2.2%, so the traffic-specific part of the aggregate fall is within noise. "A third fewer crashes" overstates the road effect. Neither comparator is a clean control (organised sport stopped; elective lists were cut).

The cyclist rise is real and outlasted lockdown. From April to December 2020 cyclist admissions rose from 5,187 to 6,425 (+1,238, +23.9%; +28.8% against the 2015–19 average), and 69.5% of that rise (+861) was falls with no collision. Collisions with cars rose 5.9%, and by April–December 2021 were unchanged. The rise was concentrated in women (35.1% of the rise), children aged 8–16 and older riders (75+: +55.2%; still +62.7% in 2021), and mean stay fell from 3.20 to 2.87 days, of which 0.28 days was shorter stays within crash types and only 0.05 days a change in mix. The pattern points to more people riding, mostly falling without a collision, and not to traffic hurting them. Whether the extra falls were by new or returning riders cannot be shown, because experience is not recorded. The rise is urban (Major Cities +26.4%, Regional +24.4%, Remote −10.8%). Rider experience, path design and e-bike use cannot be separated with the available fields.

### 3.5 First Nations people

**The pattern.** First Nations admissions rose from 1,167 to 2,220 between 2011 and 2021 (+1,053, +90%), against +15% for non-Indigenous people. On the ABS back-cast denominators the recorded crude rate rose from 144.8 to 225.7 per 100,000 while the non-Indigenous rate was 148.6 and then 148.8, so the ratio went from 0.97 to 1.52 (1.18 in 2016) [3].

**Table 3.8. First Nations to non-Indigenous rate ratio, crude and age-standardised.**

| Year | Crude First Nations rate | Crude ratio | Age-standardised ratio (95% CI) |
|---|---|---|---|
| 2011 (back-cast denominator) | 144.8 | 0.97 | 0.97 (0.91–1.04) |
| 2011 (Census-based denominator, 669,900) | 174.2 | 1.18 | 1.18 (1.10–1.26) |
| 2016 | 185.8 | 1.18 | 1.17 (1.10–1.23) |
| 2021 | 225.7 | 1.52 | 1.49 (1.42–1.56) |

**Table 3.9. Candidate causes of the First Nations pattern.**

| Cause | Type | Grade | What our data showed | Confidence |
|---|---|---|---|---|
| Population growth (back-cast) | Measurement/arithmetic | B | Explains +257 of +1,053 (24%) | Strong |
| Better identification in hospital records | Measurement | B (under-identification exists), D (change over time) | Bounded. Completeness was 88% in 2011–12 (public hospitals) against 89% in 2007–08 [30]; raising it to 100% adds at most +159 (15%). The rise has no step before 2020 (largest six-month change 17%). The urban pattern fits (Major Cities +116%, Remote +52%) | Moderate that it contributes; bounded |
| Denominator choice | Measurement | B | Per-person rise +56% (back-cast) or +30% (Census-based 2011 population, 669,900). 56.5% of the 2016–21 Census increase in counts was non-demographic [31] | Strong that it matters |
| Age structure | Measurement | B | Ruled out. Age-standardised ratio 0.97, 1.17, 1.49 against crude 0.97, 1.18, 1.52 | Strong (not a cause) |
| Remoteness and road environment | Real | B | Level, not trend. In NSW linked data a ratio of 1.18 fell to 1.00 once geography was modelled [33]. The remote rise is smallest (+41% per person against +70% in Major Cities); single-vehicle share 47.5–50.0% against about 40% | Strong for level; weak for widening |
| Licensing barriers | Real (structural) | C | Untested for injuries. Ages 17–64 supply 90.2% of the rise; 20–40% of fatal crashes involve an unlicensed driver [34]; a systematic review finds access to licensing is lacking [35] | Moderate plausibility; unproven for injuries |
| Vehicles, restraint, crowding | Real | C/D | Car occupants supply 51.4% of the rise (+88%); reviews report lower seatbelt use [36]; no fleet data | Unproven |
| Motorcycle and trail-bike riding | Real (mechanism unknown) | D | Flagged. Motorcyclists rose from 187 to 520 (+178%), 31.6% of the rise, with a step in 2020 (353 to 545) | Unproven |
| Pedestrian exposure | Real | B | Level, not trend. 5.2% of the rise; 11.0% against 6.3% of admissions (2016–21) | Strong for level |
| Delayed or distant care | Real | C | Weak. The remote stay gap (6.1 against 4.9 days pooled) swung from +2.9 days in 2018 to −0.9 in 2021 | Weak |
| Colonisation, social and legal conditions | Real (underlying) | C | Untestable in our data | Not scored |

**Identification and denominator bounds.** Table 3.10 sets out how much of the rise in counts survives each correction. Subtracting both corrections (as an additive reading) leaves about 60%; applying them one after the other (the multiplicative reading, which is the more appropriate) leaves 57%.

**Table 3.10. How much of the +1,053 rise remains after each correction (own analysis).**

| Step | Admissions | Share of rise |
|---|---|---|
| Rise 2011 to 2021 | 1,053 | 100% |
| Less population growth (+22.0%) | −257 | 24.4% |
| Remainder after population growth | 796 | 75.6% |
| Less identification 88% to 100% (multiplicative) | −194 | 18.4% |
| Remainder after both | 602 | 57.1% |
| Less all 339 fewer "not stated" records, if all were First Nations (extreme stacking) | −339 | 32.2% |
| Remainder under the most generous stacking | 263 | 24.9% |

Per person, the +55.9% headline becomes +37.2% after the identification correction, +29.5% with the Census-based 2011 population, and +14.0% with both. The full range is therefore about +14% to +56%. An identification-free comparison gives a similar picture: remote areas, where completeness was about 99%, rose 41% per person. If Major Cities and Regional residents had risen only as much, 2021 admissions would be 232 lower (22.0% of the rise).

**Weighing the causes.** The rise is real in direction and overstated in size. The share of the rise in counts that remains is 76% after population growth, 57% after a generous identification correction, and 25% under the most generous stacking of every correction. The per-person rise is between about +14% and +56%, and the cleanest reference (remote areas) is +41%. Not-stated records can account for at most part of the early rise: the pool fell by 407 to 2018 and then grew, while First Nations admissions rose 290 further.

Age does not explain the widening. The First Nations population is younger, but children have low rates in both groups, so standardisation changes the 2021 ratio only from 1.52 to 1.49. The 2011 parity is made of unlike parts: children at 1.4 to 1.9 times the non-Indigenous rate, adults 17–64 at 0.9 to 1.1 times, and ages 65+ below 1. By 2021 every band from 8 to 64 is well above 1 (1.47 to 1.85). Per person, the rate rose 65–83% at ages 17–64 and not at ages 0–7 or 65+.

The 2011 "level with everyone else" depends on the denominator. It is 0.97 on back-cast data and 1.18 on Census-based data, and an AIHW age-standardised ratio for serious land-transport injury was about 1.3 for 2010–11 to 2014–15 (excluding Victoria, Tasmania and the ACT), with no significant change over that period [32]. The 2021 ratio of about 1.5 (age-standardised 1.49) is the best-supported figure.

By road user, the rise was broad: car occupants +88% (non-Indigenous +10%), motorcyclists +178% (+15%), cyclists +71% (+52%) and pedestrians +31% (−18%). Motorcyclists were 16.0% of First Nations admissions in 2011 and 23.4% in 2021 and the step came in 2020. No published account of this increase was found, and the one-way tables cannot split motorcyclists by age, remoteness or state. The crash-type mix barely moved, so this check cannot tell better identification from a broad real rise. The rise split about evenly between 2011–16 (47.7%) and 2016–21 (52.3%); the later half was more urban and more motorcycle-driven.

Structural conditions (distance, road environment, licensing barriers, vehicles) explain why First Nations people are at higher risk. They do not explain the specific rise, particularly the motorcyclist increase. Licensing barriers are described in the literature as stemming from the history and enforcement of licensing law, cost, identity documents, literacy barriers, unaffordable vehicles and a shortage of instructors able to work with communities [35]. These are conditions of structure, not of group behaviour, and they cannot be tested with hospital data.

---

## 4 Discussion

### 4.1 What links the chapters

Three themes recur across the five patterns.

**Vulnerable road users carry the growth in harm.** Cyclists and motorcyclists supplied three-quarters of the national rise (74.8% from 38.0% of the base). Older cyclists rose about 84% per person. Pedestrians are 7.3% of admissions but 26.4% of in-hospital deaths. Among First Nations people, motorcyclists supplied 31.6% of the rise. A strategy aimed at car occupants alone would miss most of this.

**Speed and unprotected bodies determine severity.** The pedestrian death rate is higher at every age and in the cities, and 90% of pedestrian deaths aged 75+ with a recorded limit occurred on roads limited to 60 km/h or less. Single-vehicle crashes make up a larger share for First Nations people (47.5–50.0% against about 40%) and rose in the empty-roads period of 2020 for drivers and motorcyclists. The mechanism that connects pedestrian fatality, rural single-vehicle crashes and the effect of lowering speed limits is the same: kinetic energy at impact.

**Measurement gaps hide, and sometimes create, the patterns.** Series breaks in Victoria and NSW hide part of the national rise. Admission practice in Queensland, Tasmania and the Northern Territory is unresolved. The e-bike share of the older-rider rise is unmeasurable, exposure is unmeasured everywhere, First Nations identification has changed, and the 2020 "fall" was partly hospital-wide. In each chapter the strongest honest statement is limited by what the data cannot show.

### 4.2 The ranked policy platform

Table 4.1 ranks the measures by the product of three analyst-judged scores (Section 2.5). The scores are judgement, not data, and effect sizes come from different settings and are not additive. The data enabler E1 prevents no injury itself, so it is not scored, but it is placed first in order of action because every other measure and every unresolved question in chapters 1, 2, 4 and 5 depends on it.

**Table 4.1. Ranked policy platform.**

| Rank (score) | Measure | Who acts | Evidence grade | Best verified effect (setting) | Chapters | Equity |
|---|---|---|---|---|---|---|
| 1 (27) | M1 Lower speeds with physical calming | States set limits; councils build | A for the speed–fatality relation; B for measures | Casualty crashes −9.7% and pedestrian crashes −23.8% on Victorian roads with new 40 km/h limits [37] | 3, 2, 4, 1 | Older people, children, lower-income areas |
| 2 (27) | M2 Safe System road upgrades, with a regional, remote and community-road window | States and councils, federal funding | A (roundabouts), B (barriers, star ratings) | Roundabout conversion: fatal crashes about −65%, injury crashes about −40% (44 studies, international) [38]; WA run-off-road programme: all run-off-road crashes −35.5%, fatal and serious −25.5% (preliminary) [39] | 1, 5, 2 | Strongest regional and remote gain |
| 3 (12) | M3 Camera enforcement and automated speed management at full strength | State road agencies, police | A | Fatal and serious crashes −11% to −44% near camera sites in before-and-after studies (35 studies; a range, not a pooled effect) [40] | 4, 3 | Fine burden on lower-income drivers |
| 4 (12) | M4 Connected, separated cycle routes and safer junctions | States, councils | B (route risk), C (total injuries), D (pop-ups) | Cycle tracks: adjusted odds ratio 0.11 (0.02–0.54) per route segment against major streets with parked cars and no bike facilities (Canada) [41]; wider evidence weak [42] | 2, 4 | Women, children, older riders |
| 5 (12) | M7 Safer crossings and walk times near aged care, hospitals and shops | Councils (local roads), states (arterials) | B/C | Austroads crash reduction factors: raised platform 20%, kerb extension 35%, refuge 15% or 45%, signals 45% (not additive; original studies not opened) [43] | 3 | Older pedestrians |
| 6 (12) | M9 Post-crash care and remote retrieval | State health, telecommunications | B (trauma systems), D (remote retrieval) | Victorian trauma system: adjusted odds of in-hospital death 0.62 (0.48–0.80) for major trauma [13] | 1, 5 | Regional and remote |
| 7 (8) | M6 Vehicle safety: faster fleet turnover | Federal (ADRs), ANCAP, fleet buyers | B | Pedestrian AEB mandated from 2024 [44]; modelled 582 lives and 20,524 serious injuries over 35 years [45]; US police data: pedestrian crashes −25% to −27% [46] | 3, 1 | Lower-income households benefit last |
| 8 (6) | M11 Child restraint through Aboriginal community services | NSW Health funds; community services deliver | B (method), D–C (First Nations) | Sydney preschool trial: optimal restraint 43% against 31% (not First Nations-specific) [47] | 5 | First Nations children |
| 9 (4) | M5 Path hazard audits and upkeep | Councils | D | None measured | 2 | Older riders |
| 10 (4) | M10 Falls prevention and older-rider support | Health system, councils | A (falls in general), D (cycling) | Exercise cuts falls by 23% in community-dwelling older people (rate ratio 0.77, 0.71–0.83) [48] | 2 | Older people |
| 11 (3) | M8 Community-led licensing support and fine and suspension reform (First Nations) | States fund; community-controlled organisations should deliver | C (licences gained), D (injuries) | Supervised practice: odds ratio 2.4 (1.9–3.1) for gaining a licence (NSW, no comparison group) [49]; no study shows fewer crashes | 5 | First Nations people |
| Enabler | E1 Measure serious injury and exposure | Federal (BITRE, AIHW, Office of Road Safety), states, Austroads | C | Enables evaluation of all others [5,12] | 1, 2, 4, 5 | Makes cyclists, walkers, regional and First Nations injury visible |

M1 and M2 rank first because they reach the largest groups, rest on the strongest evidence and protect the older, regional and lower-income people at highest risk. M8 ranks last on this formula only because no study has measured injuries; it has the strongest structural and self-determination case, and the recommendation is to fund it as an evaluated programme, not to scale it on faith. M6 ranks mid-table because the federal mandate already captures most of the gain; the further action is speed of fleet turnover.

**M1. Lower speeds with physical calming where people walk and ride.** The proposal is 30–40 km/h in shopping strips, school and aged-care frontages and residential streets, with raised crossings, narrowing and kerb extensions. The physical case is strong: in a meta-analysis of 20 studies, the odds of a pedestrian fatality rose 11% per km/h, with risk about 5% at 30 km/h, 10% at 37 and 50% at 59 [22]; the National Road Safety Strategy quotes about 13% at 40 and 29% at 50 km/h [1]. In Victoria, new 40 km/h limits were followed by casualty crashes down 9.7% and pedestrian crashes down 23.8% [37], and 40 km/h limits on Melbourne strip shopping roads were followed by casualty crashes down 14% and fatal and serious crashes down 17%, with a benefit–cost ratio of 13 [50]. London 20 mph zones were followed by casualties down 41.9% (95% CI 36.0–47.8) in an observational UK study [51]. Two results counsel caution. In Toronto a 40 to 30 km/h change was followed by major and fatal injuries down 67%, but not significantly different from comparator streets (p = 0.14) [52]. In Yarra, a 30 km/h sign trial moved speeds only slightly [53]. Signs alone do little; the effect comes from limits paired with calming. The Victorian results are local; the UK and Canadian ones transfer partly, to dense street grids. Costs are low for signs and moderate for calming, and effects arrive within months to a few years. Risks are compliance, bus and emergency access and public acceptance. Limits of 40 km/h are already used in Victorian shopping strips; defaults are a state decision.

**M2. Safe System road upgrades.** Roundabouts at high-speed junctions, flexible barriers, sealed shoulders, audible edge lines, and lifting roads to at least 3 stars. The international meta-analysis of 44 roundabout studies estimates fatal crashes about 65% lower and injury crashes about 40% lower (the property-damage effect is ambiguous) [38]. The Western Australian statewide run-off-road programme (about 1,000 km of sealed shoulders and edge lines) recorded all run-off-road crashes down 35.5% and fatal and serious ones down 25.5%, at a benefit–cost ratio of 2.1 (preliminary) [39]; a 13-site evaluation on one highway found a crash rate fall of 58% and casualty crashes 80% [39]. Each extra road star is estimated to halve fatal and serious risk (modelled) [54]. One warning applies: narrow-median wire-rope barrier cut fatalities 17.4% but raised other crash types 27–155% in a thesis evaluation [55]. These are capital-intensive (3–10 years) and benefit regional and remote people most. BITRE argues that appraisal should keep cost–benefit analysis but add social benefits, wider economic benefits and equity weights, because standard appraisal undervalues low-traffic remote roads [56]. Community access roads often fail standard benefit–cost tests.

**M3. Camera enforcement and automated speed management kept at full strength.** A Cochrane review of 35 studies found fatal and serious crashes fell 11–44% near camera sites in before-and-after comparisons [40]. Victoria's pandemic review associated more mobile-camera enforcement with fewer forecast fatalities and reported more speeding and drink-driving as roads emptied [28]. Cameras are in use; the ask is coverage and continuity through shocks. Net cost is low and effects arrive within months. The fine burden on lower-income drivers is a real equity concern.

**M4. Connected, separated cycle routes and safer junctions.** Cycle tracks were associated with about one-ninth the injury odds of busy streets with parked cars and no bike facilities (adjusted odds ratio 0.11; 0.02–0.54), per route segment, in Toronto and Vancouver [41]. A Cochrane review of 21 studies found no robust effect and possible junction harm [42]. Victoria's pop-up lanes were rated safer by 65% of 702 users (9% worse), raised volumes about 6%, and only 7.7 of 94.6 km was separated [29]. No injury evaluation of Australian pop-up lanes exists. Separation addresses car collisions (about a fifth of older-cyclist admissions and 5.4% of the 2020 cyclist rise); it does not prevent falls. Costs are medium to high and the time to effect is 2–5 years.

**M7. Safer crossings.** Refuges, kerb extensions, raised platforms and signals reduce crashes at the sites where they are installed (Austroads factors in Table 4.1 [43]). Longer walk times (1.0 m/s) are permitted in Western Australia only near aged care, hospitals and schools or where over 15% of users are children, older or mobility-impaired [24]; we found no study of the effect of longer walk times on injuries. Cost is moderate, and effects arrive within 1–3 years. The strongest benefit falls on older pedestrians, because deaths on local streets matched deaths on arterials among those aged 75+.

**M6. Vehicle safety and the status of pedestrian braking.** Pedestrian-detecting braking is already mandated in Australia. ADR 98/00 (car-to-car AEB) applies to new models from 1 March 2023 and to all new vehicles from 1 March 2025. ADR 98/01 (pedestrian detection) applies to new models from 1 August 2024 and to all new vehicles from 1 August 2026 [44] (our reading of "all vehicles" is first supply to the market; this should be confirmed with the Office of Road Safety). Lane keeping (ADR 107/00) was registered in 2026, with industry-reported dates of 2028 and 2029 [57]. A cyclist-detection standard was not confirmed and is not relied on. The regulation impact statement modelled benefits of 582 lives and 20,524 serious injuries over 35 years (benefit–cost ratio 1.7–2.1) [45]. US police data link pedestrian AEB with 25–27% fewer pedestrian crashes and 29–30% fewer injury crashes, but no effect was found in unlit dark, at 80 km/h or more, or when turning [46]. The remaining policy question is therefore fleet turnover and real-world performance, not the existence of the rule. Older, cheaper cars lag, so lower-income households benefit last, and the time scale is 10–20 years.

**M9, M10, M11 and M5.** Post-crash care and remote retrieval: the Victorian trauma system lowered adjusted odds of in-hospital death for major trauma (0.62, 0.48–0.80) [13]; retrieval delays in remote Western Australia are documented, but no effect size for First Nations or older patients was found [58]. Better care raises admissions by creating survivors, so it should be judged by deaths and disability. Falls prevention: exercise cuts falls 23% in community-dwelling older people (59 studies, high certainty) [48]; the effect on cycling falls is unknown, and child skills training showed no injury benefit [59]. Child restraint: a Sydney preschool trial (27 centres, 689 children, not First Nations-specific) raised optimal restraint from 31% to 43%; a Shoalhaven pilot (31% Aboriginal children) gave an adjusted odds ratio of 2.06 (1.09–3.90); a two-service Aboriginal community controlled health pilot found the approach acceptable, with impact unmeasured [47]. First Nations children aged 0–7 are 86 of 2,220 admissions and have not risen, so this protects children but does not move the headline rate. Path hazard audits (M5) have no measured effect; the case rests on falls being 44–45% of older-cyclist admissions, and the ask is to do it with a before-and-after evaluation.

**M8. Licensing support and fine and suspension reform.** The evidence concerns licences, not injuries. Driving Change (NSW) was led by The George Institute with 12 partner organisations, some of which are not Aboriginal community-controlled organisations, in 4 urban and 7 regional communities; supervised practice raised the odds of gaining a licence (odds ratio 2.4; 1.9–3.1), in a process evaluation with no comparison group and no offence or crash outcome [49]. DriveSafe NT Remote was run by the Northern Territory Government: learner licences rose 24% at intervention sites against 13% elsewhere [60], and the National Road Safety Action Plan reports 9,259 learner and 2,722 provisional licences since 2012 in 74 remote communities (cumulative government-reported counts) [61]. On the Right Track in South Australia is run by the state Department for Infrastructure and Transport, with Aboriginal staff, and awarded 528 learner permits and 155 provisional licences from 2017 to 2021; its independent evaluation found crash reduction "challenging" to quantify and offence data of insufficient quality [62]. An Austroads report on licensing programmes is a policy report [63]. The Australian Law Reform Commission recommends hardship discretion and work-and-development orders in place of suspension for fine default (Recommendation 12-2) [64]; New South Wales disqualification reform cut disqualification length but did not meaningfully change unauthorised-driving reoffending [65]. None of the cited programmes is both Aboriginal community-controlled and evaluated for injuries. Community-controlled delivery is recommended as the direction, because Closing the Gap and the National Road Safety Strategy make partnership and community control a principle; that is an evidence-informed principle and not a finding of the evaluations cited.

**E1. Measure serious injury and exposure.** The Government's own response states that no national data source reports the agreed measure of serious injury [5]. Austroads Stage 2 linked seven jurisdictions (not Western Australia) and found linked estimates about 9% lower than hospital-only counts [12]. Without a national linked police–hospital–death series, kilometres travelled, cycling counts, separate e-bike codes, Indigenous status in crash data and notes on state admission rules, four questions stay open: admission practice in Queensland, Tasmania and the Northern Territory (chapter 1), older-rider exposure (chapters 2 and 4), the e-bike share of the rise, and First Nations programme outcomes (chapter 5). The strategy has no First Nations numeric target; a baseline of First Nations fatalities was due in late 2025 [61]. The cost is low, the time 2–5 years.

### 4.3 Equity

The ranking weights equity explicitly, and three equity findings shape the platform. First, the burden falls unevenly on older people (cyclists 65+, pedestrians 75+), on residents of remote areas (where single-vehicle crashes, distance and road environment raise risk) and on First Nations people (a recorded rate about 1.5 times that of non-Indigenous people in 2021). Second, several of the most effective measures (Safe System roads, speed management, post-crash care) deliver their largest gains outside the cities, but standard appraisal methods undervalue them [56]. Third, vehicle-based measures reach lower-income households last, and cameras impose fines whose burden is regressive.

For First Nations people the report adopts self-determination and community control as organising principles, consistent with Priority Reform One of the National Agreement on Closing the Gap, which the National Road Safety Strategy cites [1,61]. Programmes should be designed and run with Aboriginal community-controlled organisations, evaluated for injuries and not only for licences, and funded on terms that allow community organisations to hold the data. We describe the causes as structural: distance from services, road environment, access to licensing, vehicles and the legal system's treatment of licence offences. We make no claim about the behaviour of any group. The evidence on community-controlled delivery is thin; where programmes are government-run (DriveSafe NT Remote, On the Right Track) we say so.

### 4.4 Implications for the data story

The website can make claims at the strength of the evidence above, and several of its current claims need correction. What it can say: most of the rise in admissions is more people; riders supply three-quarters of it; older cyclists' per-person rates rose about 80–90%; pedestrians are 1 in 14 admissions but 1 in 4 in-hospital deaths (1 in 7 of all road deaths); the cyclist rise in 2020 was mostly falls; on recorded rates First Nations people were hospitalised at a rate about 1.5 times that of non-Indigenous people in 2021; and counting rules in Victoria and NSW hide part of the rise.

What it cannot say: that ageing or "cars becoming more survivable" explains the rise; that older-cyclist admissions "more than doubled even after accounting for an ageing population" (counts more than doubled; per-person rates rose about 84%); that fatality risk "exceeds 80% at 50 km/h" (about 29%); that pedestrian AEB should be mandated (it is mandated); that cycle tracks cut risk "by 89%" without the qualifiers on route segment and comparison street; that any lever is "proven" for these injuries; that Aboriginal community-controlled licensing programmes were evaluated (the cited programmes were run by The George Institute with partners and by governments, and measured licences, not injuries); that a third of April 2020's fall is "crashes avoided" (70–92% is shared with other hospital activity); that quieter streets do not protect "novice riders on unprotected streets" (no field supports it); or that the First Nations rate was "level" in 2011 as a statement about true risk (it depends on the denominator, and should be labelled "recorded"). The claim "the road toll is falling" is out of date: deaths rose from 1,129 in 2021 to 1,306 in 2025, according to an advocacy summary of the strategy's mid-term review [66] that should be confirmed in the ARDD, so the safe wording is that the toll fell between 2011 and 2021. The 30% serious-injury target should be labelled interim.

---

## 5 Limitations

1. **No exposure data.** Rates are per person, not per trip or kilometre, so more riding cannot be separated from riskier riding (chapters 1, 2 and 4).
2. **Admission practice in Queensland, Tasmania and the Northern Territory is unresolved.** No admission-policy change was documented; short-stay data and linked records would settle it.
3. **E-bikes cannot be identified** in the 2011–21 hospital data, and the claim that they are coded as motorcycles could not be confirmed, so it is not used.
4. **Off-road crashes are outside scope.** Non-traffic crashes rose 21% in 2020 with no road-user split; this may hide part of the riding injury.
5. **Hospital-only counts.** Linked data are about 9% lower in seven jurisdictions, so duplicates and transfers may inflate counts [12].
6. **First Nations identification after 2011–12.** No national completeness estimate exists after 2011–12, so the correction factor remains a hypothesis. The workbook is national, so the NT, WA, SA against NSW, Vic, Qld comparison could not be made.
7. **Aggregated data.** Cells give no variance for stays; one-way tables prevent cross-tabulation (for example, First Nations motorcyclists by age); p-values assume independence; residence replaces crash location; in-hospital deaths are incomplete for 2020–21.
8. **Pedestrian severity drivers.** BITRE has no speed, vehicle type or road type, so SUV effects, crossing times and heavy-vehicle vision rules cannot be tested.
9. **No injury outcomes for programmes.** No evaluation links licensing, restraint, path or pop-up programmes to injuries.
10. **Sources.** Some agency documents were read through web-archive copies or as abstracts. Several overseas effect sizes are observational or from different settings, and the Toronto result is not significantly different from comparators. The ADR 98/01 reading of "all vehicles" and the licences of the BITRE and ARDD files should be confirmed. One source (the 2025 death count) is from an advocacy summary.
11. **Scoring.** The 1–3 ranking scores are analyst judgement, and effect sizes are not additive.

## 6 Future work and data needed

The data needed to settle the open questions are specific: annual national participation and distance data, with a 65+ breakdown; state admission rules for 2011–21 and counts of 0–1 day stays by year; AIHW and national coding guidance for e-bikes, including the new codes from 2026; a BITRE road-user split for non-traffic crashes; a new AIHW update of Indigenous identification completeness, with state-level First Nations counts and not-stated counts; a BITRE or AIHW data request for First Nations motorcyclists by age, remoteness and state; linked police, hospital and licence data with vehicle and speed fields; and funded evaluation designs that measure crashes and injuries, not only licences, for community-controlled licensing, restraint, path and pop-up programmes. A national linked serious-injury series (E1) would resolve most of these at once.

---

## 7 Conclusion

Between 2011 and 2021 road deaths fell while hospital admissions rose 16.1%, with a flat per-person rate. Most of the rise is population growth. Ageing and avoided deaths do not explain it. Cyclists and motorcyclists supply three-quarters of the rise, older cyclists' per-person rates rose about 84%, and pedestrians die in hospital 2.3 to 4.7 times as often as other road users, with speed the best-evidenced cause. In 2020 much of the April fall was hospital-wide, and the cyclist rise was mostly falls. For First Nations people the recorded rate rose from about parity to about 1.5 times the non-Indigenous rate; age does not explain this, and between 57% and 76% of the rise in counts survives population and identification corrections.

The measures with the best evidence are lower speeds with physical calming, Safe System road upgrades, sustained camera enforcement and faster uptake of pedestrian-detecting braking (already mandated). A national count of serious injury, with exposure, e-bike and Indigenous status, is the enabler on which evaluation of everything else depends. For First Nations people the evidence supports funding community-controlled licensing and road-safety programmes with independent evaluation of injuries, as a direction grounded in self-determination, and not as a measure whose injury effect has been shown. Several causes (exposure, e-bikes, admission practice in three jurisdictions, the First Nations motorcyclist rise) remain unresolved with current data, and this report states them as open.

---

## References

Numbered in order of first citation. "DC" and "CC" refer to the project research files listed in Appendix B.

1. Commonwealth of Australia. National Road Safety Strategy 2021–30. https://www.roadsafety.gov.au/sites/default/files/documents/National-Road-Safety-Strategy-2021-30.pdf
2. BITRE. Australian Road Deaths Database (ARDD), fatalities, October 2023 extract. Canberra: Bureau of Infrastructure and Transport Research Economics. https://data.gov.au/data/dataset/australian-road-deaths-database
3. Team Shu research office. Data checks on the BITRE hospitalised-injury data, Part 1 (chapters 1–4, including Check 3b, state per-person rates) and Part 2 (chapter 5). 2 December 2026. `report/research/DATA_CHECKS.md`; scripts `processing/research_checks/data_checks.py` and `processing/research_checks/data_checks_ch5.py`.
4. BITRE. Hospitalised injury data (national and state workbooks) and Data Dictionary, September 2023. https://bitre.gov.au/sites/default/files/documents/hospitalised-injury-data-dictionary-september-2023.pdf (source register: `data/supplementary/SOURCES.md`).
5. Australian Government. Response to the Joint Select Committee on Road Safety report, Improving road safety. https://www.infrastructure.gov.au/department/media/publications/australian-government-response-joint-select-committee-road-safety-report-improving-road-safety
6. International Transport Forum. Australia road safety country profile 2024. https://www.itf-oecd.org/sites/default/files/australia-road-safety.pdf
7. BITRE. First Nations hospitalised injuries from road crashes 2011–2021 (workbook), 2023. https://www.bitre.gov.au/publications/ongoing/hospitalised-injury
8. Australian Bureau of Statistics. National, state and territory population (estimated resident population); Estimates and projections, Aboriginal and Torres Strait Islander Australians (back-cast 806,090 / 898,515 / 983,709). https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/estimates-and-projections-aboriginal-and-torres-strait-islander-australians/latest-release
9. Team Shu. Validation of the KNIME workflow, 27 November 2026. `processing/VALIDATION.md`.
10. Team Shu research office. Citation check for research chapters 1 to 4, 2 December 2026. `report/research/CITATION_CHECK.md`.
11. Team Shu research office. Citation check: Chapter 5 (First Nations), 2 December 2026. `report/research/CITATION_CHECK_CH5.md`.
12. Austroads. National Approach to Measuring Non-fatal Crash Outcomes, Stage 2. AP-R694-23. https://austroads.gov.au/publications/road-safety/ap-r694-23
13. Cameron PA, et al. Statewide system of trauma care in Victoria: effect on patient survival. Med J Aust 2008;189(10). https://www.mja.com.au/journal/2008/189/10/statewide-system-trauma-care-victoria-effect-patient-survival
14. Beck B, et al. Road safety: serious injuries remain a major unsolved problem. Med J Aust 2017;207(6):244–9. doi:10.5694/mja17.00015
15. Transport for NSW. Serious injuries (mid-2017 emergency-department-only change). https://www.transport.nsw.gov.au/roadsafety/statistics/serious-injuries
16. Queensland Health. Emergency department short term treatment areas, QH-GDL-352:2022. https://www.health.qld.gov.au/system-governance/policies-standards/guidelines/emergency-dept-short-term
17. Tasmania Department of State Growth. Annual serious injuries 2011 and 2021 (police-recorded). https://transport.tas.gov.au/__data/assets/pdf_file/0014/111164/Annual_Serious_Injuries_2011.PDF and https://transport.tas.gov.au/__data/assets/pdf_file/0004/417415/Annual_Serious_Injuries_2021.PDF; Northern Territory Government. NT road crash statistical summary 2019. https://roadsafety.nt.gov.au/__data/assets/pdf_file/0007/786193/nt-road-crash-statistical-summary-2019-09012020-1.pdf; Queensland Department of Transport and Main Roads, weekly road crash report, 31 December 2021, Table 7 (police series; each with its own definitions).
18. Munro C. National Cycling Participation Survey 2019. Austroads; 2019. https://austroads.gov.au/publications/active-travel/ap-c91-19
19. The Latz Report. Our first look at six years of e-bike import data; and: It's official: 2020/21 was a record year for bicycle imports (trade sources). https://thelatzreport.com.au/news/trade/our-first-look-at-six-years-of-e-bike-import-data/
20. Australian Institute of Health and Welfare. Pedal cyclist injury deaths and hospitalisations 1999–00 to 2015–16. 2019. https://www.aihw.gov.au/reports/injury/pedal-cyclist-injury-deaths-hospitalisations
21. De Rome L, et al. Bicycle crashes in different riding environments in the Australian Capital Territory. Traffic Inj Prev 2014;15(1):81–8. doi:10.1080/15389588.2013.781591
22. Hussain Q, et al. Impact speed and pedestrian fatality: systematic review and meta-analysis. Accid Anal Prev 2019. doi:10.1016/j.aap.2019.05.033
23. Robinson E, et al. SUVs and light trucks and pedestrian and cyclist injury. Inj Prev 2026. doi:10.1136/ip-2024-045613 (abstract).
24. Main Roads Western Australia. Guidelines for pedestrian crossing facilities at traffic signals, section 6.1.2, January 2026. https://www.mainroads.wa.gov.au/globalassets/technical-commercial/technical-library/road-and-traffic-engineering/traffic-management/traffic-signals/guidelines-for-pedestrian-crossing-facilities-at-traffic-signals-v2.pdf
25. ARRB for ADVI. Impact of COVID-19 on fatal crashes in Australia. 2020. https://www.ntro.org.au/journal-of-integrated-mobility-articles/impact-of-covid-19-on-fatal-crashes-in-australia
26. Soltani A, et al. Road crashes in Adelaide and COVID-19. J Transp Health 2023. doi:10.1016/j.jth.2023.101581 (abstract).
27. Australian Institute of Health and Welfare. Hospital activity during early COVID-19 (2021); COVID-19 restrictions led to fewer sports injury hospitalisations (2022). https://www.aihw.gov.au/news-media/media-releases/2021/march/covid-19-restrictions-led-to-fewer-sports-injury-h
28. D'Elia A, Newstead S, Petering S. Impact of COVID-19 on Victorian road safety. MUARC Report 366. doi:10.26180/23552010.v1 (abstract).
29. Municipal Association of Victoria. Pop-up Bike Lanes Program: reflections and lessons learned. July 2023. https://www.mav.asn.au/__data/assets/pdf_file/0006/32829/PUBL-DTP-MAV-Pop-up-Bike-Lanes-Program-reflections-and-Lessons-Learned-Jul-2023.pdf
30. Australian Institute of Health and Welfare. Indigenous identification in hospital separations: quality report (88%, 2011–12, public hospitals); and HSE 85 (89%, 2007–08). https://www.aihw.gov.au/reports/indigenous-australians/indigenous-identification-in-hospital-separations/summary
31. Australian Bureau of Statistics. Understanding change in counts of Aboriginal and Torres Strait Islander Australians: Census. https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/census-population-and-housing-understanding-increase-aboriginal-and-torres-strait-islander-counts/latest-release
32. Australian Institute of Health and Welfare. Injury of Aboriginal and Torres Strait Islander people due to transport, 2010–11 to 2014–15. 2019. https://www.aihw.gov.au/reports/injury/injury-indigenous-aus-transport-2010-11-2014-15/summary
33. Falster MO, et al. Geography and Aboriginality in road injury, NSW. Accid Anal Prev 2013;54:32–8. doi:10.1016/j.aap.2013.01.015
34. AIHW and National Indigenous Australians Agency. Indigenous Health Performance Framework, Measure 2.13 Transport. https://www.indigenoushpf.gov.au/Measures/2-13-Transport
35. Cullen P, et al. Driver licensing for Aboriginal people: systematic review. Int J Equity Health 2016. doi:10.1186/s12939-016-0422-9
36. Edmonston C, et al. Int J Environ Res Public Health 2020;17:1467. doi:10.3390/ijerph17051467; Pammer K, et al. Int J Environ Res Public Health 2021;18:2446. doi:10.3390/ijerph18052446
37. Monash University Accident Research Centre. Pedestrian safety gets a boost from 40km/h speed limits. 2 April 2026. https://www.monash.edu/muarc/news-and-events/articles/pedestrian-safety-gets-a-boost-from-40kmh-speed-limits
38. Elvik R. Road safety effects of roundabouts: meta-analysis. Accid Anal Prev 2017. doi:10.1016/j.aap.2016.12.018
39. Meuleners LB, et al. Sealed shoulders and edge lines, Albany Highway. Traffic Inj Prev 2011. doi:10.1080/15389588.2010.537001; Curtin-Monash Accident Research Centre. Evaluation of the rural run-off-road crash program, Western Australia (preliminary). 2016. https://wa.gov.au/government/publications/evaluation-of-the-effectiveness-and-cost-effectiveness-of-rural-run-road-crash-program-western-australia
40. Wilson C, et al. Speed cameras for the prevention of road traffic injuries and deaths. Cochrane Database Syst Rev 2010. CD004607. doi:10.1002/14651858.CD004607.pub4
41. Teschke K, et al. Route infrastructure and the risk of injuries to bicyclists. Am J Public Health 2012;102(12):2336–43. doi:10.2105/AJPH.2012.300762
42. Mulvaney CA, et al. Cycling infrastructure for reducing cycling injuries. Cochrane Database Syst Rev 2015. CD010415. doi:10.1002/14651858.CD010415.pub2
43. NZ Transport Agency. Pedestrian network guidance: safety benefits (reproduces Austroads AP-R625-20 crash reduction factors). https://nzta.govt.nz/walking-cycling-and-public-transport/walking/walking-standards-and-guidelines/pedestrian-network-guidance/design/crossings/introduction/safe-system-and-safety-benefits/
44. Vehicle Standards ADR 98/00 and ADR 98/01 (F2021L01518, F2021L01519), legislation.gov.au; ANCAP. AEB ADR release, 10 November 2021. https://www.ancap.com.au/media-and-gallery/releases/aeb-adr
45. Department of Infrastructure. Reducing Trauma from Light Vehicles: Autonomous Emergency Braking, Final Regulation Impact Statement. July 2021. https://legislation.gov.au/F2021L01518/asmade/2021-11-05/supportingmaterial1/original/pdf
46. Cicchino JB. Pedestrian AEB and crash risk (US police-reported data). Accid Anal Prev 2022. doi:10.1016/j.aap.2022.106686
47. Keay L, et al. Am J Public Health 2012. doi:10.2105/ajph.2012.301030; Hunter K, et al. Traffic Inj Prev 2014. doi:10.1080/15389588.2013.833328; Keay L, et al. Pilot Feasibility Stud 2018. doi:10.1186/s40814-018-0351-z
48. Sherrington C, et al. Exercise for preventing falls in older people living in the community. Cochrane Database Syst Rev 2019. CD012424. doi:10.1002/14651858.CD012424.pub2
49. Cullen P, et al. Driving Change evaluation. Health Promot Int 2018. doi:10.1093/heapro/dax036; Porykali B, et al. BMC Public Health 2021. doi:10.1186/s12889-021-12218-1
50. Stephan K, Lawrence B, Newstead S. Effectiveness of 40 km/h speed limits in reducing crashes on Melbourne roads with strip shopping. ACRS; 2019. https://archive.acrs.org.au/article/effectiveness-of-40-km-h-speed-limits-in-reducing-crashes-on-melbourne-roads-with-strip-shopping-and-factors-influencing-effectiveness
51. Grundy C, et al. Effect of 20 mph traffic speed zones on road injuries in London. BMJ 2009;339:b4469. doi:10.1136/bmj.b4469
52. Fridman L, et al. 30 km/h speed limit, Toronto. BMC Public Health 2020;20:56. doi:10.1186/s12889-019-8139-5
53. Lawrence B, et al. Evaluation of the 30 km/h speed limit trial in the City of Yarra. Traffic Inj Prev 2020;21(S1):S96–101. https://research.monash.edu/en/publications/evaluation-of-the-30kmh-speed-limit-trial-in-the-city-of-yarra-me/
54. Austroads. AusRAP FAQs. https://austroads.gov.au/safety-and-design/road-safety/ausrap/ausrap-faqs
55. University of Southern Queensland. Thesis on narrow-median wire rope barriers. https://sear.unisq.edu.au/40644/
56. BITRE. Assessment of road improvements in remote and regional areas. Research Report 158. 2025. https://www.bitre.gov.au/publications/2025/assessment-road-improvements-remote-and-regional-areas
57. Vehicle Standard ADR 107/00 (Emergency Lane Keeping) 2026, https://www.legislation.gov.au/F2026L00278/asmade/interactions; Australian Automotive Aftermarket and industry body AFMA. Lane keep assist to become mandatory on new Australian vehicles. https://afma.org.au/lane-keep-assist-to-become-mandatory-on-new-australian-vehicles/ (industry body; dates 2028 and 2029)
58. Brameld K, Meuleners L. Aboriginal Road Safety: review, Western Australia. 2018. https://wa.gov.au/system/files/2021-08/AboriginalRoadSafetyReviewIssuesInitiativeNeedsWPhase1_1.PDF
59. Richmond SA, et al. Bicycle skills training for children: systematic review. Inj Prev 2014;20(3):191–5. doi:10.1136/injuryprev-2013-040933
60. Cullen P, et al. DriveSafe NT Remote process evaluation. J Transp Health 2017;4:81–9. doi:10.1016/j.jth.2016.07.004
61. National Road Safety Action Plan 2023–25 and NRSS First Nations fact sheet. https://www.roadsafety.gov.au/sites/default/files/documents/National%20Road%20Safety%20Action%20Plan%202023-25_0.pdf
62. South Australian Department for Infrastructure and Transport. On the Right Track evaluation report 2022/23 (The Story Catchers). https://dit.sa.gov.au/ontherighttrack/remote/evaluation_report_and_video
63. Austroads. Improving driver licensing programs for Indigenous road users. AP-R594-19. 2019. https://austroads.com.au/publications/registration-and-licensing/ap-r594-19
64. Australian Law Reform Commission. Pathways to Justice, Report 133, chapter 12 (Recommendation 12-2). 2017. https://www.alrc.gov.au/publication/pathways-to-justice-inquiry-into-the-incarceration-rate-of-aboriginal-and-torres-strait-islander-peoples-alrc-report-133/12-fines-and-driver-licences/increase-the-efficacy-of-fine-regimes-2/
65. Klauzner I. Impact of driver licence disqualification reforms. BOCSAR Crime and Justice Bulletin 243. 2021. https://bocsar.nsw.gov.au/content/dam/dcj/bocsar/documents/publications/cjb/cjb201-250/cjb243-report-impact-of-driver-licence-disqualification-reforms-2021.pdf
66. Australasian College of Road Safety. NRSS mid-term review must be a turning point for Australia's road safety strategy (deaths 1,129 in 2021 to 1,306 in 2025; advocacy source). https://acrs.org.au/nrss-mid-term-review-must-be-a-turning-point-for-australias-road-safety-strategy/

---

## Appendix A. Evidence grade definitions

| Grade | Definition |
|---|---|
| A | Systematic review or meta-analysis, or several high-quality controlled or quasi-experimental studies in agreement |
| B | One strong controlled or quasi-experimental study, or consistent robust observational evidence |
| C | Descriptive or observational data, government or agency reports, expert consensus |
| D | Plausible mechanism with little direct evidence; labelled as a hypothesis |

Confidence combines the grade with the fit to our own data: **strong** (several consistent lines of evidence, including our data), **moderate** (good mechanism, partly supported), **weak** (mostly contradicted or minor), **unproven** (plausible, untested). Citation rule: only references opened and the cited claim read were used in sections 2, 4 and 5; items seen only as snippets were excluded.

## Appendix B. Supplementary research files

All in `report/research/` unless stated.

| File | Content |
|---|---|
| `ch1_national_paradox.md` | Chapter 1 causes and countermeasures |
| `ch2_older_riders.md` | Chapter 2 causes and countermeasures |
| `ch3_pedestrian_severity.md` | Chapter 3 causes and countermeasures |
| `ch4_lockdown.md` | Chapter 4 causes and countermeasures |
| `ch5_first_nations.md` | Chapter 5 causes and countermeasures |
| `DATA_CHECKS.md` | Own statistical checks, Part 1 (chapters 1–4) and Part 2 (chapter 5); scripts in `processing/research_checks/` |
| `CITATION_CHECK.md`, `CITATION_CHECK_CH5.md` | Verification of every reference |
| `SYNTHESIS.md` | Cross-chapter synthesis, ranked platform, corrections, consolidated references |
| `RESEARCH_PLAN.md` | Aims, method, evidence grades, status log |
| `processing/VALIDATION.md`; `data/supplementary/SOURCES.md` | Pipeline validation; data sources and licences |

