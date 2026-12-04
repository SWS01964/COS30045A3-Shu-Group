# Chapter 4 — The 2020 natural experiment: causes and countermeasures

Research office note, 2 Dec 2026. Evidence grades A–D and [V]/[S] marks follow `RESEARCH_PLAN.md` (V = source opened and the cited claim read; S = search snippet or secondary report only, confirm before it goes on the website). "Own analysis" = the research office ran the numbers on the BITRE `raw` sheet (`Datas/hospitalisation_injury_publication_sep2023.xlsx`, cause "Traffic" unless stated, column Hospitalisations, residence-based, Apr–Dec = April to December). It is preliminary and should be repeated in `DATA_CHECKS.md`. Cyclist cuts that overlap Chapter 2 (older riders, e-bikes, single-bike falls) are not repeated; see `ch2_older_riders.md`.

## 0. Summary for the minister (≤150 words)

April 2020 crash admissions fell 32%, mainly because traffic and travel collapsed (arterial counts down about 27–35%), but the whole hospital system also dipped that month, so part of the fall is not crashes avoided. Cyclist admissions rose because far more people rode for exercise, not because traffic hurt them: from April to December 2020 cyclist admissions rose 1,238 (+24%), and 70% of that rise was falls with no collision, while collisions with cars rose only 6%. Women (+41%) and children 8–16 (+41%) rose fastest. The best-supported measures are connected, separated or traffic-calmed routes (route risk evidence B; effect of pop-up lanes on injuries is untested), speed management and cameras (A/B), and keeping enforcement running when roads empty. Two site claims need correcting: the "missing middle" attribution and the "novice riders on unprotected streets" inference.

## 1. The problem in our data

From `KEY_NUMBERS.md`, `ch4_monthly.csv`, `ch4_state_cyclists.csv`:

- April 2020: 2,357 crash admissions, 32.4% below April 2019 (3,488), the lowest of all 132 months. Pedestrians -59.8%, car passengers -52.7%, car drivers -42.9%, motorcyclists -37.5%, cyclists +15.9% (667 to 773).
- Cyclists exceeded their 2015–19 monthly maximum in every month April–December 2020 (June 682 vs maximum 510). Year total 8,332 vs 7,302 in 2019 (+14.1%) and a trend projection of 7,584 (2019 × 3.9% a year).
- State half-years (patient residence): Vic Jul–Dec 2020 +40.5% (1,010 to 1,419, largest absolute rise +409); Tas +40.7% (54 to 76); NSW +24.6%; Qld +7.6%; WA +4.9%.
- Caveats: Vic (2012) and NSW (2017) series breaks; counts not exposure (no national cycling or traffic counts); bed days comparable only 2016–21; in-hospital deaths incomplete 2020–21; lockdown dates varied by state.

Own analysis adds the following (BITRE `raw` sheet).

| Cut | 2019 | 2020 | Change |
|---|---|---|---|
| Cyclists, Apr–Dec, all | 5,187 | 6,425 | +1,238 (+23.9%) |
| of which non-collision falls | 2,164 | 3,025 | +861 (+39.8%; 70% of the rise) |
| of which "other and unspecified" transport accident | 1,213 | 1,489 | +276 (+22.8%) |
| of which collision with a car | 1,131 | 1,198 | +67 (+5.9%) |
| of which collision with another cyclist | 274 | 234 | -40 (-14.6%) |
| Cyclists, April only: collision with a car | 145 | 97 | -33% |
| Cyclists, April only: non-collision falls | 269 | 390 | +45% |
| Female cyclists, Apr–Dec | 1,065 | 1,499 | +40.8% (males +19.5%) |
| Age 8–16 / 0–7 / 17–25 / 26–39 / 40–64 / 65–74 / 75+ | 776 / 142 / 521 / 1,125 / 2,092 / 397 / 134 | 1,095 / 196 / 597 / 1,252 / 2,528 / 549 / 208 | +41% / +38% / +15% / +11% / +21% / +38% / +55% |
| Major Cities / Regional / Remote | 3,939 / 1,000 / 83 | 4,980 / 1,244 / 74 | +26% / +24% / -11% |
| Mean stay per admitted cyclist, Apr–Dec (days) | 3.20 | 2.87 | shorter (65–74: 6.3 to 4.9) |

Comparators in the same workbook, April 2020 vs April 2019: "medical events" (all non-injury admissions) -29.7%; "all other trauma events" -22.7%; "non-traffic" road-vehicle crashes -9.0%; "traffic" -32.4%. By June 2020 medical and other-trauma admissions were back to 2019 levels (-0.6%, 0.0%). The "non-traffic" category (crashes off public roads; road user not recorded) then jumped: May +36%, June +60%, year 16,264 to 19,665 (+21%). Cyclists in Jan–Mar 2020 were below 2019 (-14%, -6%, -9%), and in 2021 they stayed high: 8,163 (+11.8% on 2019), including Jan +12% and Mar +10% when few states were locked down.

## 2. Possible causes

### C1 Travel and traffic collapse   (Type: real-world)   Evidence grade: C   Fit with our data: consistent

