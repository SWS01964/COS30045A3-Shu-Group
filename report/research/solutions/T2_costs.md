# T2. What the hospitalised road-injury toll costs, and what the measures cost and return

*Project: Beyond the Road Toll (COS30045 A3). Subtask T2 of `SOLUTIONS_PLAN.md`. Numbers come from `T2_costs_calc.py` (CSV in `out/t2_*.csv`). All scenario dollars are illustrative, not forecasts. Reference tags: [V] = opened and number read in the source; [S] = seen only in a search snippet or abstract.*

## 0. Summary

In a typical year (2017-19) 39,598 people were admitted after a traffic crash. **Hospital cost:** about $0.56 to 0.61 billion a year (IHACPA public-hospital cost per patient day, 2023-24 dollars); about $1.6 billion if the broader BITRE "medical-related" cost is used (2020 dollars; includes medical and paramedical care). **Social cost:** about $9.5 billion a year (BITRE, $241,100 per hospitalised injury, 2020 dollars; about $11.9 billion in 2025 dollars). The 197.7 in-hospital deaths add $0.6 to 1.2 billion if valued separately. The sums are not additive: hospital cost is part of social cost. Scenario savings are small beside the toll: a quarter-reach rural upgrade (M2) averts about $47 to 134 million of social cost a year. Caveats: public hospitals only, mixed price years, one costing study.

## 1. Hospital cost of the toll

**Unit costs found.**
- IHACPA NHCDC 2023-24 (public hospitals, admitted acute): $6,415 per separation, average stay 2.41 days; overnight stays $13,126 at 4.5 days. [V] R3, Table 9 (page 17).
- Derived cost per patient day: $6,415 / 2.41 = $2,662 (all acute); $13,126 / 4.5 = $2,917 (overnight). My arithmetic.
- National Efficient Price: $6,032 per NWAU in 2023-24 and $6,465 in 2024-25. [S] (IHACPA search snippets). Not used: NWAU weights for road injury were not found.
- BITRE/ANU: medical-related cost $39,800 per hospitalised injury, 2020 dollars. It covers hospital, medical and paramedical costs, from Victorian TAC claims. [V] R1, section 2.5.1 and section 4.3.4.
- Older Australian values: ATAP lists hospital in-patient cost of $11,026 per serious-injury person, June 2013 dollars, scaled up from 1996 values. [V] R4, Table 13. Dated; context only.
- NSW trauma centres: average $10,603 and median $4,628 per patient (all trauma, not road only; price year not stated in the abstract); trauma centres averaged $134 per bed day above AR-DRG costs. [V] R5 (abstract).
- No Australian peer-reviewed estimate of hospital cost per road-crash admission was found.

**Annual hospital cost of the typical year** (39,598 admissions, 210,074 bed days, mean stay 5.31 days).

| Method | Unit cost | Annual cost, native dollars | In 2025-Q4 dollars (ABS CPI) |
|---|---|---|---|
| A1. Bed days x all-acute cost per day | $2,662 | $559m (2023-24) | $590m |
| A2. Bed days x overnight cost per day | $2,917 | $613m (2023-24) | $647m |
| B1. Admissions x overnight average | $13,126 | $520m (2023-24) | $549m |
| B2. Admissions x all-acute average (floor; includes same-day) | $6,415 | $254m (2023-24) | $268m |
| C. Admissions x BITRE medical-related | $39,800 | $1,576m (2020) | $1,961m |

Reading it:
- A1 and A2 give the best hospital-only range: **$0.56 to 0.61 billion** (2023-24). B1 is lower because road-injury stays (5.3 days) are longer than the overnight average (4.5). B2 is too low for this group.
- C is wider than hospital care. It includes medical and paramedical costs and long-run payments, and TAC claims favour compensable, more serious cases.
- Inflation: ABS CPI All groups, eight-capital index (quarterly). Calendar 2020 average 80.63, FY2023-24 average 95.07, 2025-Q4 100.32. Factors x1.244 and x1.055. [V] R19. A health price index would differ.
- Public hospitals only. Private hospitals treat some road-crash patients, so true cost is higher.