- Mechanism: restrictions cut commuting, school travel, hospitality and tourism trips, so fewer people were exposed to crash risk. Pedestrians (commuters, CBD, shopping, nightlife) lose most.
- Evidence for: Victorian SCATS detections were 27% below 2019 over March–August 2020 (Greater Melbourne -28%); South Australian counts were 30–35% below early April 2019 and back to 2019 levels by mid-September [R11, V]. MUARC reports total travel in metropolitan Melbourne down 30–60% at different times [R13, S, secondary report of R12]. Adelaide crash frequency fell only about 7% over the lockdown period, mostly in the first three months [R28, V abstract]. In our data the size of the fall tracks exposure: pedestrians -60%, passengers -53%, drivers -43%; and cyclist-car collisions fell 33% in April.
- Evidence against / limits: no national or monthly April vehicle-km series was found (BITRE and agency pages not retrievable); counts are corridor-specific. Traffic fell 27–35% but admissions fell 32%, so crashes did not fall more than travel, a point that matters for C5.
- Testable in BITRE data?: yes, partly. Share of each road user's fall that sits in multi-party counterparty categories; April 2020 pedestrian and passenger falls larger than driver falls (already seen). Needs external counts to compute a rate.

### C2 Hospital activity and admission practice   (Type: measurement/behaviour)   Evidence grade: C   Fit: consistent, size unknown

- Mechanism: people avoided hospitals, elective lists were cut and capacity was held back for COVID-19, so some minor injuries may have been treated in ED and sent home rather than admitted.
- Evidence for: national hospitalisations fell from 11.5 million (2018–19) to 11.1 million (2019–20), -2.8%; AIHW attributes this to restrictions on services and "changes in community behaviours" [R2, V]. ED presentations fell 1.4% in 2019–20 against a 4.2% rise the year before [R3, V]; one summary of AIHW data gives a 38% fall in weekly ED presentations between 9 and 30 March 2020 (not opened, S). A Sydney level-1 trauma centre found orthopaedic admissions fell 30.8% over 16 March–21 April 2020 against 2019 [R7, V abstract]. Western Australia's paediatric hospital saw ED presentations "decrease dramatically" in March–June 2020 [R8, V].
- Own analysis: in April 2020 non-injury admissions fell 29.7% and other trauma 22.7%, close to the crash fall of 32.4% [R1]. So the April trough is largely shared with the whole system.
- Evidence against / limits: other trauma also fell for real reasons (organised sport stopped; AIHW sports injury hospitalisations -13% in 2019–20 [R4, V]), and elective cancellations affect "medical events", so neither is a clean control. Pedestrians (-60%) fell far more than any hospital comparator, so a real road effect exists. If thresholds rose, cyclist admissions were under-counted, which makes the cyclist rise conservative.
- Testable in BITRE data?: yes. Difference-in-differences of monthly traffic vs other-trauma and medical admissions, March–June 2020; compare road users that should barely change (car passengers on essential trips) with those that should (pedestrians). A road fall bigger than the all-trauma fall points to real road change. Result so far: traffic -32.4%, other trauma -22.7%: roughly a third of the headline fall could be system-wide.

### C3 Cycling exposure boom (recreation and exercise)   (Type: real-world)   Evidence grade: C   Fit: consistent

- Mechanism: gyms, organised sport and some travel stopped, exercise outdoors was allowed, workplaces were remote and paths felt safer with fewer cars; many people started or resumed riding.
- Evidence for: bicycle imports were a record 1,690,637 in 2020–21 vs 1,170,987 in 2019–20 (+44.3%), compiled by ABS from customs codes and supplied by Bicycle Industries Australia [R27, V; trade source, not peer reviewed]. A national self-report survey (699 respondents, 444 complete, purposive sample, non-random) found cycling rose for exercise and wellbeing, not transport, and traffic-free conditions created "a particular opportunity for women" [R9, V abstract]. Melbourne's 15 inner counters showed weekday counts fell and stayed below pre-COVID levels, while "cycling during the pandemic was mostly for recreation" [R10, V abstract]. AIHW: sport-related cycling hospitalisations rose 21% in 2019–20 while winter sports fell (AFL -46%, rugby -43%) [R4, V], and reached 9,800 in 2020–21 from 8,000 in 2019–20, +35 a week, "may reflect increased participation rates in solo sports" [R5, V]. Paediatric: Perth Children's Hospital cycling admissions +48.7% (76 to 113) March–June 2020 [R8, V]; Sydney orthopaedics: cycling 11% of presentations [R7, V]; London major trauma centre: total referrals -35.6% but cycling injuries rose significantly [R29, V abstract, UK]; a US paediatric centre saw more injuries and a shift to girls [R30, V abstract, US].
- Evidence against / limits: no national cycling counts or hours for 2020 (the 2021 participation survey was fielded March–June 2021; Bicycle Network later called its 2021 figures anomalous, S [R35]). Import records measure supply, not riding.
- Own analysis: the rise is the signature of exposure, not of traffic danger: 70% is non-collision falls (April +45%), the 8–16 and 65+ groups and women rose fastest, the rise is concentrated in Major Cities and Regional areas, and 2021 stayed 12% above 2019 even outside lockdowns (so it is more than a lockdown blip).
- Testable in BITRE data?: yes, done in part (Section 1). Further: female × age × counterparty (does the +41% for women sit in non-collision falls?), and 2021 month by month to separate boom from lockdown.

### C4 Inexperienced and returning riders, and falls on shared paths   (Type: real-world)   Evidence grade: D   Fit: consistent but unmeasured

- Mechanism: new or returning riders have less skill, fitness, bike maintenance and route knowledge; crowded shared paths add conflict; most injuries from falls rather than collisions.
- Evidence for: indirect only. Cyclists' surveys describe "reactivated" riders and women riding more [R9, V abstract]; non-collision falls are what rose in our data; the hospital studies above report more cycling injuries without separating novices.
- Evidence against / limits: no Australian source found that records riding experience for injured 2020 cyclists. Our data have no experience field. A rise in falls is equally consistent with experienced riders riding more often. Skills training has not been shown to cut injuries (S4).
- Testable in BITRE data?: no for experience. Indirectly: if novices drive the rise, expect falls among ages and sexes that rose most (done), and a shift toward milder admissions (stay -10%, seen). It cannot separate novice from exposure.

### C5 Faster driving and risk-taking on emptier roads   (Type: real-world)   Evidence grade: B for road trauma overall, D for cyclists   Fit: partial

- Mechanism: free-flowing traffic encourages speeding; enforcement, alcohol testing and attention may change; crash severity rises with speed.
- Evidence for: MUARC Report 366 (Victoria, 2020–21): lower travel "did not translate directly" into fewer casualties; excessive speeding and drink/drug driving appear to have contributed to higher trauma than travel changes alone predict; more mobile-camera enforcement was associated with fewer forecast fatalities [R12, V abstract]. A news summary of the report gives speeding at intersections up 50% on 2019, fixed-camera highway speeding up about 15%, casualty crash risk "up to 38% higher on highways", alcohol-positive rates five times pre-pandemic at the first-lockdown peak [R13, S for the numbers]. US: fatalities rose while injuries fell: fatality rate per 100 million vehicle miles 1.34 (+21%), speeding-related deaths +17%, injured people -17%, bicyclist deaths +9.2% [R26, V; United States, vehicle miles fell about 11%, so transfer to Australian injuries is partial]. Australian fatalities were down 8% overall in 2020 but pedal cyclist deaths rose from an average of 21 (2017–19) to 27, small numbers, with multi-vehicle cyclist deaths up more [R11, V].
- Evidence against / limits: the MUARC figures are per-vehicle infringement rates and modelled risk, not cyclist injuries. Neither the abstract nor the secondary report mentions cyclists. Adelaide crashes fell 7% [R28]. In our data cyclist-car collisions were +5.9% over Apr–Dec 2020 and were lower in April and May and only slightly higher from June: no sign that cars hurt more cyclists. Where speed does show is car occupants: single-vehicle crashes (non-collision plus fixed object) for car drivers held at -1.4% Apr–Dec (3,714 to 3,662) while all car-driver admissions fell 10.8% (10,211 to 9,111), and their share rose from 36.4% to 40.2% (April 36.8% to 45.0%); motorcyclist single-vehicle crashes rose 11.7% (own analysis). Fewer multi-vehicle encounters also raise the single-vehicle share mechanically, so this is consistent with, not proof of, higher speeds.
- Testable in BITRE data?: yes for the above (share of single-vehicle crashes; severity per admission is not available because deaths are incomplete for 2020–21). It cannot test speed itself.

### C6 Alcohol and night-time change   (Type: real-world)   Evidence grade: C (general), D (for cyclists)   Fit: untested

- Mechanism: venue closures reduced night-time trips; those still driving at night may have been more likely to be drink-impaired.
- Evidence for: five-fold rise in alcohol-positive detections at the first-lockdown peak, with fewer random tests [R13, S].
- Evidence against / limits: no cyclist link; BITRE data have no time-of-day or alcohol field.
- Testable in BITRE data?: no.

### C7 Pop-up lanes and new infrastructure drew more riders   (Type: real-world)   Evidence grade: C   Fit: partial, probably small nationally

- Mechanism: protected or calmed streets make riding feel safer and attract new riders (exposure up), though they should lower risk per kilometre.
- Evidence for: Europe: 736 counters in 106 cities, difference-in-differences, pop-up lanes raised cycling 11–48% within four months [R17, V, Europe, volumes only, no injuries]. Melbourne: counters near upgrades 7.4% higher (855 vs 796 a day) [R10, V abstract]; MAV programme report: volumes +6% after installation, a further +11% Nov 2022–Mar 2023, with connected networks (Darebin, Yarra, Port Phillip) doing better than less connected ones, and Port Phillip +48% [R14, V]. Sydney: Erskineville route 160 to over 400 daily trips (+113%, June–October 2020), 92% of riders felt safer [R18, V, council evaluation]; Pitt Street about 6,000 trips a week [R19, S].
- Evidence against / limits: the Melbourne programme was 94.6 km in five councils [R14]; national cyclist admissions rose by 1,030 in the year. Installation dates of the Melbourne lanes were not established, so how many were open in the 2020 months is unknown. The national survey found no uptake of transport cycling "despite the appearance of pop-up cycle lanes" [R9, V]. Tasmania had the largest percentage rise (+40.7%, small numbers) with no known pop-up programme (not verified). No study of crash or injury effects of Australian pop-up lanes was found.
- Testable in BITRE data?: not for lanes. A Victorian rise (+40.5%) vs NSW (+24.6%, no comparable second lockdown) vs Tasmania (+40.7%) says lockdown stringency alone does not explain the state pattern; the state data are six-monthly and by residence.