## 2. Social cost of the toll

**BITRE/ANU (2022; data 2016-20; 2020 dollars) [V] R1.**
- National social cost: $27.0 billion a year (range $22.2 to 30.3 billion), hybrid human capital. Willingness to pay (WTP) raises the total 2% to $27.6 billion. ("At a glance", page 4.)
- Per hospitalised injury: about $241,100, including disability costs. Per fatality: about $2.9 million. Per non-hospitalised injury: about $26,000. (page 4.)
- Hospitalised injury total: $9,351 million (Table 4.42): MAIS3+ with profound disability $4,587m, MAIS3+ moderate $2,987m, MAIS 1-2 $1,777m (Table 4.41). About 38,794 admitted a year (1,098 + 2,721 + 34,975, Table 4.39).
- Method difference: WTP values a fatality 106 to 224% higher than hybrid human capital, but severe disabling injuries 35 to 63% lower (page 18).

**Our typical year.**
- Admissions x $241,100 = **$9.5 billion** (2020 dollars), or **$11.9 billion** in 2025-Q4 dollars.
- WTP-style sensitivity (my arithmetic): apply the 35 to 63% reduction to the two MAIS3+ groups only, leave MAIS 1-2 unchanged. Per injury $118,000 to $172,700, so $4.7 to 6.8 billion (2020) or $5.8 to 8.5 billion (2025). This is an assumption, not a BITRE figure.
- The Australian Government VSL is $5.9 million ($5.87 million), 2025 dollars, WTP-based; VLY $253,000; injuries can be valued as VLY x AIHW disability weight. [V] R2 (page 1, 3, 4). No per-injury value is given.

**Deaths and double counting.**
- Admissions in T1 exclude in-hospital deaths (cases minus deaths), and so does BITRE's "hospitalised injury". So admissions x $241,100 has no deaths in it.
- The 197.7 in-hospital deaths a year are about 16.7% of BITRE's 1,187 road deaths a year (2016-20). They are already inside BITRE's $3.5 billion fatality total. Do not add them to that total.
- Valued on their own: 197.7 x $2.9m = **$573m** (2020; $713m in 2025 dollars); 197.7 x $5.87m = **$1,160m** (2025). Use one value, and only when quoting our dataset alone.
- Advocacy figures (AAA) were not used.

## 3. Unit costs of measures (Australia unless stated)