### C8 E-bikes and e-scooters, and their coding   (Type: real-world plus measurement)   Evidence grade: D   Fit: unlikely to explain the 2020 cyclist rise

- Mechanism: new micromobility riders inflate pedal-cyclist counts, or are miscoded.
- Evidence for: e-bike imports rose to about 50,000 in 2019–20 (industry figure, S via R27 search results); see Chapter 2 [ch2 R18, R19].
- Evidence against / limits: AIHW says e-bikes are coded as motorcycles in ICD-10-AM and cannot be identified [ch2 R19, S], so e-bikes would sit in "Motorcyclist", not "Pedal cyclist". The Apr–Dec 2020 motorcyclist total was -2% while its single-vehicle crashes rose 11.7% (own analysis), which would fit more recreational or e-bike falls hiding there, but that is a hypothesis.
- Testable in BITRE data?: weakly (motorcyclist non-collision by age, Major Cities, 2020 vs 2019). Ask BITRE/AIHW how coders treated e-bikes before 2026.

### C9 The category cut: off-road crashes outside our scope   (Type: measurement/scope)   Evidence grade: D   Fit: untested

- The "traffic" category covers public roads [R1, ch2]. "Non-traffic" road-vehicle crashes rose 21% in 2020 (16,264 to 19,665), +36% in May and +60% in June, though they fell 9% in April (own analysis, all vehicle types, road user not recorded). If part of that is off-road and path riding, then the story's cyclist rise understates riding injuries and misses the places new riders actually fell. This is a hypothesis; a road-user split is not in the published workbook.

## 3. Ranking of causes

| Cause | Grade | Likely share of the problem | Why |
|---|---|---|---|
| C1 Travel collapse (overall fall) | C | Major for the fall | Counts down 27–35%; fall proportional by road user; cyclist-car collisions -33% in April |
| C2 Hospital activity (overall fall) | C | Contributing (perhaps up to a third of the April fall) | Non-injury admissions -29.7%, other trauma -22.7% in April; recovered by June; also hides some cyclist injuries |
| C3 Cycling exposure boom (cyclist rise) | C | Major | Imports +44%, AIHW sport cycling +21%/+35 a week, 70% of rise is falls, women/children/older, persists in 2021 |
| C4 Novice or returning riders | D | Unclear (probably contributing) | Plausible and fits falls and women, but no experience data anywhere |
| C5 Faster driving | B (all road users) / D (cyclists) | Minor for cyclists, contributing for car occupants | MUARC risk-taking rise; our cyclist-car collisions flat; single-vehicle car crashes held up |
| C7 Pop-up lanes drawing riders | C | Minor nationally in 2020, larger locally | +6% to +113% locally; 94.6 km vs a national rise |
| C6 Alcohol and night-time | C / D | Unclear | Not cyclist-specific; untestable |
| C8 E-bike miscoding | D | Minor | E-bikes coded as motorcycles |
| C9 Off-road scope | D | Unclear | Non-traffic +21% in 2020; hypothesis |

## 4. Countermeasures

### S1 Connected, physically separated or traffic-calmed cycle routes, including keeping pop-ups   Evidence grade: B (risk on a route), C (volume effect), D (injury effect of pop-ups specifically)

- What and who acts: state road agencies (Victorian Department of Transport and Planning, TfNSW) and councils convert successful pop-ups to permanent protected or low-traffic routes and link suburban feeders to arterial corridors. Federal funding can support it.
- Effect: Toronto/Vancouver case-crossover (690 injured riders): cycle tracks had about one ninth the injury risk of a major street with parked cars (adjusted OR 0.11, 95% CI 0.02–0.54); major streets with bike lanes OR 0.54 (0.29–1.01); local streets OR 0.51 [R23, V, Canada]. The Cochrane review rates the network evidence "very low" quality and found cycle-track and side-road results uncertain [R22, V]. Pop-up lanes raised cycling 11–48% in Europe (volumes) [R17, V]; no injury evaluation of pop-up lanes was found.
- Australian applicability and examples: MAV programme: 65% of 702 respondents said safety improved, 9% worse; bike volumes +6%; connected local networks outperformed less connected ones; women 28%, under-18s 5% of riders; lesson: centre cycleways were poorly understood and "perceived safety risks" arose; quick-build trials are costly and a medium-term pilot "may cost less overall" [R14, V]. Sydney: Pitt Street about 6,000 trips a week, a permanent cycleway planned [R19, S]; Erskineville +113%, 92% felt safer [R18, V].
- Cost, time, equity, risks: pop-ups are quick (weeks to months) but trials carry design, approvals and consultation costs; permanent works take years. Equity: inner suburbs got the lanes; a RMIT 2025 analysis reports about two thirds of inner Melbourne road length has no bike lane and over 90% in outer suburbs (S, press release) [R16]; women and children are under-represented among riders. Risk: lanes on shared streets (about 50% of the Melbourne programme) may not deliver protected-lane safety.
- Addresses: C3, C4, C7.
- Website line: "Keep the pop-up lanes that worked and connect them to suburban streets; separated tracks carried about one ninth of the injury risk in Canadian research."