| Measure | Cost | Setting, year | Source |
|---|---|---|---|
| Roundabout, install (single lane) | $250,000; $267,120 (with lighting) | Perth metro Black Spot approved costs, 2023-24 | [V] R7 |
| Roundabout, two-lane with approach deflection and cycle bypass | $1,350,000 | Perth, 2023-24 | [V] R7 |
| Roundabout bands | Mini: $100k to 500k. 1-lane or signals converted: $1m to 2m. 2-lane or turbo: over $2m | WA Main Roads guide, per intersection, Dec 2021 | [V] R6 s8.20 |
| Roundabout, NSW example | $2.6m (incl. $2m federal) | Broulee Road, NSW | [S] R20 |
| Raised intersection plateau, all approaches, plus signals and lighting | $1,268,800 | Perth, 2023-24 | [V] R7 |
| Speed plateaus on 0.7 km and 0.9 km sections (with lighting for one) | $300,000; $190,000 | Perth, 2023-24 | [V] R7 |
| Traffic calming, 690 m | $650,000 | Perth, 2023-24 | [V] R7 |
| Wombat or raised crossing | Grants of $28,073 to $100,000 per project (grant, not full cost) | Vic councils, TAC 2023 | [V] R10 |
| Wombat crossing, Adelaide main street | $730,000 estimate | Adelaide, 2024 | [S] R21 |
| Pedestrian refuge or kerb extension | $100k to 500k band, per intersection | WA guide s8.23, 2021 | [V] R6 |
| Refuges plus calming and a mini-roundabout, one street | $300,000 | Perth, 2023-24 | [V] R7 |
| Protected on-road cycleway | $0.5m to 2.5m per km (P50, by complexity) | Victoria, 2025 | [V] R8 Table 1 |
| Shared or separated off-road path | $0.5m to 2.0m per km | Victoria, 2025 | [V] R8 Table 1 |
| Cycleway examples | Cairns Northern: 4.6 km, $2m (2015); Veloway 1 Stage D: 1.4 km, $24m (three bridges) | Qld | [V] R15, R17 |
| Sealed shoulder only (0.5 to 1.5 m) | $100k to 500k per km | WA guide s8.7, 2021 | [V] R6 |
| Widen and seal shoulder | $500k to 1m per km (0.5 m widening); $1m to 2m per km (1 to 2 m) | WA guide s8.7 | [V] R6 |
| Audible edge lines | Under $100k per km | WA guide s8.1 | [V] R6 |
| Flexible or semi-rigid barrier | $100k to 500k per km (roadside); rigid $500k to 1m per km | WA guide s8.4, s8.6 (the median barrier page labels flexible both ways) | [V] R6 |
| Vic Top 20 corridor programme (barriers, rumble strips, roundabouts) | $550.2m for about 1,700 km, or about $0.32m per km (my division) | Victoria, to April 2020, 22% over budget | [V] R9 |
| Fixed speed camera | $225,000 excl. GST (no signage) | ACT, 2012 | [V] R11 |
| Mobile speed camera unit | $24,000 excl. GST | ACT, 2012 | [V] R11 |
| Point-to-point, first installation | $475,000 plus $2,200 a month | ACT, 2012 | [V] R11 |
| Speed limit reduction (signs only) | Under $100,000 band | WA guide s8.12 | [V] R6 |
| Area-wide 30 or 40 km/h with calming | No unit cost found. Use the calming rows above | | not found |
| AEB mandate (vehicle) | $500 to 800 per vehicle to business; programme cost $1,592m over 35 years | National RIS | [V] R12 |

Notes: WA bands are indicative price ranges from an agency guide, not tender prices. The guide's "Low" band for speed cameras (under $100k) does not match the ACT 2012 camera costs; the guide excludes enforcement operations. Council and state costs vary with utilities, lighting and traffic management. No price-year adjustment is made to unit costs.

## 4. Benefit-cost ratios

| Measure | BCR | Setting | Method | Source | Grade |
|---|---|---|---|---|---|
| M1 area-wide 40 km/h | 13 | Melbourne strip shopping, 40 km/h | Crash savings; method as in source | Stephan et al 2019 (SYNTHESIS ref 22) | C ([S] here; not re-opened in T2) |
| M1 speed limit cuts | All 12 scenarios above 1 (no single value) | Mostly urban speed reductions, hypothetical | CBA; benefits include pedestrian mobility; costs are travel time | Austroads AP-R754-26, Feb 2026 [V] R14 | C |
| M2 run-off-road programme | 2.1; NPV $100.2m | WA, about 1,000 km shoulders and edge lines, 2012-15 | Treated sites, before-after, preliminary | [V] R13 | B |
| M2 shoulder seal plus guard fence | 6.7 | South Australia, all sites | Before-after, casualty crash costs fell from $6.24m to $2.11m a year | TRID 1149325 [S] R22 | C |
| M2 AusRAP Princes Highway | 1.53 (best of five scenarios) | NSW highway upgrades | Modelled star-rating scenarios | NSW case study [S] R23 | C |
| M2 Vic barriers | Minimum 1.5 required; some projects 0.4, 0.7, 1.1 | Victoria SSRIP | Planned BCRs; audit found crash factors may be overstated | [V] R9 | C |
| M2 and M7 Black Spot (mix incl. roundabouts, crossings) | 7.7 (3% discount); 4.7 (7%) | National programme, 1,599 projects | Crash savings at treated sites | BITRE Report 126 [S] R24 | C |
| M3 speed enforcement package | At least 10 | WA, annual cost about $18.6m | Modelled package | MUARC Report 270, 2006 [S] R25 | C |
| M4 Cairns Northern Cycleway | 7.4 (7%) | Qld, 4.6 km | Full CBA (health, travel time, safety), 2013 prices | [V] R15 | C |
| M4 David Low Way bicycle lanes | 4.3 (7%) | Qld | Full CBA; cost uncertain | [V] R16 | C |
| M4 Veloway 1 Stage D | 0.4 (7%) | Qld, 1.4 km, $24m | Full CBA | [V] R17 | C |
| M6 AEB mandate | 1.7 (likely) to 2.1 (best), 7% discount | Light vehicles, 35 years | Modelled; 582 lives, 20,524 serious injuries | [V] R12 | C |
| M9 trauma service | $7,600 per life year gained (95% CI $5,524 to 19,333), 2012 dollars | One Melbourne major trauma centre | Cost per life year, road trauma | Dinh et al 2016 [V] R18 | C |
| M11 booster seats | 9.4 (US dollars) | US, not Australian | Cost-outcome | MJA 2008 snippet [S] R26 | D |
| M5, M8, M10 | None found | | | | |