### S2 Lower speeds on local streets and shopping strips (30–40 km/h) and quiet-street treatments   Evidence grade: B

- What and who acts: state governments (limits) and councils (speed humps, kerb extensions, filters, school streets).
- Effect: MUARC (April 2026): Victorian roads with newly set 40 km/h limits had casualty crashes down 9.7% and pedestrian crashes down 23.8%; cyclists not reported [R25, V]. London: 113 low-traffic neighbourhoods, injuries inside down 35% (95% CI 29–40%), no evidence of an overall rise on boundary roads, a benefit for cyclists and motorcyclists [R20, V; UK]. Cochrane: 20 mph zones "may be effective" for cyclist collisions, narrative evidence [R22, V]. MAV Port Phillip: about 100 speed humps with kerb extensions, bike trips +48%, vehicle trips -17%, vehicle speeds -19% [R14, V; not an injury outcome]. An ACRS-archived evaluation reports 14% fewer casualty crashes and 17% fewer fatal-and-serious crashes on Melbourne arterials with strip shopping at 40 km/h (benefit-cost ratio 13) [R32, S].
- Australian applicability: Victorian studies are directly local; London effects come from dense street grids, so effects on suburban fringe streets are less certain.
- Cost, time, equity: low cost for signs, moderate for physical treatments; months to a few years; benefits older and younger people near shops and schools. School Streets have little injury evidence yet (equity analysis only) [R31, V; Grade D].
- Addresses: C3, C4, C5.
- Website line: "Cut local street speeds to 30–40 km/h: Victorian roads at 40 km/h saw almost a quarter fewer pedestrian crashes."

### S3 Speed enforcement and automated speed management, maintained during shocks   Evidence grade: A (cameras), C (Australian 2020 specifics)

- What and who acts: state road safety agencies and police: keep camera coverage, mobile enforcement and drink/drug testing at full strength when traffic falls.
- Effect: Cochrane review of 35 studies: near camera sites, fatal and serious injury crashes down 11% to 44%; all crashes down 8% to 49%; authors judge cameras "a worthwhile intervention" despite heterogeneity (no meta-analysis) [R21, V]. MUARC 366: more mobile camera enforcement associated with fewer forecast fatalities; reduced roadside alcohol testing with more; "maintain enforcement ... during major shocks" [R12, V abstract].
- Australian applicability: Victorian-specific and strong; cyclist-specific benefit is indirect.
- Cost, time, equity: camera networks are funded by fines; effect begins within months of deployment; equity concern about fine revenue falling on lower-income drivers; automation keeps costs low.
- Addresses: C5 (and C6).
- Website line: "Keep speed cameras and breath tests running when roads empty: camera sites saw 11–44% fewer serious crashes in a Cochrane review."

### S4 Skills training for new riders   Evidence grade: D (no injury benefit shown)

- Effect: a systematic review of 25 studies of child bicycle skills training found "no statistically significant intervention effect on measures of injury" and mixed gains in knowledge [R24, V; Canada/US-led, children]. No adult review found.
- Applicability: reasonable as an add-on for new riders and as e-bike guidance, but should not be the lead measure; target infrastructure first. Cost is low but evidence of benefit is thin.
- Addresses: C4.
- Website line: Not recommended as a headline; "training alone has not been shown to cut cyclist injuries."

### S5 Measure exposure and fix the data   Evidence grade: n/a (enabler)

- What and who acts: BITRE/AIHW and states: publish road-user breakdown for "non-traffic" injuries; code e-bikes separately; national cycling counters and participation data every year; link ED, hospital and crash data. Hospital planners should note surge: London orthopaedics suggest planning for more cycling injuries when riding spikes [R29, V abstract].
- Addresses: C2, C8, C9; makes every other cause testable.
- Website line: "We cannot tell how risky riding became because Australia does not count how much people ride."

## 5. Fact-check of the current site takeaway card