Method notes: cycleway BCRs include health and travel-time benefits, so they are not crash-only. WA, SA and Black Spot values are crash-saving based. Discount rates differ (3%, 7%).

## 5. Illustrative costs averted per T1 scenario

Method (`T2_costs_calc.py`): T1 scenarios at 10%, 25% and 50% reach (full table `out/t2_scenarios_costs_averted.csv`). All dollars are 2025-Q4 and in millions a year.
- Hospital cost = bed days averted x $2,662 (low) or $2,917 (high), IHACPA 2023-24, CPI-adjusted.
- Medical-related = admissions averted x $39,800 (BITRE, 2020), CPI-adjusted.
- Social cost = admissions averted x $118,000 (low, WTP-style sensitivity) to $241,100 (high, BITRE central), CPI-adjusted.
- Deaths averted (T1, in-hospital only) valued separately at $2.9m (BITRE, adjusted to 2025) to $5.87m (OIA VSL). They are not in the social-cost column.

**25% reach**

| Scenario | Admissions averted | Bed days averted | Hospital cost ($m) | Medical-related ($m) | Social cost, admissions ($m) | Deaths averted (value, $m) |
|---|---|---|---|---|---|---|
| M1a urban calming | 123 to 178 | 1,006 to 1,453 | 2.8 to 4.5 | 6.1 to 8.8 | 18 to 53 | 2.2 (8 to 13) |
| M1b all pedestrians | 65 to 160 | 698 to 1,712 | 2.0 to 5.3 | 3.2 to 7.9 | 10 to 48 | 2.3 (8 to 14) |
| M2sv regional single-vehicle | 321 to 447 | 1,900 to 2,645 | 5.3 to 8.1 | 15.9 to 22.2 | 47 to 134 | 1.6 (6 to 10) |
| M2coll regional collisions | 312 | 2,026 | 5.7 to 6.2 | 15.4 | 46 to 94 | 3.6 (13 to 21) |
| M6a pedestrian AEB (US effect) | 172 | 1,768 | 5.0 to 5.6 | 8.5 | 25 to 53 | n/a |
| M7a pedestrians 65+ | 21 to 63 | 370 to 1,110 | 1.0 to 3.4 | 1.0 to 3.1 | 3 to 19 | n/a |
| M7b all pedestrians (not additive with M1b) | 101 to 303 | 1,079 to 3,237 | 3.0 to 10.0 | 5.0 to 15.0 | 15 to 91 | n/a |
| M10 cyclists 65+ (hypothetical) | 13 to 22 | 74 to 127 | 0.2 to 0.4 | 0.6 to 1.1 | 2 to 7 | n/a |

At 50% reach the figures roughly double (M2sv social cost $94 to 268 million; hospital cost $10.7 to 16.3 million). At 10% reach they are about 40% of the 25% rows.

Reading it:
- Hospital cost averted is a small slice of social cost, about 5% at the high end. Most of the value is lost earnings, household output and long-term care.
- Scenarios overlap and cannot be summed. M6a uses a US effect. M10 is hypothetical. M7 effects come from secondary Austroads crash factors.
- A social benefit of $47 to 134 million a year (M2sv, 25% reach) can be set against costs in section 3, for example 100 km of sealed shoulder at $0.1m to 2m per km. This is a scale check, not a BCR.

## 6. Caveats

- Price years differ: BITRE 2020 dollars; IHACPA 2023-24; OIA 2025; ACT cameras 2012; WA bands 2021. Only ABS CPI is used to move them. A health or wage index would give other values.
- Methods differ: BITRE uses hybrid human capital; OIA uses willingness to pay. The WTP sensitivity for injuries is my arithmetic and assumes the 35 to 63% cut applies to both MAIS3+ groups.
- BITRE medical-related costs come from Victorian TAC claims. IHACPA data are public hospitals and not specific to road injury. Admissions in T1 include private hospitals.
- One BITRE per-injury average is applied to all admissions. Pedestrians and older people have longer stays and probably higher costs.
- BCRs come from different settings, discount rates and scopes. Programme BCRs (Black Spot, WA) are not site-specific. Several are [S].
- Scenarios are illustrative, assume effects apply to all admissions in the reached group, and are not forecasts. Hospital costs averted may be saved only if capacity is released.
- Not found: Australian hospital cost per road-crash admission; unit costs for area-wide 30/40 km/h schemes; BCRs for M5, M8, M10.

## 7. References