| # | Claim on the site | Verdict | Source and note |
|---|---|---|---|
| 1 | "Evaluations of Melbourne's 2020 Pop-up Bike Lanes (~95 km, MAV & Monash University)" | Partly verified; needs correction | The programme was the Department of Transport and Planning's, delivered with MAV and five councils, 94.6 km [R14, V]. The MAV document is a 2023 "reflections and lessons learned" report built on monitoring data. Monash is not named in it. Monash's Delbosc et al. (2025) studied City of Melbourne's separate fast-tracked upgrades with 15 counters (+7.4% near upgrades) [R10, V]. Say "the Victorian Government's Pop-up Bike Lanes Program (94.6 km, MAV report 2023)". |
| 2 | "...showed protected corridors lifted perceived safety and sustained riding" | Needs correction | Report says 65% of 702 respondents felt safety had improved, 9% worse; only 7.7 km of the 94.6 km were new separated lanes and about 50% of routes were on shared streets, so the result is not about "protected corridors" [R14, V]. Volumes +6% after installation and +11% more by March 2023 supports "sustained"; no crash or injury results are reported. |
| 3 | "RMIT and Monash studies found the main barrier to lasting safety is the 'missing middle'" | Unsupported as worded | No RMIT or Monash source using "missing middle" was found. The closest: RMIT's 2020 simulation (Jafari) argued pop-up lanes were needed beyond the CBD, on feeder suburbs such as Footscray, St Kilda and Brunswick [R15, V; modelling, not an evaluation]; a 2025 RMIT feeder-network study reports most local streets lack bike lanes [R16, S]. Neither found a "main barrier to lasting safety", nor "novice and recreational riders mix with fast traffic". Rephrase: "RMIT research argues that feeder routes beyond the CBD matter." |
| 4 | "Monash road-trauma analyses of 2020–21 found that lower traffic volume can invite higher speeds among remaining motorists" | Partly verified; needs correction | MUARC Report 366 (D'Elia, Newstead, Petering): speeding and drink/drug-driving rose and trauma fell less than travel [R12, V abstract]; details in R13 (S). "Invite" is a causal interpretation the report does not prove, and it is Victoria, 2020–21, a single report from Monash's accident research centre. |
| 5 | "...offsetting safety gains for vulnerable road users unless paired with automated speed management and physical separation" | Unsupported | The abstract and the news summary do not report vulnerable road users, automated speed management or physical separation. The report does support maintaining enforcement and countermeasure delivery [R12, V]. Our own data show cyclist-car collisions did not rise. |
| 6 | Key points: "showing quieter traffic does not protect novice riders on unprotected streets" | Unsupported | Our data have no rider-experience or street-type field. Own analysis: cyclist-car collisions fell 33% in April and rose only 5.9% over Apr–Dec 2020 while 70% of the rise was falls with no collision. The data show more people riding and more falls, not traffic hurting novices. A supportable line: "as traffic fell, cyclist admissions rose, mostly from falls." |
| 7 | Board text: "every major road user fell except one"; "above their 2015–19 range every month April–December"; 32%, 2,357, 60%, 16% | Verified | Own analysis of `ch4_monthly.csv` and BITRE `raw`; matches KEY_NUMBERS rows 43–59 (all 9 months exceed the 2015–19 maximum). |
| 8 | Narrative bridge: "Lockdowns showed how rapidly uneven urban design exposes vulnerable riders" and intro "cars suddenly vanish" | Needs correction | Traffic fell 27–35%, not to zero [R11]; the rise was in falls, which is not shown to be caused by street design. |
| 9 | Closing Pillar 01: "Build physically separated bike networks... replacing painted door-zone lanes" | Verified (direction), "door-zone" unverified | Cycle tracks vs major street with parked cars: OR 0.11 [R23, V]; the Cochrane review's evidence is "very low" quality [R22, V]. No source on door-zone lanes was opened. |
| 10 | Notes: Victoria "+40.5%... during its second lockdown" | Needs context | Tas +40.7%; NSW +24.6% without a comparable second lockdown (KEY_NUMBERS row 70). State data cannot attribute cause. |

## 6. Open questions and data checks to run

1. Hospital system comparator (C2): Medical-events and other-trauma monthly changes vs traffic, Jan–Dec 2020, with a pre-trend. Report that about a third of the April fall might be system-wide; do not claim "a third fewer crashes" as pure road effect.
2. Cyclists by counterparty, Apr–Dec 2020 vs 2019 and 2015–19, with Jan–Mar 2020 and Jan–Dec 2021 as controls (own analysis done, to be repeated and checked).
3. Female × age × counterparty for cyclists, to see whether the +41% for women and for 8–16 sit in falls.
4. Length of stay per admitted cyclist by counterparty and age (2016–21 only). Shorter stays (3.20 to 2.87 days) could mean milder injuries from more falls or capacity pressure; they cannot be separated.
5. Single-vehicle share for car drivers and motorcyclists, 2019 vs 2020 by month, as a loose speed proxy.
6. Non-traffic category by month and remoteness; ask BITRE for road user within non-traffic (possible off-road cycling surge, C9).
7. Cyclist admissions by state in 2021 half-years, when Vic and NSW had long lockdowns, to test whether lockdown stringency explains the state pattern.
8. External exposure: traffic counts by state (Transport for NSW, VicRoads, SA DIT) and cycling counters (City of Sydney, Melbourne, Brisbane) by month in 2020, to turn counts into rates. Not found in this review.
9. Unanswered: no Australian study of crash or injury effects of pop-up lanes; no rider-experience data; no confirmed national April 2020 vehicle-km; e-bike coding in 2011–21.

## 7. References

R1 [V] Own analysis, BITRE hospitalised injury workbook, `Datas/hospitalisation_injury_publication_sep2023.xlsx`, sheet `raw` (columns Calendar year, Month, remoteness, cause, age, sex, road user, counterparty, cases, bed days, hospitalisations); plus `data/processed/ch4_monthly.csv`, `ch4_state_cyclists.csv`, `KEY_NUMBERS.md`; data dictionary `Datas/hospitalised-injury-data-dictionary-september-2023.pdf`. Not independent of the published BITRE data.
R2 [V] AIHW, "Hospital activity low during early months of COVID-19 pandemic", media release 3 June 2021. 11.5m (2018–19) to 11.1m (2019–20), -2.8%; private hospitals -4.5%, public -1.7%. https://web.archive.org/web/2025/https://www.aihw.gov.au/news-media/media-releases/2021-1/june/hospital-activity-low-during-early-months-of-covid
R3 [V] AIHW, *Australia's hospitals at a glance*, "Impact of COVID-19 on hospital care" (2023). ED presentations -1.4% in 2019–20; 8.23m to 8.81m in 2020–21. https://www.aihw.gov.au/reports/hospitals/australias-hospitals-at-a-glance/contents/impact-of-covid-19-on-hospital-care (read via Wayback).
R4 [V] AIHW, "COVID-19 restrictions led to fewer sports injury hospitalisations in 2019–20", 23 March 2022. 52,300 vs 60,000; cycling +21%, roller sport +27%; AFL -46%. https://www.aihw.gov.au/news-media/media-releases/2021/march/covid-19-restrictions-led-to-fewer-sports-injury-h (Wayback).
R5 [V] AIHW, "Sports injury hospitalisations return to pre-COVID trends", 14 June 2023. Cycling 9,800 (2020–21) from 8,000; +35 a week. https://www.aihw.gov.au/news-media/media-releases/2023/june/sports-injury-hospitalisations-return-to-pre-covid (Wayback).
R7 [V abstract] Probert AC et al. "Impact of COVID-19-related social restrictions on orthopaedic trauma in a level 1 trauma centre in Sydney: the first wave." *ANZ J Surg* 2021. DOI 10.1111/ans.16375 (Europe PMC). Orthopaedic admissions -30.8%; cycling 11% of presentations.
R8 [V] van Oudtshoorn S, Chiu KYC, Khosa J. "Beware of the bicycle! An increase in paediatric bicycle related injuries during the COVID-19 period in Western Australia." *ANZ J Surg* 2021. DOI 10.1111/ans.16918 (Europe PMC). Admissions +48.7% (76 to 113).
R9 [V abstract] Fuller G et al. "The reactivated bike: Self-reported cycling activity during the 2020 COVID-19 pandemic in Australia." *Transp Res Interdiscip Perspect* 2021. DOI 10.1016/j.trip.2021.100377 (PMC9940613).
R10 [V abstract] Delbosc A, Goh ZS, Naseri M, Powers T. "Can curbside bicycle lanes buffer COVID-19 ridership losses? A case study..." *Transp Res Part A* 2025;195:104438. DOI 10.1016/j.tra.2025.104438 (via Monash portal). https://research.monash.edu/en/publications/can-curbside-bicycle-lanes-buffer-covid-19-ridership-losses-a-cas/
R11 [V] ARRB for ADVI, "Impact of COVID-19 on fatal crashes in Australia", *Journal of Integrated Mobility* issue 1, 1 Dec 2020 (authors not named on the page). SCATS Vic -27%; SA -30–35%; deaths -8%; pedal cyclists 21 to 27. https://www.ntro.org.au/journal-of-integrated-mobility-articles/impact-of-covid-19-on-fatal-crashes-in-australia
R12 [V abstract] D'Elia A, Newstead S, Petering S. *Measuring the impact of the COVID-19 pandemic on road safety outcomes in Victoria, Australia*, MUARC Report 366. DOI 10.26180/23552010.v1. https://research.monash.edu/en/publications/measuring-the-impact-of-the-covid-19-pandemic-on-road-safety-outc/ (the portal lists 2022; news coverage 2023).
R13 [S] MedicalXpress, "Risk-taking behavior on Victoria's roads increased during lockdowns", Nov 2023 (secondary report of R12; numbers: travel -30–60%, speeding at intersections +50%, fixed cameras +15%, crash risk up to +38%, BAC positives five-fold). https://medicalxpress.com/news/2023-11-risk-taking-behavior-roads-victoria-australia.html
R14 [V] Municipal Association of Victoria, *Pop-up Bike Lanes Program: program reflections and lessons learned*, July 2023. 94.6 km, 7.7 km separated, 65% of 702, +6% volumes. https://www.mav.asn.au/__data/assets/pdf_file/0006/32829/PUBL-DTP-MAV-Pop-up-Bike-Lanes-Program-reflections-and-Lessons-Learned-Jul-2023.pdf (read via Wayback; direct link returns HTML).
R15 [V] RMIT News, "Pop-up bike lanes beyond CBD needed to cope with cycling rise", 3 June 2020 (Jafari). Simulation, not an evaluation. https://www.rmit.edu.au/news/all-news/2020/jun/pop-up-bike-lanes-beyond-cbd0
R16 [S] RMIT, "Melbourne cycling infrastructure plan risks getting stuck in low gear if feeder networks not considered", May 2025 (search summary: about two thirds of inner-city road length has no bike lane, over 90% in outer suburbs). https://www.rmit.edu.au/news/all-news/2025/may/strategic-cycling-corridors
R17 [V abstract] Kraus S, Koch N. "Provisional COVID-19 infrastructure induces large, rapid increases in cycling." *PNAS* 2021;118(15):e2024399118. DOI 10.1073/pnas.2024399118 (Europe PMC).
R18 [V] City of Sydney, "Evaluation shows community support for Erskineville pop-up cycleway" (council news; undated page). 160 to over 400 daily trips; 92% felt safer; speeds -10–30%. https://news.cityofsydney.nsw.gov.au/articles/evaluation-shows-community-support-for-erskineville-pop-up-cycleway (Wayback).
R19 [S] City of Sydney, Pitt Street pop-up cycleway about 6,000 bike trips a week (search summary of https://news.cityofsydney.nsw.gov.au/articles/pitt-street-leads-the-way-with-plans-for-a-permanent-cycleway; page not retrievable).
R20 [V abstract] Furlong J, Fevyer D, Armstrong B, Edwards P, Aldred R, Goodman A. "Low Traffic Neighbourhoods in London reduce road traffic injuries: a controlled before-and-after analysis (2012–2024)." *Injury Prevention* 2025. DOI 10.1136/ip-2024-045571.
R21 [V abstract] Wilson C et al. "Speed cameras for the prevention of road traffic injuries and deaths." Cochrane 2010, CD004607. DOI 10.1002/14651858.CD004607.pub4.
R22 [V abstract] Mulvaney CA et al. "Cycling infrastructure for reducing cycling injuries in cyclists." Cochrane 2015, CD010415. DOI 10.1002/14651858.CD010415.pub2.
R23 [V abstract] Teschke K et al. "Route infrastructure and the risk of injuries to bicyclists: a case-crossover study." *Am J Public Health* 2012;102(12):2336–43. DOI 10.2105/ajph.2012.300762.
R24 [V abstract] Richmond SA et al. "Prevention of bicycle-related injuries in children and youth: a systematic review of bicycle skills training interventions." *Injury Prevention* 2014;20(3):191–5. DOI 10.1136/injuryprev-2013-040933.
R25 [V] MUARC (Monash), "Pedestrian safety gets a boost from 40km/h speed limits", 2 April 2026. Casualty crashes -9.7%, pedestrian crashes -23.8%. https://www.monash.edu/muarc/news-and-events/articles/pedestrian-safety-gets-a-boost-from-40kmh-speed-limits (read via Wayback).
R26 [V] NHTSA, "2020 traffic crash data: fatalities" press release. Fatality rate 1.34 (+21%); speeding-related deaths +17%; injured people -17%; bicyclist deaths +9.2%. https://www.nhtsa.gov/press-releases/2020-traffic-crash-data-fatalities (Wayback). United States.
R27 [V] The Latz Report, "It's official: 2020/21 was a record year for bicycle imports" (BIA data compiled by ABS). 1,690,637 vs 1,170,987 (+44.3%). https://thelatzreport.com.au/news/trade/its-official-2020-21-was-a-record-year-for-bicycle-imports/ (trade source).
R28 [V abstract] Soltani A, Azmoodeh M, Roohani Qadikolaei M. "Road crashes in Adelaide metropolitan region, the consequences of COVID-19." *J Transp Health* 2023. DOI 10.1016/j.jth.2023.101581 (Europe PMC). Crash frequency about -7%.
R29 [V abstract] Drummond I et al. "The Impact of COVID-19 on Bicycle-Related Injuries Managed at a Level 1 Major Trauma Center in London, United Kingdom." *Cureus* 2024. DOI 10.7759/cureus.59465 (UK).
R30 [V abstract] Failing GRL et al. "The Impact of the COVID-19 Pandemic on Pediatric Bicycle Injury." *Int J Environ Res Public Health* 2023. DOI 10.3390/ijerph20085515 (US).
R31 [V abstract] Thomas A, Furlong J, Aldred R. "Equity in temporary street closures: the case of London's Covid-19 'School Streets' schemes." *Transp Res D* 2022. DOI 10.1016/j.trd.2022.103402. Equity only, no injury outcomes.
R32 [S] ACRS archive, "Effectiveness of 40 km/h speed limits in reducing crashes on Melbourne roads with strip shopping and factors influencing effectiveness" (search summary: casualty crashes -14%, fatal and serious -17%, BCR 13). https://archive.acrs.org.au/article/effectiveness-of-40-km-h-speed-limits-in-reducing-crashes-on-melbourne-roads-with-strip-shopping-and-factors-influencing-effectiveness
R33 [S] ch2 R18, R19 (e-bike imports; AIHW e-bike coding), see `ch2_older_riders.md`.
R35 [S] Bicycle Network (2023) comment that 2021 participation survey figures were anomalous; CWANZ National Walking and Cycling Participation Survey 2021 (fieldwork March–June 2021), not opened. https://bicyclenetwork.com.au/?p=26062