- R1 [V] Steinhauser R, Lancsar E, et al. (ANU) for BITRE (Sept 2022). *Social Cost of Road Crashes*. https://www.bitre.gov.au/sites/default/files/documents/social-cost-of-road-crashes.pdf (read via Wayback copy). Figures: p. 4, Table 0.2, Tables 4.39 to 4.42, 4.46, section 4.3.4.
- R2 [V] Office of Impact Analysis (Jan 2026). *Value of statistical life*, guidance note. https://oia.pmc.gov.au/sites/default/files/2026-01/value-statistical-life-guidance-note.pdf. "$5.9 million ... $253,000 in 2025 dollars"; "$5.87 million".
- R3 [V] IHACPA (June 2026). *NHCDC Public Sector Report 2023-24*. https://www.ihacpa.gov.au/sites/default/files/2026-05/nhcdc_public_sector_report_2023-24.pdf (via Wayback). Table 9.
- R4 [V] ATAP PV2 section 4 Crash costs. https://www.atap.gov.au/parameter-values/road-transport/4-crash-costs (via Wayback). Table 13.
- R5 [V, abstract] Curtis K et al. (2014). *Injury* 45(1):279-284. https://doi.org/10.1016/j.injury.2012.10.002.
- R6 [V] Main Roads WA (Dec 2021). *Treatment Resource Guide*. https://www.mainroads.wa.gov.au/globalassets/technical-commercial/road-safety/treatment-resource-guide.pdf. Sections 8.1, 8.4, 8.6, 8.7, 8.12, 8.16, 8.20, 8.23.
- R7 [V] Main Roads WA. *2023/24 Australian Government Black Spot Program* (approved project list). https://www.mainroads.wa.gov.au/globalassets/technical-commercial/local-government-funding/road-safety-programs/2023-24-australian-government-black-spot-program.pdf.
- R8 [V] Infrastructure Victoria (18 Jul 2025). *Priority Cycling Corridor Investment Analysis*. https://assets.infrastructurevictoria.com.au/assets/Resources/Priority-Cycling-Corridor-Investment-Analysis.pdf. Table 1.
- R9 [V] VAGO (18 Jun 2020). *Safety on Victoria's Roads: Regional Road Barriers*. https://www.audit.vic.gov.au/sites/default/files/2020-06/20200618-Road-Barriers.pdf.
- R10 [V] TAC Victoria. *2023 LG grants*. https://www.tac.vic.gov.au/about-the-tac/community/grants/local-government-grants/approved-projects/2023-lg-grants (via Wayback).
- R11 [V] ACT Legislative Assembly Hansard, 7 June 2012, p. 3040. https://hansard.act.gov.au/hansard/7th-assembly/2012/HTML/week07/3040.htm.
- R12 [V] Dept of Infrastructure. *AEB Regulation Impact Statement* (document title: Reducing Urban Light Vehicle Trauma: AEB; SYNTHESIS ref 16). https://legislation.gov.au/F2021L01518/asmade/2021-11-05/supportingmaterial1/original/pdf. Tables 1 to 3, 8.
- R13 [V] WA Government. *Evaluation of the effectiveness and cost-effectiveness of a Rural Run Off Road Crash Program*. https://wa.gov.au/government/publications/evaluation-of-the-effectiveness-and-cost-effectiveness-of-rural-run-road-crash-program-western-australia. "benefit-cost ratio ... 2.1".
- R14 [V] Austroads AP-R754-26 (16 Feb 2026), *Keeping People Safe When Walking, Stream 2*. https://austroads.gov.au/publications/road-safety/ap-r754-26 (via Wayback).
- R15 [V] Qld TMR. *Evaluation of the Cairns Northern Cycleway* (dated Dec 2016 by file name). https://www.tmr.qld.gov.au/-/media/Travelandtransport/Cycling/Research/Infrastructure-benefit-evaluations/EvaluationCairnsNorthernCycleway5December2016.pdf
- R16 [V] Qld TMR. *David Low Way bicycle lanes* evaluation (Dec 2016). Same folder, EvaluationDavidLowWayBicycleLanes14December2016.pdf
- R17 [V] Qld TMR. *Veloway 1 Stage D* evaluation (May 2018). Same folder, EvaluationVeloway1StageD14May2018.pdf
- R18 [V, abstract] Dinh MM et al. (2016). *Aust Health Rev* 40(4):385-390. https://doi.org/10.1071/AH14205.
- R19 [V] ABS Data API, CPI dataflow, index 10001 All groups, region 50. https://data.api.abs.gov.au/rest/data/ABS,CPI,2.0.0/1.10001.10.50.Q
- R20 [S] Eurobodalla Shire Council, Broulee Road roundabout. https://www.esc.nsw.gov.au/council/major-projects/infrastructure/broulee-road-roundabout
- R21 [S] City of Adelaide, Melbourne Street wombat crossing, 2024 estimate. https://yoursay.cityofadelaide.com.au/melbourne-street-wombat-crossing
- R22 [S] TRID 1149325, shoulder sealing and guard fence. https://trid.trb.org/View/1149325
- R23 [S] Transport for NSW, AusRAP Princes Highway case study. https://www.transport.nsw.gov.au/system/files/media/documents/2025/crs_ausrap_princes_highway.pdf
- R24 [S] BITRE, *Evaluation of the National Black Spot Program* (Report 126). https://www.bitre.gov.au/sites/default/files/report_126_1.pdf
- R25 [S] MUARC Report 270 (2006). https://www.monash.edu/muarc/archive/our-publications/reports/muarc270
- R26 [S] MJA 2008, 189(10), child restraint legislation. https://www.mja.com.au/journal/2008/189/10/evidence-support-changes-child-restraint-legislation
- [S] Stephan K, Lawrence B, Newstead S (2019), ACRS, Melbourne 40 km/h (BCR 13); see SYNTHESIS ref 22.
- [S] IHACPA NEP determinations 2023-24 ($6,032) and 2024-25 ($6,465), https://www.ihacpa.gov.au/resources/national-efficient-price-determination-2024-25
