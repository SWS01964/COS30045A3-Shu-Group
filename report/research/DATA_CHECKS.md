# Data checks on the BITRE hospitalised-injury data

Test of the research hypotheses in `ch1_national_paradox.md`, `ch2_older_riders.md`, `ch3_pedestrian_severity.md` and `ch4_lockdown.md` against the raw workbooks. Code: `processing/research_checks/data_checks.py` (every number below was produced by it; extra tables and CSVs are in `processing/research_checks/out/`). Run 2026-12-02.

**Sanity check passed.** National traffic Hospitalisations (Cause = Traffic) are 34,033 in 2011 and 39,505 in 2021, and match every year of `data/processed/ch1_trend.csv`.

**Conventions.** Counts = `Hospitalisations` (cases minus in-hospital deaths). In-hospital deaths: 2011-19 only. Stay: 2016-21 only, survivors' bed days / survivors. Rate per 1,000 admitted = `Died_cases` / `Count of cases` x 1,000, with 95% Wilson intervals. Periods: 2011-13 vs 2019-21 yearly averages (site convention), and 2011 vs 2021 where a file used it. `†` = fewer than 30 cases in the cell; `‡` = fewer than 10 deaths. All groups are by the patient's residence (remoteness, state), not crash location. The raw sheet has no row-level data (cells are year x month x remoteness x age x sex x road user x counterparty), so means have no variance and no confidence interval can be given for stays. Shares in tables are of the group's own admissions. "p" values are two-proportion z-tests that treat admissions as independent; with many categories tested, treat p between 0.01 and 0.05 as weak evidence.

## Summary

All 396 "own analysis" numbers were re-derived: 384 match exactly, 8 differ by one unit in the last digit (4 only because ch2 labelled single-year shares as 3-year averages), and 4 are wrong or misread. Stays for pedestrians 75+ hit by a heavy vehicle (26.6, not 26.9 days) or a car (19.0, not 19.3) used all bed days, not survivors'. ch4's "roughly a third of the April fall is system-wide" should read 70% (other trauma) to 92% (medical events).

Findings:
1. Age-standardised admissions rose 2.2% (150.4 to 153.8 per 100,000) against 1.0% crude. Ageing lowered expected admissions; population growth explains 93.1% of the rise.
2. Cyclists and motorcyclists supply 74.8% of the +5,472 rise (38.0% of 2011 admissions); car drivers 43.5%.
3. Older cyclists' crash-type mix barely moved (no-collision 45.4% to 44.4%).
4. Pedestrians die in hospital 2.3 to 4.7 times as often as other road users at every age, and 5.4 times in Major Cities.
5. 70-92% of April 2020's traffic fall also appears in other hospital activity; 70% of the cyclist rise was falls with no collision.

## Own-analysis numbers in the chapter files: confirmed / corrected

Every number marked "own analysis" (and the unmarked figures computed from the same workbooks, e.g. ch1 section 1 and ch3 section 1) was re-derived: 396 numbers, listed in full in Appendix A and in `processing/research_checks/out/claims.csv`. Result by file:

| File | Numbers checked | Confirmed | Rounds differently (1 unit) | Corrected |
|---|---|---|---|---|
| ch1 | 39 | 38 | 1 | 0 |
| ch2 | 105 | 100 | 5 | 0 |
| ch3 | 132 | 128 | 2 | 2 |
| ch4 | 120 | 118 | 0 | 2 |

Every number that is not an exact match, plus what was verified for each file:

| File | Claim | Their value | Our value | Status | Note |
|---|---|---|---|---|---|
| ch1 | ln(1.161) / ln(1.150) share of log-rise from population (%) | 93 | 94 | confirmed (rounds differently) | their ln figures 0.149 and 0.139 |
| ch2 | Motorcyclist 75+ count change (%) | 105 | 104 | confirmed (rounds differently) |  |
| ch2 | Cyclists 65+ car share, first period (%) (ch2 s6 item 1) | 23 | 22 | confirmed (rounds differently) | 3-yr average basis |
| ch2 | Cyclists 65+ fixed object share, first period (%) (ch2 s6 item 1) | 6 | 5 | confirmed (rounds differently) | 3-yr average basis |
| ch2 | Cyclists 65+ cyclist-cyclist share, first period (%) (ch2 s6 item 1) | 5 | 6 | confirmed (rounds differently) | 3-yr average basis |
| ch2 | Cyclists 65+ cyclist-cyclist share, later period (%) (ch2 s6 item 1) | 8 | 7 | confirmed (rounds differently) | 3-yr average basis |
| ch3 | Pedestrian penalty (ped rate / all-user rate) 40-64 | 3.8 | 3.9 | confirmed (rounds differently) |  |
| ch3 | All road users 75+ / 40-64 death-rate ratio | 6.1 | 6.2 | confirmed (rounds differently) |  |
| ch3 | Ped 75+ x heavy vehicle stay (days) | 26.9 | 26.6 | CORRECTED |  |
| ch3 | Ped 75+ x car stay (days) | 19.3 | 19.0 | CORRECTED |  |
| ch4 | 'Roughly a third of the April fall could be system-wide': other trauma fall as % of traffic fall | 33 | 70 | CORRECTED | their sentence reads the gap, not the match; the comparator fall is about 70% of the traffic fall |
| ch4 | Same with medical events as comparator (% of traffic fall) | 33 | 92 | CORRECTED | no figure in the file; compared with 'a third' |

What was verified (all matched): ch1: admissions, population, crude rates, deaths per 100,000, admissions per death, the yearly rate path (161.1 in 2016, 148.0 in 2020), the road-user changes (+51%, +22%, +17%, -7%, -15%), the four state changes from the state workbook (Qld +65%, Tas +63%, NT +56%, NSW -15%), in-hospital deaths 261 to 194, the 339 "avoided deaths". ch2: the 3-year averages, count and per-person changes for older cyclists, motorcyclists, car drivers and pedestrians; single-year counts (240/565/749 and 87/178/285); the 6.1% to 12.7% share; the stay range; the timing (64% and 54%); counterparty counts and shares; regional vs Major Cities and women vs men growth. ch3: every cell of the section 1 table, the pedestrian penalty by age, yearly pedestrian counts, death rates by period, sex, remoteness and counterparty, and all the ARDD cuts (speed limit, road type, night, bus/truck, 13.7% vs 26.4%, 36% vs 19%). ch4: the April comparison by road user, the cyclist Apr-Dec table (counterparty, sex, age, remoteness, stay), the comparator causes, the non-traffic figures, the Jan-Mar and 2021 controls, the state half-years, the single-vehicle claims.

Two notes on definitions. (a) ch2 section 6 item 1 ("2011-13 vs 2019-21 ... no-collision 45% to 44%, car 23% to 21%, fixed object 6% to 7%, cyclist-cyclist 5% to 8%") matches only on single years 2011 vs 2021; on the 3-year averages the shares are 45.4 to 44.4, 22.2 to 20.6, 5.3 to 7.2 and 5.5 to 7.3 (check 5). (b) ch1's "93% of the log-rise" is 93.6% on unrounded values (population ln 1.1498 = 0.1396 against admissions ln 1.1608 = 0.1492); the file's own rounded logs give 93%.

## Check 1. Age-standardised rate (ch1 C1, C4)

**Question.** If the crude rate is flat (152.3 to 153.8 per 100,000), did within-age risk improve, with ageing masking it?
**Method.** Direct standardisation to the 2021 ERP age structure (June quarter, BITRE bands 0-7, 8-16, 17-25, 26-39, 40-64, 65-74, 75+). The "Missing" age group is dropped: only one admission in the whole period has a missing age (2014), so nothing material is lost. 95% intervals are Poisson.

**1. Age-standardised vs crude traffic hospitalisation rate per 100,000 (2021 ERP standard)**

| year | admissions | age_missing | crude_all | crude_known_age | asr | asr_lo | asr_hi | asr_index_2011 |
|---|---|---|---|---|---|---|---|---|
| 2011 | 34,033 | 0 | 152.3 | 152.3 | 150.4 | 148.8 | 152.0 | 100.0 |
| 2012 | 34,024 | 0 | 149.7 | 149.7 | 148.0 | 146.4 | 149.6 | 98.4 |
| 2013 | 35,001 | 0 | 151.3 | 151.3 | 150.0 | 148.5 | 151.6 | 99.7 |
| 2014 | 35,515 | 1 | 151.3 | 151.3 | 150.3 | 148.7 | 151.8 | 99.9 |
| 2015 | 37,082 | 0 | 155.7 | 155.7 | 154.8 | 153.3 | 156.4 | 102.9 |
| 2016 | 38,963 | 0 | 161.1 | 161.1 | 160.2 | 158.6 | 161.8 | 106.5 |
| 2017 | 39,339 | 0 | 160.0 | 160.0 | 159.0 | 157.5 | 160.6 | 105.7 |
| 2018 | 39,590 | 0 | 158.6 | 158.6 | 157.7 | 156.1 | 159.2 | 104.8 |
| 2019 | 39,866 | 0 | 157.4 | 157.4 | 156.6 | 155.0 | 158.1 | 104.1 |
| 2020 | 37,966 | 0 | 148.0 | 148.0 | 147.3 | 145.9 | 148.8 | 98.0 |
| 2021 | 39,505 | 0 | 153.8 | 153.8 | 153.8 | 152.3 | 155.3 | 102.2 |

'age_missing' admissions are dropped from the age-standardised rate (and from 'crude_known_age'); 'crude_all' is the site's crude rate (all admissions / all-ages ERP).

**1b. Same, by road user**

| road_user | crude_2011 | crude_2021 | crude_chg_pct | asr_2011 | asr_2021 | asr_chg_pct | asr_2011_13 | asr_2019_21 | asr_chg3_pct |
|---|---|---|---|---|---|---|---|---|---|
| Car driver | 49.0 | 51.9 | 5.9 | 48.7 | 51.9 | 6.5 | 47.7 | 50.7 | 6.3 |
| Car passenger | 21.7 | 17.5 | -19.4 | 21.4 | 17.5 | -18.3 | 20.9 | 17.9 | -14.1 |
| Motorcyclist | 33.9 | 34.6 | 2.1 | 32.7 | 34.6 | 5.6 | 33.2 | 34.3 | 3.5 |
| Pedal cyclist | 24.1 | 31.8 | 31.7 | 23.8 | 31.8 | 33.3 | 25.1 | 31.1 | 23.9 |
| Pedestrian | 12.3 | 9.1 | -26.3 | 12.5 | 9.1 | -27.1 | 12.0 | 9.3 | -22.0 |
| All road users | 152.3 | 153.8 | 1.0 | 150.4 | 153.8 | 2.2 | 149.5 | 152.6 | 2.1 |

**2c. Decomposition of the rise: population growth, ageing, age-specific rates**

| component | admissions | share_of_rise_pct |
|---|---|---|
| Population growth (2011 age structure held) | 5,096.4 | 93.1 |
| Population ageing (shift in age structure) | -491.5 | -9.0 |
| Change in age-specific rates | 867.1 | 15.8 |
| Change in admissions with missing age | 0.0 | 0.0 |
| Total | 5,472.0 | 100.0 |

Population (seven bands) grew 15.0% 2011 -> 2021; admissions with missing age: 0 (2011), 0 (2021).

**2d. Admissions per 100,000 by age band, 2011 vs 2021**

| age | adm_2011 | adm_2021 | pop_2011 | pop_2021 | rate_2011 | rate_2021 | rate_chg_pct | pop_chg_pct |
|---|---|---|---|---|---|---|---|---|
| 0-7 | 719 | 707 | 2,301,785 | 2,472,284 | 31.2 | 28.6 | -8.5 | 7.4 |
| 8-16 | 2,520 | 2,863 | 2,503,629 | 2,882,259 | 100.7 | 99.3 | -1.3 | 15.1 |
| 17-25 | 8,094 | 8,010 | 2,824,859 | 2,847,831 | 286.5 | 281.3 | -1.8 | 0.8 |
| 26-39 | 8,166 | 9,423 | 4,436,703 | 5,236,456 | 184.1 | 179.9 | -2.2 | 18.0 |
| 40-64 | 10,660 | 13,026 | 7,185,137 | 7,932,363 | 148.4 | 164.2 | 10.7 | 10.4 |
| 65-74 | 1,968 | 3,018 | 1,681,931 | 2,427,302 | 117.0 | 124.3 | 6.3 | 44.3 |
| 75+ | 1,906 | 2,458 | 1,405,980 | 1,886,917 | 135.6 | 130.3 | -3.9 | 34.2 |


**Interpretation.**
- Standardised 150.4 (2011) to 153.8 (2021) is +2.2%, against +1.0% crude. The 2011 interval (148.8-152.0) and 2021 interval (152.3-155.3) just do not overlap. Within-age risk did **not** improve. **Weakens ch1 C4 (ageing)** as an explanation for a flat rate: in this data older age bands have lower admission rates per head (65-74 124.3, 75+ 130.3 per 100,000 in 2021, against 281.3 at 17-25), so the shift in age structure *lowers* expected admissions (-491, which is -9.0% of the rise). The hypothesis in the file ("ageing pushes rates up") fails for admissions, though it holds for severity.
- **Supports ch1 C1 strongly for the count** (population growth at constant rates = 93.1% of the rise) and **supports C3 (road-user mix)**: standardised rates rose for cyclists (+33.3%, 23.8 to 31.8), car drivers (+6.5%) and motorcyclists (+5.6%) and fell for car passengers (-18.3%) and pedestrians (-27.1%). The standardised rate peaked at 160.2 in 2016 and was 156.6 in 2019 before the 2020 dip (147.3).
- The rise in within-age rates sits in 40-64 (+10.7%) and 65-74 (+6.3%); 0-39 and 75+ fell (-8.5% to -1.3%, 75+ -3.9%).

**Caveats.** Rates are per head of population, not per trip or per km. The NSW (2017) and Vic (2012) series breaks lower later counts, so +2.2% is probably a floor.

## Check 2. Shift-share of the +5,472 rise, 2011 to 2021 (ch1 C3, C4, C8)

**Question.** Which groups account for the rise?
**Method.** Change in admissions 2011 to 2021 by group, each as a share of +5,472. Decomposition 2c: population growth (2011 age structure held), shift in age structure, change in age-specific rates.

**2. Shift-share of the +5,472 rise (2011 -> 2021) by road_user**

| group | n_2011 | n_2021 | change | share_of_rise_pct | pct_change | share_2011_pct |
|---|---|---|---|---|---|---|
| Pedal cyclist | 5,391 | 8,163 | 2,772 | 50.7 | 51.4 | 15.8 |
| Car driver | 10,948 | 13,327 | 2,379 | 43.5 | 21.7 | 32.2 |
| Motorcyclist | 7,565 | 8,883 | 1,318 | 24.1 | 17.4 | 22.2 |
| Pick-up truck or van occupant | 247 | 341 | 94 | 1.7 | 38.1 | 0.7 |
| Heavy transport passenger | 52 | 56 | 4 | 0.1 | 7.7 | 0.2 |
| Other or unknown | 610 | 601 | -9 | -0.2 | -1.5 | 1.8 |
| Heavy transport unknown position | 55 | 36 | -19 | -0.3 | -34.5 | 0.2 |
| Bus occupant | 214 | 169 | -45 | -0.8 | -21.0 | 0.6 |
| Heavy transport driver | 455 | 383 | -72 | -1.3 | -15.8 | 1.3 |
| Car unknown position | 889 | 717 | -172 | -3.1 | -19.3 | 2.6 |
| Car passenger | 4,853 | 4,495 | -358 | -6.5 | -7.4 | 14.3 |
| Pedestrian | 2,754 | 2,334 | -420 | -7.7 | -15.3 | 8.1 |

**2. Shift-share of the +5,472 rise (2011 -> 2021) by age_group**

| group | n_2011 | n_2021 | change | share_of_rise_pct | pct_change | share_2011_pct |
|---|---|---|---|---|---|---|
| 40-64 | 10,660 | 13,026 | 2,366 | 43.2 | 22.2 | 31.3 |
| 26-39 | 8,166 | 9,423 | 1,257 | 23.0 | 15.4 | 24.0 |
| 65-74 | 1,968 | 3,018 | 1,050 | 19.2 | 53.4 | 5.8 |
| 75+ | 1,906 | 2,458 | 552 | 10.1 | 29.0 | 5.6 |
| 8-16 | 2,520 | 2,863 | 343 | 6.3 | 13.6 | 7.4 |
| Missing | 0 | 0 | 0 | 0.0 | – | 0.0 |
| 0-7 | 719 | 707 | -12 | -0.2 | -1.7 | 2.1 |
| 17-25 | 8,094 | 8,010 | -84 | -1.5 | -1.0 | 23.8 |

**2. Shift-share of the +5,472 rise (2011 -> 2021) by remoteness**

| group | n_2011 | n_2021 | change | share_of_rise_pct | pct_change | share_2011_pct |
|---|---|---|---|---|---|---|
| Major Cities | 21,870 | 26,355 | 4,485 | 82.0 | 20.5 | 64.3 |
| Regional | 10,461 | 11,407 | 946 | 17.3 | 9.0 | 30.7 |
| Missing | 546 | 629 | 83 | 1.5 | 15.2 | 1.6 |
| Remote | 1,156 | 1,114 | -42 | -0.8 | -3.6 | 3.4 |

**2. Shift-share of the +5,472 rise (2011 -> 2021) by sex**

| group | n_2011 | n_2021 | change | share_of_rise_pct | pct_change | share_2011_pct |
|---|---|---|---|---|---|---|
| Male | 22,321 | 25,788 | 3,467 | 63.4 | 15.5 | 65.6 |
| Female | 11,712 | 13,716 | 2,004 | 36.6 | 17.1 | 34.4 |
| intersex or indeterminate or missing | 0 | 1 | 1 | 0.0 | – | 0.0 |

**2b. Largest road user x age cells in the rise (top 12 and bottom 4)**

| road_user | age_group | n_2011 | n_2021 | change | share_of_rise_pct |
|---|---|---|---|---|---|
| Pedal cyclist | 40-64 | 2,017 | 3,393 | 1,376 | 25.1 |
| Car driver | 26-39 | 2,790 | 3,571 | 781 | 14.3 |
| Motorcyclist | 40-64 | 2,645 | 3,259 | 614 | 11.2 |
| Car driver | 40-64 | 3,472 | 4,036 | 564 | 10.3 |
| Pedal cyclist | 65-74 | 240 | 749 | 509 | 9.3 |
| Pedal cyclist | 8-16 | 861 | 1,250 | 389 | 7.1 |
| Car driver | 75+ | 883 | 1,254 | 371 | 6.8 |
| Car driver | 17-25 | 2,917 | 3,272 | 355 | 6.5 |
| Car driver | 65-74 | 813 | 1,119 | 306 | 5.6 |
| Motorcyclist | 26-39 | 2,174 | 2,479 | 305 | 5.6 |
| Motorcyclist | 65-74 | 161 | 402 | 241 | 4.4 |
| Pedal cyclist | 26-39 | 1,314 | 1,542 | 228 | 4.2 |
| Pedestrian | 75+ | 355 | 278 | -77 | -1.4 |
| Pedestrian | 8-16 | 373 | 283 | -90 | -1.6 |
| Pedestrian | 17-25 | 532 | 338 | -194 | -3.5 |
| Car passenger | 17-25 | 1,455 | 1,203 | -252 | -4.6 |


**Interpretation.**
- By road user: cyclists +2,772 (50.7% of the rise, from 15.8% of 2011 admissions), car drivers +2,379 (43.5%, from 32.2%), motorcyclists +1,318 (24.1%, from 22.2%). Cyclists and motorcyclists together supply 74.8% of the rise from 38.0% of the base. Pedestrians (-420), car passengers (-358) and car-unknown-position (-172) fell. **Supports ch1 C3 strongly** (the rise is two-wheelers). But car drivers also grew +21.7%, above population (+15.0%), so it is not only vulnerable users (the file already notes this).
- By age: 40-64 contributes 43.2% (+2,366), 26-39 23.0%, 65-74 19.2%, 75+ 10.1%. The largest single cell is cyclists 40-64 (+1,376, 25.1% of the rise); cyclists 65+ together are +707 (65-74 +509, 75+ +198). **Weakens ch1 C4** as the main story: older people are 29.3% of the rise but their shares of the 2011 base are 11.4%; the rise is mostly working-age (40-64 and 26-39 = 66.2%).
- By remoteness: Major Cities 82.0% (+4,485, +20.5%), Regional 17.3% (+946, +9.0%, from 30.7% of the base), Remote -42. **Weakens ch1 C8 (regional roads) as a source of the rise**; it may still matter for severity (not tested here). Residence-based.
- By sex: men 63.4%, women 36.6%; growth +15.5% vs +17.1% (women's share of admissions 34.4% in 2011).

**Caveats.** Cells are small for some road user x age combinations; counts are not exposure.

## Check 3. National trend excluding NSW and Vic (ch1 C7)

**Question.** How much of the national picture depends on the two states with series breaks, and what does each state show?
**Method.** State workbook, first block (traffic admissions by state, six-monthly), halves summed to years. The block has no suppressed ("n.p.") cells. State totals are 470 to 997 below the national `Hospitalisations` series in every year (state workbook excludes people who died in hospital within 30 days and may differ in coverage), so the two are compared as trends, not levels.

**3. Annual traffic admissions by state of residence (state workbook, sum of two half-years) and total excluding NSW and Vic**

| year | NSW | Vic | Qld | WA | SA | Tas | ACT | NT | Total (states) | National BITRE (raw sheet) | gap_state_minus_raw | Excl NSW+Vic |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2011 | 10,618 | 9,326 | 6,322 | 3,442 | 2,359 | 493 | 537 | 456 | 33,553 | 34,033 | -480 | 13,609 |
| 2012 | 11,121 | 8,098 | 6,813 | 3,493 | 2,311 | 536 | 601 | 496 | 33,469 | 34,024 | -555 | 14,250 |
| 2013 | 11,421 | 7,784 | 7,821 | 3,475 | 2,221 | 570 | 573 | 561 | 34,426 | 35,001 | -575 | 15,221 |
| 2014 | 11,313 | 8,523 | 7,725 | 3,154 | 2,381 | 646 | 542 | 575 | 34,859 | 35,515 | -656 | 15,023 |
| 2015 | 11,084 | 9,198 | 8,306 | 3,183 | 2,467 | 677 | 700 | 691 | 36,306 | 37,082 | -776 | 16,024 |
| 2016 | 11,474 | 10,360 | 8,702 | 3,031 | 2,654 | 657 | 654 | 709 | 38,241 | 38,963 | -722 | 16,407 |
| 2017 | 11,016 | 10,794 | 9,134 | 3,195 | 2,394 | 659 | 632 | 703 | 38,527 | 39,339 | -812 | 16,717 |
| 2018 | 9,794 | 11,453 | 9,381 | 3,274 | 2,489 | 781 | 712 | 832 | 38,716 | 39,590 | -874 | 17,469 |
| 2019 | 9,942 | 11,392 | 9,515 | 3,534 | 2,457 | 708 | 665 | 656 | 38,869 | 39,866 | -997 | 17,535 |
| 2020 | 9,274 | 9,884 | 9,801 | 3,636 | 2,503 | 778 | 629 | 787 | 37,292 | 37,966 | -674 | 18,134 |
| 2021 | 9,003 | 11,130 | 10,447 | 3,568 | 2,632 | 805 | 740 | 710 | 39,035 | 39,505 | -470 | 18,902 |

State workbook counts exclude people who died in hospital within 30 days and are suppressed ('n.p.') in 0 state/half-year cells of this block; 'gap_state_minus_raw' compares the state total with the national Hospitalisations series.

**3b. Change by state of residence**

| group | y2011 | y2016 | y2019 | y2021 | chg_2011_21_pct | chg_2011_16_pct | chg_2016_21_pct | chg_2019_21_pct |
|---|---|---|---|---|---|---|---|---|
| NSW | 10,618 | 11,474 | 9,942 | 9,003 | -15.2 | 8.1 | -21.5 | -9.4 |
| Vic | 9,326 | 10,360 | 11,392 | 11,130 | 19.3 | 11.1 | 7.4 | -2.3 |
| Qld | 6,322 | 8,702 | 9,515 | 10,447 | 65.2 | 37.6 | 20.1 | 9.8 |
| WA | 3,442 | 3,031 | 3,534 | 3,568 | 3.7 | -11.9 | 17.7 | 1.0 |
| SA | 2,359 | 2,654 | 2,457 | 2,632 | 11.6 | 12.5 | -0.8 | 7.1 |
| Tas | 493 | 657 | 708 | 805 | 63.3 | 33.3 | 22.5 | 13.7 |
| ACT | 537 | 654 | 665 | 740 | 37.8 | 21.8 | 13.1 | 11.3 |
| NT | 456 | 709 | 656 | 710 | 55.7 | 55.5 | 0.1 | 8.2 |
| Total (states) | 33,553 | 38,241 | 38,869 | 39,035 | 16.3 | 14.0 | 2.1 | 0.4 |
| Excl NSW+Vic | 13,609 | 16,407 | 17,535 | 18,902 | 38.9 | 20.6 | 15.2 | 7.8 |

**3c. Average stay (days per admission, state workbook), 2016-21 only**

| state | stay_2016-17 | stay_2018-19 | stay_2020-21 |
|---|---|---|---|
| NSW | 5.33 | 6.21 | 6.21 |
| Vic | 6.23 | 5.47 | 4.88 |
| Qld | 4.47 | 4.18 | 3.89 |
| WA | 6.60 | 4.83 | 5.70 |
| SA | 5.34 | 4.74 | 4.68 |
| Tas | 6.29 | 5.88 | 5.27 |
| ACT | 4.11 | 4.20 | 3.85 |
| NT | 5.52 | 6.11 | 5.04 |
| All states | 5.48 | 5.24 | 4.99 |

Bed days are comparable only from 2016. A large fall in a state's average stay would suggest more short-stay admissions (admission-practice change).


**Interpretation.**
- The breaks are visible: Vic falls 13.2% from 2011 (9,326) to 2012 (8,098); NSW falls 11.1% from 2017 (11,016) to 2018 (9,794). **Supports ch1 C7** (series breaks lower later counts) in direction and size: NSW is -15.2% 2011 to 2021, while Qld (+65.2%), Tas (+63.3%), NT (+55.7%) and ACT (+37.8%) rose strongly, Vic +19.3%, SA +11.6% and WA +3.7%.
- Excluding NSW and Vic, admissions rose from 13,609 to 18,902 (+38.9%) against +16.3% for all states. Without state populations (the ERP file is Australia only) a rate cannot be computed; for the rate of these states to be flat their combined population would have to have grown 38.9%, against 15.0% nationally, so a per-person rise outside NSW and Vic is very likely.
- The admission-practice hypothesis (ch1 C7: wider admission of short stays) is **only weakly testable**: average stay (2016-17 to 2020-21) fell in Qld (4.47 to 3.89), Vic (6.23 to 4.88), Tas (6.29 to 5.27) and SA (5.34 to 4.68), but rose in NSW (5.33 to 6.21), so a fall in stay is not specific to the high-growth states. Not conclusive either way.

**Caveats.** State of residence; 2020-21 lockdowns affect states differently; no state population or short-stay (0-1 day) split.

## Check 4. Car drivers vs car passengers (ch1 C3 note, occupancy hypothesis)

**Question.** Car drivers +22% against passengers -7%: is it fewer passengers per car?
**Method.** Counts and driver share of drivers plus passengers, by year and by age band.

**4. Car drivers vs car passengers admitted, by year**

| year | driver | passenger | unknown_position | driver_share_of_D+P_pct | drivers_per_passenger | driver_share_incl_unknown_pct |
|---|---|---|---|---|---|---|
| 2011 | 10,948 | 4,853 | 889 | 69.3 | 2.26 | 65.6 |
| 2012 | 10,806 | 4,738 | 895 | 69.5 | 2.28 | 65.7 |
| 2013 | 10,942 | 4,828 | 818 | 69.4 | 2.27 | 66.0 |
| 2014 | 11,122 | 4,625 | 728 | 70.6 | 2.40 | 67.5 |
| 2015 | 12,163 | 4,958 | 812 | 71.0 | 2.45 | 67.8 |
| 2016 | 13,194 | 5,103 | 808 | 72.1 | 2.59 | 69.1 |
| 2017 | 13,267 | 5,102 | 777 | 72.2 | 2.60 | 69.3 |
| 2018 | 13,595 | 5,206 | 864 | 72.3 | 2.61 | 69.1 |
| 2019 | 13,482 | 4,989 | 797 | 73.0 | 2.70 | 70.0 |
| 2020 | 12,217 | 4,344 | 731 | 73.8 | 2.81 | 70.7 |
| 2021 | 13,327 | 4,495 | 717 | 74.8 | 2.96 | 71.9 |

**4b. Car drivers vs passengers by age band, 2011-13 vs 2019-21 (yearly averages)**

| age | driver_2011_13 | passenger_2011_13 | driver_2019_21 | passenger_2019_21 | driver_chg_pct | passenger_chg_pct | drivers_per_pass_2011_13 | drivers_per_pass_2019_21 |
|---|---|---|---|---|---|---|---|---|
| 0-7 | 2.0 | 294.3 | 6.7 | 298.7 | 233.3 | 1.5 | 0.01 | 0.02 |
| 8-16 | 65.0 | 604.7 | 61.3 | 578.3 | -5.6 | -4.4 | 0.11 | 0.11 |
| 17-25 | 2,834.3 | 1,390.0 | 3,135.0 | 1,257.3 | 10.6 | -9.5 | 2.04 | 2.49 |
| 26-39 | 2,785.3 | 872.0 | 3,437.3 | 851.0 | 23.4 | -2.4 | 3.19 | 4.04 |
| 40-64 | 3,440.0 | 946.0 | 4,016.7 | 899.0 | 16.8 | -5.0 | 3.64 | 4.47 |
| 65-74 | 849.3 | 311.0 | 1,109.7 | 327.0 | 30.7 | 5.1 | 2.73 | 3.39 |
| 75+ | 922.7 | 388.3 | 1,242.0 | 398.0 | 34.6 | 2.5 | 2.38 | 3.12 |


**Interpretation.** Driver share of (drivers + passengers) rose steadily from 69.3% (2011) to 74.8% (2021); drivers per passenger from 2.26 to 2.96. The change occurs in every adult age band: drivers +10.6% (17-25) to +34.6% (75+), passengers -9.5% to +5.1%. "Car unknown position" fell from 889 to 717, too small a change to explain the rise of 2,379 in drivers. This is **consistent with the occupancy hypothesis** (fewer people per car, more solo trips) and with more driving per person, but it cannot separate the two; it **does not support** "car drivers rose because of vulnerable-user effects". **Caveat:** no exposure data; a rise in the share of single-occupant trips is a plausible but untested cause.

## Check 5. Older cyclists: counterparty mix, sex, remoteness, timing (ch2 C1-C7)

**Question.** Did the mix of crash types among older cyclists shift (falls vs cars vs fixed objects vs other cyclists), compared with cyclists 40-64 and with motorcyclists 65+? Who rose, where, and when?
**Method.** Shares of each group's admissions by counterparty, 2011-13 vs 2019-21 (yearly averages) and 2011 vs 2021, with the share of "Other and unspecified transport accidents" (coding-shift check) in each table. `small` marks cells with fewer than 30 cases in either 3-year totals (3yr†) or single years (1yr†).

**5. Counterparty mix of older cyclists (and comparators): 2011-13 vs 2019-21 yearly averages, and 2011 vs 2021**

| group | counterparty | n_2011_13 | n_2019_21 | growth_pct | share_2011_13 | share_2019_21 | dpp | p_3yr | share_2011 | share_2021 | dpp_2011_21 | p_1yr | small |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cyclists 65-74 | Non-collision (fall etc.) | 123.0 | 306.3 | 149.1 | 43.8 | 45.8 | 2.0 | 0.3233 | 43.3 | 44.2 | 0.9 | 0.8155 |  |
| Cyclists 65-74 | Car/ute/van | 63.0 | 131.0 | 107.9 | 22.4 | 19.6 | -2.8 | 0.0862 | 23.3 | 20.3 | -3.0 | 0.3146 |  |
| Cyclists 65-74 | Fixed object | 16.3 | 46.7 | 185.7 | 5.8 | 7.0 | 1.2 | 0.2548 | 7.5 | 6.9 | -0.6 | 0.7695 | 1yr† |
| Cyclists 65-74 | Another cyclist | 17.3 | 49.7 | 186.5 | 6.2 | 7.4 | 1.3 | 0.2321 | 5.0 | 8.7 | 3.7 | 0.0642 | 1yr† |
| Cyclists 65-74 | Heavy vehicle/bus | 5.7 | 6.3 | 11.8 | 2.0 | 0.9 | -1.1 | 0.0196 | 2.1 | 1.3 | -0.7 | 0.4092 | 3yr† 1yr† |
| Cyclists 65-74 | OTHER & UNSPECIFIED | 51.3 | 114.7 | 123.4 | 18.3 | 17.1 | -1.1 | 0.4692 | 17.9 | 17.2 | -0.7 | 0.8051 |  |
| Cyclists 75+ | Non-collision (fall etc.) | 49.3 | 97.0 | 96.6 | 50.0 | 40.6 | -9.4 | 0.0063 | 49.4 | 42.5 | -7.0 | 0.2518 |  |
| Cyclists 75+ | Car/ute/van | 21.3 | 55.7 | 160.9 | 21.6 | 23.3 | 1.7 | 0.5572 | 20.7 | 22.5 | 1.8 | 0.7279 | 1yr† |
| Cyclists 75+ | Fixed object | 3.7 | 18.3 | 400.0 | 3.7 | 7.7 | 4.0 | 0.0201 | 2.3 | 7.4 | 5.1 | 0.0857 | 3yr† 1yr† |
| Cyclists 75+ | Another cyclist | 3.7 | 16.7 | 354.5 | 3.7 | 7.0 | 3.3 | 0.0470 | 3.4 | 6.3 | 2.9 | 0.3104 | 3yr† 1yr† |
| Cyclists 75+ | Heavy vehicle/bus | 1.0 | 2.3 | 133.3 | 1.0 | 1.0 | -0.0 | 0.9582 | 0.0 | 1.1 | 1.1 | 0.3366 | 3yr† 1yr† |
| Cyclists 75+ | OTHER & UNSPECIFIED | 18.0 | 44.7 | 148.1 | 18.2 | 18.7 | 0.5 | 0.8606 | 20.7 | 17.5 | -3.1 | 0.5064 | 1yr† |
| Cyclists 65+ | Non-collision (fall etc.) | 172.3 | 403.3 | 134.0 | 45.4 | 44.4 | -1.0 | 0.5865 | 45.0 | 43.7 | -1.2 | 0.6937 |  |
| Cyclists 65+ | Car/ute/van | 84.3 | 186.7 | 121.3 | 22.2 | 20.6 | -1.6 | 0.2523 | 22.6 | 20.9 | -1.7 | 0.5030 |  |
| Cyclists 65+ | Fixed object | 20.0 | 65.0 | 225.0 | 5.3 | 7.2 | 1.9 | 0.0307 | 6.1 | 7.1 | 0.9 | 0.5555 | 1yr† |
| Cyclists 65+ | Another cyclist | 21.0 | 66.3 | 215.9 | 5.5 | 7.3 | 1.8 | 0.0452 | 4.6 | 8.0 | 3.4 | 0.0360 | 1yr† |
| Cyclists 65+ | Heavy vehicle/bus | 6.7 | 8.7 | 30.0 | 1.8 | 1.0 | -0.8 | 0.0364 | 1.5 | 1.3 | -0.3 | 0.7077 | 3yr† 1yr† |
| Cyclists 65+ | OTHER & UNSPECIFIED | 69.3 | 159.3 | 129.8 | 18.3 | 17.6 | -0.7 | 0.5999 | 18.7 | 17.3 | -1.3 | 0.5786 |  |
| Cyclists 40-64 | Non-collision (fall etc.) | 966.0 | 1,428.7 | 47.9 | 43.3 | 44.1 | 0.8 | 0.3178 | 43.1 | 45.5 | 2.4 | 0.0897 |  |
| Cyclists 40-64 | Car/ute/van | 525.7 | 653.7 | 24.4 | 23.6 | 20.2 | -3.4 | 0.0000 | 24.6 | 19.3 | -5.3 | 0.0000 |  |
| Cyclists 40-64 | Fixed object | 112.3 | 201.0 | 78.9 | 5.0 | 6.2 | 1.2 | 0.0016 | 4.8 | 6.0 | 1.2 | 0.0619 |  |
| Cyclists 40-64 | Another cyclist | 167.3 | 202.7 | 21.1 | 7.5 | 6.3 | -1.2 | 0.0018 | 6.9 | 6.0 | -1.0 | 0.1620 |  |
| Cyclists 40-64 | Heavy vehicle/bus | 27.0 | 17.7 | -34.6 | 1.2 | 0.5 | -0.7 | 0.0000 | 0.9 | 0.6 | -0.3 | 0.1514 | 1yr† |
| Cyclists 40-64 | OTHER & UNSPECIFIED | 396.7 | 676.7 | 70.6 | 17.8 | 20.9 | 3.1 | 0.0000 | 17.9 | 20.6 | 2.7 | 0.0154 |  |
| Motorcyclists 65+ | Non-collision (fall etc.) | 92.0 | 218.3 | 137.3 | 40.1 | 44.2 | 4.1 | 0.0739 | 40.4 | 45.9 | 5.5 | 0.1801 |  |
| Motorcyclists 65+ | Car/ute/van | 66.0 | 143.0 | 116.7 | 28.8 | 28.9 | 0.2 | 0.9359 | 31.5 | 30.5 | -1.0 | 0.7975 |  |
| Motorcyclists 65+ | Fixed object | 16.3 | 36.3 | 122.4 | 7.1 | 7.4 | 0.2 | 0.8460 | 5.9 | 6.6 | 0.7 | 0.7291 | 1yr† |
| Motorcyclists 65+ | Another cyclist | 0.3 | 2.0 | 500.0 | 0.1 | 0.4 | 0.3 | 0.3212 | 0.0 | 0.4 | 0.4 | 0.3735 | 3yr† 1yr† |
| Motorcyclists 65+ | Heavy vehicle/bus | 4.3 | 7.0 | 61.5 | 1.9 | 1.4 | -0.5 | 0.4095 | 1.5 | 1.0 | -0.5 | 0.5619 | 3yr† 1yr† |
| Motorcyclists 65+ | OTHER & UNSPECIFIED | 39.3 | 61.0 | 55.1 | 17.2 | 12.3 | -4.8 | 0.0026 | 16.3 | 10.3 | -5.9 | 0.0273 |  |
| Motorcyclists 40-64 | Non-collision (fall etc.) | 1,155.7 | 1,364.0 | 18.0 | 42.3 | 42.6 | 0.4 | 0.6239 | 42.5 | 43.1 | 0.7 | 0.6136 |  |
| Motorcyclists 40-64 | Car/ute/van | 717.7 | 857.3 | 19.5 | 26.2 | 26.8 | 0.5 | 0.4092 | 25.8 | 26.7 | 0.9 | 0.4487 |  |
| Motorcyclists 40-64 | Fixed object | 207.0 | 295.3 | 42.7 | 7.6 | 9.2 | 1.7 | 0.0001 | 7.3 | 9.5 | 2.2 | 0.0026 |  |
| Motorcyclists 40-64 | Another cyclist | 3.0 | 4.0 | 33.3 | 0.1 | 0.1 | 0.0 | 0.7669 | 0.2 | 0.1 | -0.1 | 0.3334 | 3yr† 1yr† |
| Motorcyclists 40-64 | Heavy vehicle/bus | 30.7 | 25.0 | -18.5 | 1.1 | 0.8 | -0.3 | 0.0189 | 0.9 | 0.7 | -0.2 | 0.4670 | 1yr† |
| Motorcyclists 40-64 | OTHER & UNSPECIFIED | 483.7 | 464.7 | -3.9 | 17.7 | 14.5 | -3.2 | 0.0000 | 18.6 | 14.1 | -4.5 | 0.0000 |  |

n = yearly average; shares in % of the group's admissions; dpp = change in share, percentage points; p = two-proportion z-test on the pooled counts (treats admissions as independent). 'OTHER & UNSPECIFIED' is the coding-shift check.

**5a. Group sizes**

| group | n_2011 | n_2021 | avg_2011_13 | avg_2019_21 | growth_pct |
|---|---|---|---|---|---|
| Cyclists 65-74 | 240 | 749 | 281.0 | 669.0 | 138.1 |
| Cyclists 75+ | 87 | 285 | 98.7 | 238.7 | 141.9 |
| Cyclists 65+ | 327 | 1,034 | 379.7 | 907.7 | 139.1 |
| Cyclists 40-64 | 2,017 | 3,393 | 2,230.3 | 3,239.7 | 45.3 |
| Motorcyclists 65+ | 203 | 514 | 229.3 | 494.0 | 115.4 |
| Motorcyclists 40-64 | 2,645 | 3,259 | 2,734.3 | 3,199.7 | 17.0 |


*Sex, remoteness and year-by-year detail for cyclists 65+:*

**5b. Cyclists 65+: sex and remoteness (residence), counts and shares**

| dim | group | avg_2011_13 | avg_2019_21 | growth_pct | share_2011_13 | share_2019_21 | n_2011 | n_2021 | growth_2011_21_pct |
|---|---|---|---|---|---|---|---|---|---|
| sex | Female | 76.0 | 194.7 | 156.1 | 20.0 | 21.4 | 58 | 199 | 243.1 |
| sex | Male | 303.7 | 713.0 | 134.8 | 80.0 | 78.6 | 269 | 835 | 210.4 |
| sex | intersex or indeterminate or missing | 0.0 | 0.0 | – | 0.0 | 0.0 | 0 | 0 | – |
| remoteness | Major Cities | 263.3 | 670.3 | 154.6 | 69.4 | 73.9 | 228 | 763 | 234.6 |
| remoteness | Missing | 3.3 | 5.7 | 70.0 | 0.9 | 0.6 | 2 | 2 | 0.0 |
| remoteness | Regional | 109.0 | 224.7 | 106.1 | 28.7 | 24.8 | 95 | 265 | 178.9 |
| remoteness | Remote | 4.0 | 7.0 | 75.0 | 1.1 | 0.8 | 2 | 4 | 100.0 |

**5c. Cyclists 65+: female share and Major Cities share by year**

| year | female | male | female_share_pct | major_cities_share_pct |
|---|---|---|---|---|
| 2011 | 58 | 269 | 17.7 | 69.7 |
| 2012 | 87 | 299 | 22.5 | 67.1 |
| 2013 | 83 | 343 | 19.5 | 71.1 |
| 2014 | 101 | 417 | 19.5 | 69.9 |
| 2015 | 112 | 432 | 20.6 | 76.1 |
| 2016 | 114 | 516 | 18.1 | 74.3 |
| 2017 | 144 | 496 | 22.5 | 72.0 |
| 2018 | 127 | 578 | 18.0 | 70.2 |
| 2019 | 156 | 587 | 21.0 | 75.1 |
| 2020 | 229 | 717 | 24.2 | 72.9 |
| 2021 | 199 | 835 | 19.2 | 73.8 |

**5d. When did the rise happen? 2011-19 vs 2020-21 (single years) and excess over the 2011-19 linear trend**

| group | y2011 | y2019 | y2020 | y2021 | rise_2011_21 | before_2020 | share_before_2020_pct | in_2020_21 | share_2020_21_pct | trend_slope_per_yr | trend_2020 | trend_2021 | actual_over_trend_2020 | actual_over_trend_2021 | over_trend_2020_pct | over_trend_2021_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cyclists 65-74 | 240 | 565 | 693 | 749 | 509 | 325 | 63.9 | 184 | 36.1 | 40.1 | 608.5 | 648.6 | 84.5 | 100.4 | 13.9 | 15.5 |
| Cyclists 75+ | 87 | 178 | 253 | 285 | 198 | 91 | 46.0 | 107 | 54.0 | 12.6 | 201.4 | 214.0 | 51.6 | 71.0 | 25.6 | 33.1 |
| Cyclists 65+ | 327 | 743 | 946 | 1,034 | 707 | 416 | 58.8 | 291 | 41.2 | 52.7 | 810.0 | 862.7 | 136.0 | 171.3 | 16.8 | 19.9 |
| Cyclists 40-64 | 2,017 | 2,995 | 3,331 | 3,393 | 1,376 | 978 | 71.1 | 398 | 28.9 | 116.9 | 3,211.2 | 3,328.1 | 119.8 | 64.9 | 3.7 | 2.0 |
| Motorcyclists 65+ | 203 | 516 | 452 | 514 | 311 | 313 | 100.6 | -2 | -0.6 | 37.9 | 525.0 | 562.9 | -73.0 | -48.9 | -13.9 | -8.7 |

share_before_2020 = (2019 - 2011) / (2021 - 2011); trend = OLS line through 2011-19 admissions.


**Interpretation.**
- **The older-cyclist rise is proportional across crash types.** For cyclists 65+ (counts +139%), no-collision falls +134.0% (172 to 403 a year; share 45.4% to 44.4%, p = 0.59), car collisions +121.3% (84 to 187; share 22.2% to 20.6%, p = 0.25), "other and unspecified" +129.8% (share 18.3% to 17.6%). **Supports ch2 C1 (more riding at the same risk per ride) and C3 (frailty: same falls, bigger consequences); does not support C4 or C5 as *trend drivers*** (the share of falls and of car collisions did not change), though falls (44%) remain the largest category in level, as the file says. The "other and unspecified" share is stable, so there is no sign of a coding shift for this group.
- **Fixed object and cyclist-cyclist grew faster**, as ch2 reported: fixed object +225.0% (20 to 65 a year; share 5.3% to 7.2%, p = 0.031) and another cyclist +215.9% (21 to 66; 5.5% to 7.3%, p = 0.045). The share shifts are about 2 percentage points each; with six categories tested this is weak-to-moderate evidence that path/obstacle conflict grew a little faster than the rest (**mild support for ch2 C4 path hazards**). Heavy-vehicle collisions are rare (6.7 to 8.7 a year; share 1.8% to 1.0%).
- **75+ alone** looks different (no-collision 50.0% to 40.6%, p = 0.006; fixed object 3.7% to 7.7%; another cyclist 3.7% to 7.0%) but the fixed-object and cyclist-cyclist cells are 11 to 55 cases per 3-year period (†). Treat as suggestive only. 65-74 is stable (no-collision 43.8% to 45.8%, p = 0.32; car 22.4% to 19.6%, p = 0.086).
- **Comparators.** Cyclists 40-64 show a different pattern: the car share fell 3.4 points (23.6% to 20.2%, p < 0.001) while "other and unspecified" rose 3.1 points (17.8% to 20.9%) and fixed object grew +78.9%: more of their rise is non-car and partly unclassified. Motorcyclists 65+ rose +115.4% with the same total shape as older cyclists (no-collision 40.1% to 44.2%, p = 0.074; car 28.8% to 28.9%), but their "other and unspecified" share fell 4.8 points (17.2% to 12.3%, p = 0.003), so part of the apparent rise in the no-collision share may be re-coding. **Supports ch2 C7 only partly**: older two-wheeler crashes share a mix but the cyclist-specific excess (fixed object, cyclist-cyclist) is absent in motorcyclists.
- **Sex.** Cyclists 65+: women +156.1% (76 to 195 a year), men +134.8% (304 to 713); women's share 20.0% to 21.4%; by year it ranges from 17.7% to 24.2% with no trend. No sign that the rise is a female story among the old (contrast with ch4: women +40.8% in 2020).
- **Remoteness (residence).** Major Cities +154.6% (263 to 670), Regional +106.1% (109 to 225); Major Cities share 69.4% to 73.9%. **Confirms ch2's remark that the rise is largest where separated infrastructure is most plausible; weakens a "missing network in the regions" story.** Remote cells are 4 to 7 a year (†).
- **Timing.** Cyclists 65-74: 63.9% of the 2011-21 rise (325 of 509) had happened by 2019; 75+: 46.0% (91 of 198), so 54.0% came in 2020-21; 65+ combined 58.8% (416 of 707). Cyclists 40-64: 71.1% before 2020. Against a straight line fitted to 2011-19, actual admissions were above trend by 16.8% (2020) and 19.9% (2021) for cyclists 65+ (75+: 25.6% and 33.1%; 65-74: 13.9% and 15.5%) but only 3.7% and 2.0% for cyclists 40-64. **Older cyclists therefore show a real step in 2020-21 that persisted into 2021, larger than middle-aged cyclists: supports an exposure/participation step (ch2 C1, plus e-bikes C2), and means pandemic effects cannot be ignored for 75+.** Older motorcyclists (65+) rose entirely before 2020 (100.6% of the rise by 2019; 2019 516, 2021 514), so there is no 2020-21 step: **weakens the idea that e-bikes hidden in "Motorcyclist" (ch2 C2, ch4 C8) inflate older motorcyclist counts after 2019.**

**Caveats.** Small cells (flagged); counterparty is derived from ICD-10-AM external-cause codes; p-values are optimistic (non-independent admissions); the 1-year and 3-year comparisons use different baselines. Counts are admissions, not people.

## Check 6. Month profile of older-cyclist admissions (ch2 C1, C6)

**Question.** Has the seasonal profile of older-cyclist admissions shifted, e.g. toward summer weekends (recreation)?
**Method.** Each period's monthly share of its admissions; chi-square on the month distribution against the 2011-13 shape (11 df, p-values optimistic because 2011-13 shares are themselves estimated from about 1,140 cases).

**6. Month profile, Cyclists 65+: % of each period's admissions in each month**

| month | 2011-13 | 2014-16 | 2017-19 | 2020 | 2021 |
|---|---|---|---|---|---|
| January | 9.3 | 8.2 | 8.9 | 6.9 | 8.7 |
| February | 9.1 | 8.7 | 9.0 | 7.2 | 7.2 |
| March | 10.5 | 9.2 | 9.4 | 5.9 | 9.0 |
| April | 9.1 | 8.3 | 8.6 | 11.6 | 9.7 |
| May | 8.8 | 9.2 | 7.3 | 8.7 | 7.9 |
| June | 6.8 | 8.3 | 7.2 | 9.5 | 6.8 |
| July | 6.5 | 6.5 | 7.4 | 7.2 | 7.1 |
| August | 6.7 | 7.3 | 7.5 | 7.3 | 9.5 |
| September | 6.4 | 6.7 | 7.1 | 8.6 | 8.6 |
| October | 8.3 | 9.6 | 9.1 | 9.8 | 9.1 |
| November | 7.6 | 8.2 | 9.4 | 9.7 | 8.1 |
| December | 10.9 | 9.8 | 9.1 | 7.6 | 8.4 |

**6b. Has the seasonal shape changed? chi-square comparing month distribution of period b with period a**

| group | a | b | warm_Oct_Mar_a | warm_Oct_Mar_b | spring_Sep_Nov_a | spring_Sep_Nov_b | winter_Jun_Aug_a | winter_Jun_Aug_b | chi2_vs_a_shape | df | p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cyclists 65+ | 2011-13 | 2017-19 | 55.7 | 54.9 | 22.2 | 25.7 | 20.0 | 22.0 | 33.2 | 11 | 0.0005 |
| Cyclists 65+ | 2011-13 | 2021 | 55.7 | 50.5 | 22.2 | 25.8 | 20.0 | 23.3 | 36.0 | 11 | 0.0002 |
| Cyclists 65+ | 2017-19 | 2021 | 54.9 | 50.5 | 25.7 | 25.8 | 22.0 | 23.3 | 17.6 | 11 | 0.0916 |
| Cyclists 65+ | 2017-19 | 2020 | 54.9 | 47.1 | 25.7 | 28.1 | 22.0 | 24.0 | 45.6 | 11 | 0.0000 |
| Cyclists 40-64 | 2011-13 | 2017-19 | 54.7 | 54.4 | 26.6 | 25.0 | 19.9 | 21.1 | 66.8 | 11 | 0.0000 |
| Cyclists 40-64 | 2011-13 | 2021 | 54.7 | 55.4 | 26.6 | 25.6 | 19.9 | 19.6 | 23.4 | 11 | 0.0155 |
| Cyclists 40-64 | 2017-19 | 2021 | 54.4 | 55.4 | 25.0 | 25.6 | 21.1 | 19.6 | 23.0 | 11 | 0.0174 |
| Cyclists 40-64 | 2017-19 | 2020 | 54.4 | 52.5 | 25.0 | 26.7 | 21.1 | 22.4 | 58.8 | 11 | 0.0000 |

Chi-square uses period a's month shares as the expected shape. Oct-Mar = southern-hemisphere warm half-year. Month is month of discharge-year admission as supplied; day of week is not available.

**6c. Cyclists 65+ admissions as % of cyclists 40-64 admissions, by month**

| period | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2011-13 | 19.0 | 17.8 | 19.4 | 16.3 | 18.7 | 18.1 | 18.2 | 15.4 | 14.0 | 14.1 | 14.5 | 19.3 |
| 2014-16 | 17.5 | 18.7 | 17.8 | 20.4 | 24.3 | 25.7 | 20.8 | 23.2 | 19.3 | 21.7 | 20.0 | 21.5 |
| 2017-19 | 23.0 | 23.5 | 22.0 | 23.2 | 20.6 | 25.0 | 25.8 | 23.9 | 23.5 | 23.8 | 26.0 | 26.6 |
| 2020 | 27.4 | 22.9 | 20.8 | 40.1 | 28.1 | 32.8 | 29.1 | 29.0 | 30.1 | 29.1 | 30.6 | 22.1 |
| 2021 | 26.3 | 24.3 | 27.8 | 33.1 | 30.8 | 30.6 | 36.9 | 41.2 | 31.8 | 29.3 | 31.6 | 28.0 |


**Interpretation.** The shape did change (2011-13 vs 2017-19: chi-square 33.2, p = 0.0005), but **not toward the warm season**: the share of admissions in October-March fell from 55.7% (2011-13) to 54.9% (2017-19) and 50.5% (2021), and the June-August share rose from 20.0% to 22.0% to 23.3%. Compared with cyclists 40-64 (October-March 54.7%, 54.4%, 55.4%; June-August 19.9%, 21.1%, 19.6%; shape also changed, chi-square 66.8), the older group became flatter across the year. Older admissions as a percentage of 40-64 admissions rose in every month, most in spring (November 14.5% to 26.0%, October 14.1% to 23.8%, September 14.0% to 23.5%, 2011-13 to 2017-19). In shape terms, the December-March share fell (December 10.9% to 9.1%, March 10.5% to 9.4%) and the September-November share rose (22.2% to 25.7%). **Weakens a "summer recreation" version of ch2 C1/C6** and fits a more year-round pattern (regular, utility or e-assisted riding), which is a hypothesis; the data cannot name the purpose of trips.

**Caveats.** Month is month of the admission record; monthly cells for 2011-13 are about 30-40 admissions; there is no day-of-week field; 2020 is distorted by lockdowns.

## Check 7. In-hospital deaths per 1,000 admitted, pedestrians vs others (ch3 C1, C2, C5)

**Question.** Is the pedestrian excess in in-hospital death rates present at every age, and does the age gradient hold within counterparty?
**Method.** 2011-19, rate = died / cases x 1,000, Wilson 95% CI. "Others" = all non-pedestrian road users. Ratio CI by the log method. Also the ch3 "penalty" (pedestrian rate / all-road-user rate including pedestrians).

**7. In-hospital deaths per 1,000 admitted, 2011-19: pedestrians vs all other road users, by age band (Wilson 95% CI; ratio CI by log method)**

| age | ped_cases | ped_died | ped_rate | ped_lo | ped_hi | others_cases | others_died | others_rate | others_lo | others_hi | ratio_ped_vs_others | ratio_lo | ratio_hi | all_users_rate | ratio_ped_vs_all_users | ci_overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0-7 | 1,247 | 20 | 16.0 | 10.4 | 24.6 | 5,382 | 25 | 4.6 | 3.1 | 6.8 | 3.45 | 1.92 | 6.20 | 6.8 | 2.36 | no |
| 8-16 | 2,703 | 18 | 6.7 | 4.2 | 10.5 | 19,162 | 56 | 2.9 | 2.3 | 3.8 | 2.28 | 1.34 | 3.87 | 3.4 | 1.97 | no |
| 17-25 | 4,199 | 63 | 15.0 | 11.7 | 19.1 | 69,066 | 258 | 3.7 | 3.3 | 4.2 | 4.02 | 3.05 | 5.28 | 4.4 | 3.42 | no |
| 26-39 | 4,541 | 49 | 10.8 | 8.2 | 14.2 | 76,615 | 237 | 3.1 | 2.7 | 3.5 | 3.49 | 2.57 | 4.74 | 3.5 | 3.06 | no |
| 40-64 | 6,228 | 110 | 17.7 | 14.7 | 21.2 | 102,630 | 387 | 3.8 | 3.4 | 4.2 | 4.68 | 3.80 | 5.78 | 4.6 | 3.87 | no |
| 65-74 | 2,371 | 73 | 30.8 | 24.6 | 38.5 | 20,125 | 149 | 7.4 | 6.3 | 8.7 | 4.16 | 3.15 | 5.48 | 9.9 | 3.12 | no |
| 75+ | 3,344 | 205 | 61.3 | 53.7 | 69.9 | 17,840 | 391 | 21.9 | 19.9 | 24.2 | 2.80 | 2.37 | 3.30 | 28.1 | 2.18 | no |
| All ages | 24,633 | 538 | 21.8 | 20.1 | 23.7 | 310,821 | 1,503 | 4.8 | 4.6 | 5.1 | 4.52 | 4.10 | 4.98 | 6.1 | 3.59 | no |

'others' = all non-pedestrian road users in Traffic. 'ratio_ped_vs_all_users' reproduces the ch3 'pedestrian penalty' (vs all road users incl. pedestrians).

**7b. Pedestrians: in-hospital deaths per 1,000 admitted by counterparty, under 65 vs 65+, 2011-19**

| counterparty | cases_<65 | died_<65 | rate_<65 | lo_<65 | hi_<65 | cases_65+ | died_65+ | rate_65+ | lo_65+ | hi_65+ |
|---|---|---|---|---|---|---|---|---|---|---|
| Car/ute/van | 16,537 | 209 | 12.6 | 11.0 | 14.5 | 5,046 | 233 | 46.2 | 40.7 | 52.3 |
| Another cyclist | 319‡ | 1 | 3.1 | 0.6 | 17.5 | 143‡ | 3 | 21.0 | 7.2 | 59.9 |
| Heavy vehicle/bus | 864 | 31 | 35.9 | 25.4 | 50.5 | 217 | 26 | 119.8 | 83.1 | 169.8 |
| Motorbike/2-3 wheeler | 401‡ | 1 | 2.5 | 0.4 | 14.0 | 103‡ | 7 | 68.0 | 33.3 | 133.7 |
| Pedestrian/animal | 78‡ | 2 | 25.6 | 7.1 | 88.8 | 35‡ | 1 | 28.6 | 5.1 | 145.3 |
| Other non-motor | 81‡ | 1 | 12.3 | 2.2 | 66.7 | 20†‡ | 3 | 150.0 | 52.4 | 360.4 |
| Train | 101 | 12 | 118.8 | 69.3 | 196.3 | 11†‡ | 2 | 181.8 | 51.4 | 477.0 |
| OTHER & UNSPECIFIED | 537‡ | 3 | 5.6 | 1.9 | 16.3 | 140‡ | 3 | 21.4 | 7.3 | 61.1 |
| ALL | 18,918 | 260 | 13.7 | 12.2 | 15.5 | 5,715 | 278 | 48.6 | 43.4 | 54.5 |

† fewer than 30 cases; ‡ fewer than 10 deaths.

**7c. Pedestrians: counterparty coding over time (share of admissions): Other & unspecified, car, heavy vehicle**

| period | ped<65_other_unspec_pct | ped<65_car_pct | ped<65_heavy_pct | ped65+_other_unspec_pct | ped65+_car_pct | ped65+_heavy_pct |
|---|---|---|---|---|---|---|
| 2011-13 | 2.7 | 87.6 | 4.7 | 2.6 | 88.6 | 3.8 |
| 2014-16 | 2.9 | 87.3 | 4.7 | 2.5 | 88.6 | 3.3 |
| 2017-19 | 3.0 | 87.6 | 4.0 | 2.5 | 88.4 | 3.5 |
| 2020-21 | 3.2 | 88.3 | 3.6 | 2.4 | 88.1 | 3.6 |

Checks that any shift in counterparty-specific death rates is not a coding shift.

**7d. Pedestrian in-hospital deaths per 1,000 admitted over time (3-year blocks)**

| period | all ages_rate | all ages_deaths | all ages_ci | 40-64_rate | 40-64_deaths | 40-64_ci | 75+_rate | 75+_deaths | 75+_ci |
|---|---|---|---|---|---|---|---|---|---|
| 2011-13 | 22.7 | 188 | 19.7-26.2 | 17.3 | 34 | 12.4-24.1 | 70.4 | 80 | 56.9-86.7 |
| 2014-16 | 22.9 | 186 | 19.9-26.4 | 22.9 | 47 | 17.3-30.4 | 55.0 | 63 | 43.2-69.7 |
| 2017-19 | 19.9 | 164 | 17.1-23.1 | 13.1 | 29 | 9.1-18.7 | 58.4 | 62 | 45.8-74.2 |


**Interpretation.**
- Pedestrians die at 21.8 per 1,000 (20.1-23.7) against 4.8 (4.6-5.1) for all other road users: ratio 4.52 (4.10-4.98). The ratio is significantly above 1 at **every** age: 3.45 (0-7), 2.28 (8-16), 4.02 (17-25), 3.49 (26-39), 4.68 (40-64), 4.16 (65-74), 2.80 (75+); every pedestrian interval is above the others' interval. **Supports ch3 C1 (unprotected body, impact energy) as the main cause of the pedestrian excess and weakens C2 as an explanation of it**: age adds a gradient (pedestrians 17.7 at 40-64, 30.8 at 65-74, 61.3 at 75+) but does not create the gap. The ch3 "penalty" values are confirmed (2.4, 2.0, 3.4, 3.1, 3.8 [3.87], 3.1, 2.2).
- Within counterparty the age gradient is strong: pedestrians hit by a car die at 12.6 (11.0-14.5) under 65 and 46.2 (40.7-52.3) at 65+ (3.7 times); hit by a heavy vehicle or bus 35.9 (25.4-50.5) and 119.8 (83.1-169.8). A heavy vehicle or bus raises the rate about 2.6 to 2.9 times over a car in both age groups (intervals do not overlap). **Supports ch3 C5 (heavy vehicles)** with the caveat that heavy vehicles/trains cause only 71 of 538 pedestrian in-hospital deaths. **Supports C2 for the age gradient** (frailty/low tolerance) as an independent effect.
- Other-and-unspecified is 2.4% to 3.2% of pedestrian admissions in every period (7c), so these death rates are not a coding artefact. Small counterparty cells (another cyclist, motorbike, pedestrian/animal, other non-motor, train 65+, other and unspecified) have under 10 deaths (‡); do not interpret them.
- Over time pedestrian 75+ rates are 70.4 (56.9-86.7), 55.0 (43.2-69.7), 58.4 (45.8-74.2) per 1,000 in 2011-13, 2014-16 and 2017-19, all intervals overlapping: **no detectable trend in severity per admission**, which **weakens ch3 C3 (SUV fleet change) as a cause visible in this data** (but the test has little power: 29 to 80 deaths per block, no vehicle type).

**Caveats.** Deaths exclude people who die at the scene or on the way; 2020-21 not used; "others" includes road users with very different crash types. Rates are per admission, not per head or trip.

## Check 8. Pedestrian vs others, Major Cities residents only (ch3 C7 sensitivity)

**Question.** Is the pedestrian excess an artefact of where people live (ambulance times, remoteness)?
**Method.** Check 7 repeated within Major Cities (residence), then pedestrians vs others by remoteness.

**8. Major Cities only: in-hospital deaths per 1,000 admitted, 2011-19, pedestrians vs all other road users, by age band**

| age | ped_cases | ped_died | ped_rate | ped_lo | ped_hi | others_cases | others_died | others_rate | others_lo | others_hi | ratio_ped_vs_others | ratio_lo | ratio_hi | ci_overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0-7 | 878 | 10 | 11.4 | 6.2 | 20.8 | 3,060 | 12 | 3.9 | 2.2 | 6.8 | 2.90 | 1.26 | 6.70 | yes |
| 8-16 | 2,028 | 13 | 6.4 | 3.8 | 10.9 | 10,505 | 28 | 2.7 | 1.8 | 3.8 | 2.40 | 1.25 | 4.63 | yes |
| 17-25 | 3,124 | 45 | 14.4 | 10.8 | 19.2 | 42,113 | 135 | 3.2 | 2.7 | 3.8 | 4.49 | 3.21 | 6.28 | no |
| 26-39 | 3,361 | 30 | 8.9 | 6.3 | 12.7 | 52,690 | 133 | 2.5 | 2.1 | 3.0 | 3.54 | 2.38 | 5.25 | no |
| 40-64 | 4,667 | 80 | 17.1 | 13.8 | 21.3 | 69,369 | 202 | 2.9 | 2.5 | 3.3 | 5.89 | 4.55 | 7.61 | no |
| 65-74 | 1,868 | 59 | 31.6 | 24.6 | 40.5 | 13,038 | 82 | 6.3 | 5.1 | 7.8 | 5.02 | 3.61 | 6.99 | no |
| 75+ | 2,666 | 168 | 63.0 | 54.4 | 72.9 | 12,055 | 225 | 18.7 | 16.4 | 21.2 | 3.38 | 2.78 | 4.10 | no |
| All ages | 18,592 | 405 | 21.8 | 19.8 | 24.0 | 202,830 | 817 | 4.0 | 3.8 | 4.3 | 5.41 | 4.81 | 6.09 | no |

**8b. Deaths per 1,000 admitted by remoteness of residence (all ages), 2011-19**

| remoteness | group | cases | died | rate | lo | hi |
|---|---|---|---|---|---|---|
| Major Cities | Pedestrian | 18,592 | 405 | 21.8 | 19.8 | 24.0 |
| Major Cities | All others | 202,830 | 817 | 4.0 | 3.8 | 4.3 |
| Regional | Pedestrian | 4,487 | 88 | 19.6 | 15.9 | 24.1 |
| Regional | All others | 91,531 | 573 | 6.3 | 5.8 | 6.8 |
| Remote | Pedestrian | 715‡ | 8 | 11.2 | 5.7 | 21.9 |
| Remote | All others | 9,810 | 50 | 5.1 | 3.9 | 6.7 |
| Missing | Pedestrian | 839 | 37 | 44.1 | 32.2 | 60.2 |
| Missing | All others | 6,650 | 63 | 9.5 | 7.4 | 12.1 |

Residence-based. Remote/Missing cells are small.


**Interpretation.** In Major Cities pedestrians die at 21.8 per 1,000 (19.8-24.0) against 4.0 (3.8-4.3) for others: ratio **5.41 (4.81-6.09)**, larger than nationally (4.52). The excess is significant in every age band from 17 up (17-25 4.49; 26-39 3.54; 40-64 5.89; 65-74 5.02; 75+ 3.38 [2.78-4.10]); in 0-7 and 8-16 the intervals overlap (small counts, 10 and 13 deaths). Pedestrians 75+ in Major Cities: 63.0 (54.4-72.9). **The pedestrian excess is not a remoteness or ambulance-time artefact: weakens ch3 C7 as an explanation of the rate gap and supports C1.** Pedestrians' rate is similar across Major Cities (21.8) and Regional (19.6); other road users' rate is higher outside cities (6.3 Regional vs 4.0 Major Cities), so the *ratio* is smaller in Regional areas (3.1) because rural car crashes are more deadly. Remote and Missing cells are small.

**Caveats.** Residence-based; some Major Cities residents are hurt elsewhere.

## Check 9. Pedestrian length of stay, 2016-21 (ch3 C2, C5)

**Question.** How does stay vary by age and counterparty?
**Method.** Survivors' bed days / survivors, 2016-21. No variance is available (aggregated cells), so no intervals; small cells flagged.

**9. Length of stay of survivors (days), 2016-21: pedestrians vs all other road users, by age band**

| age | ped_survivors | ped_stay_days | others_survivors | others_stay_days | all_users_stay_days | ped_minus_others_days |
|---|---|---|---|---|---|---|
| 0-7 | 740 | 4.2 | 3,585 | 2.9 | 3.1 | 1.3 |
| 8-16 | 1,702 | 4.1 | 13,851 | 2.6 | 2.8 | 1.4 |
| 17-25 | 2,399 | 7.6 | 46,935 | 4.0 | 4.2 | 3.5 |
| 26-39 | 2,909 | 8.3 | 54,052 | 4.1 | 4.3 | 4.2 |
| 40-64 | 4,095 | 11.9 | 73,102 | 5.1 | 5.5 | 6.8 |
| 65-74 | 1,552 | 15.6 | 15,643 | 7.2 | 8.0 | 8.4 |
| 75+ | 1,871 | 19.2 | 12,793 | 9.9 | 11.1 | 9.3 |
| All ages | 15,268 | 10.5 | 219,961 | 4.9 | 5.2 | 5.7 |

Stay = (bed days - died bed days) / survivors admitted. Cells are aggregated; no variance or median is available, so no confidence interval can be given and means are pulled up by a few very long stays.

**9b. Pedestrian survivors' stay (days) by counterparty, 2016-21, under 65 vs 65+ vs 75+ vs all ages**

| counterparty | stay_<65 | n_<65 | stay_65+ | n_65+ | stay_75+ | n_75+ | stay_all | n_all |
|---|---|---|---|---|---|---|---|---|
| Car/ute/van | 8.1 | 10,400 | 17.3 | 3,025 | 19.0 | 1,660 | 10.1 | 13,425 |
| Another cyclist | 5.6 | 203 | 8.8 | 92 | 9.6 | 39 | 6.6 | 295 |
| Heavy vehicle/bus | 20.7 | 472 | 25.9 | 122 | 26.6 | 60 | 21.8 | 594 |
| Motorbike/2-3 wheeler | 7.8 | 248 | 25.6 | 58 | 38.3 | 24† | 11.2 | 306 |
| Pedestrian/animal | 4.5 | 56 | 19.5 | 28† | 20.3 | 21† | 9.5 | 84 |
| Other non-motor | 9.1 | 54 | 4.6 | 10† | 3.8 | 8† | 8.4 | 64 |
| Train | 27.4 | 54 | 16.1 | 9† | 11.7 | 3† | 25.8 | 63 |
| OTHER & UNSPECIFIED | 5.8 | 358 | 20.1 | 79 | 17.5 | 56 | 8.3 | 437 |

**9c. Pedestrian survivors' stay (days) and survivors n, by counterparty x age band, 2016-21**

| counterparty | 0-7 | 8-16 | 17-25 | 26-39 | 40-64 | 65-74 | 75+ |
|---|---|---|---|---|---|---|---|
| Car/ute/van | 4.3 (665) | 4.0 (1,539) | 7.0 (2,138) | 8.0 (2,526) | 11.2 (3,532) | 15.2 (1,365) | 19.0 (1,660) |
| Heavy vehicle/bus | 3.2 (16†) | 6.6 (64) | 20.4 (74) | 15.4 (143) | 31.9 (175) | 25.2 (62) | 26.6 (60) |
| OTHER & UNSPECIFIED | 2.2 (18†) | 1.9 (41) | 4.2 (65) | 5.9 (96) | 8.0 (138) | 26.2 (23†) | 17.5 (56) |
| Non-collision (fall etc.) | – | – | – | – | – | – | – |

† fewer than 30 survivors in the cell.

**9d. Pedestrians: 'Other & unspecified' share and stay, 2016-18 vs 2019-21**

| period | ped<65_other_unspec_pct | ped<65_stay | ped65+_other_unspec_pct | ped65+_stay |
|---|---|---|---|---|
| 2016-18 | 2.9 | 8.9 | 2.3 | 17.9 |
| 2019-21 | 3.1 | 8.1 | 2.3 | 17.1 |


**Interpretation.** Pedestrians stay longer than other road users in every age band, and the gap widens with age: +1.3 days at 0-7 (4.2 vs 2.9), +3.5 at 17-25, +6.8 at 40-64 (11.9 vs 5.1), +8.4 at 65-74 (15.6 vs 7.2), +9.3 at 75+ (19.2 vs 9.9; all-user average 11.1 as on the site). All ages: 10.5 vs 4.9 days. By counterparty (all ages): heavy vehicle or bus 21.8 days (594 survivors) vs car 10.1 (13,425). The heavy-vehicle gap is present at working age (40-64: 31.9 vs 11.2 days) and at 65+ (65-74: 25.2 vs 15.2; 75+: 26.6 vs 19.0, 60 survivors), so it is not an age mix effect. The 75+ gap to cars is 7.6 days, narrower than at 40-64 (20.7 days). **Supports ch3 C5 (heavy vehicles) and C2 (age gradient in stay); consistent with C1** (high-energy impacts cause multiple severe injuries). "Other and unspecified" is 2.3% to 3.1% of pedestrian admissions in 2016-18 and 2019-21 (9d), so no coding shift. The two corrected ch3 cells are in the table above (26.6 and 19.0, not 26.9 and 19.3).

**Caveats.** Means only; a few very long stays raise means; heavy-vehicle cells are 16 to 175 survivors; train cells are 3 to 54 survivors. Bed-day counting is only comparable from 2016.

## Check 10. Pedestrians' share of road deaths vs in-hospital deaths (ch3 C7)

**Question.** Pedestrians are 26.4% of in-hospital deaths (538 of 2,041); what share of all road deaths are they?
**Method.** ARDD deaths (within 30 days, anywhere) 2011-19 against BITRE in-hospital deaths 2011-19 (definitions differ). ARDD records remoteness (crash location) for almost every death only from 2017, so the area comparison uses 2017-19.

**10. Pedestrians in ARDD deaths vs in-hospital deaths, 2011-19**

| measure | pedestrians | all | ped_share_pct |
|---|---|---|---|
| ARDD road deaths (within 30 days, any place), 2011-19 | 1,505.0 | 10,957.0 | 13.7 |
| BITRE in-hospital deaths, 2011-19 | 538.0 | 2,041.0 | 26.4 |
| In-hospital deaths as % of ARDD deaths | 35.7 | 18.6 | – |

Rows 1-2 are counts; row 3 is a percentage.

**10b. By age band**

| age | ardd_ped | ardd_all | ardd_ped_share_pct | hosp_ped | hosp_all | hosp_ped_share_pct | ped_hosp_as_pct_of_ardd | all_hosp_as_pct_of_ardd |
|---|---|---|---|---|---|---|---|---|
| 0-16 | 117 | 564 | 20.7 | 38 | 119 | 31.9 | 32.5 | 21.1 |
| 17-25 | 185 | 2,228 | 8.3 | 63 | 321 | 19.6 | 34.1 | 14.4 |
| 26-39 | 228 | 2,383 | 9.6 | 49 | 286 | 17.1 | 21.5 | 12.0 |
| 40-64 | 423 | 3,426 | 12.3 | 110 | 497 | 22.1 | 26.0 | 14.5 |
| 65-74 | 175 | 968 | 18.1 | 73 | 222 | 32.9 | 41.7 | 22.9 |
| 75+ | 377 | 1,379 | 27.3 | 205 | 596 | 34.4 | 54.4 | 43.2 |

**10c. Same by road user (approximate mapping of ARDD categories)**

| road_user | ardd_deaths | hospital_deaths | hospital_as_pct_of_ardd | ardd_share_pct | hospital_share_pct |
|---|---|---|---|---|---|
| Pedestrian | 1,505 | 538 | 35.7 | 13.7 | 26.4 |
| Pedal cyclist | 335 | 114 | 34.0 | 3.1 | 5.6 |
| Motorcyclist | 1,897 | 306 | 16.1 | 17.3 | 15.0 |
| Car driver (ARDD 'Driver': incl. trucks) | 5,098 | 644 | 12.6 | 46.5 | 31.6 |
| Car passenger (ARDD 'Passenger') | 2,084 | 325 | 15.6 | 19.0 | 15.9 |

BITRE car driver excludes truck drivers; ARDD 'Driver' includes them, so that row is only indicative.

**10e. 2017-19 only, by area (ARDD = crash location, BITRE = residence)**

| area | ardd_ped | ardd_all | ardd_ped_share_pct | hosp_ped | hosp_all | hosp_ped_share_pct | ped_hosp_as_pct_of_ardd | all_hosp_as_pct_of_ardd |
|---|---|---|---|---|---|---|---|---|
| All areas | 498 | 3,544 | 14.1 | 164 | 593 | 27.7 | 32.9 | 16.7 |
| Major Cities | 339 | 1,221 | 27.8 | 130 | 366 | 35.5 | 38.3 | 30.0 |
| Outside Major Cities | 150 | 2,283 | 6.6 | 22 | 194 | 11.3 | 14.7 | 8.5 |

ARDD remoteness is missing for 50% of 2011-16 deaths, so earlier years are not used. 2017-19 unknown remoteness: 40 of 3544 ARDD deaths (excluded from the Major Cities / outside rows).


**Interpretation.**
- Pedestrians are **13.7%** (1,505 of 10,957) of road deaths in the ARDD but **26.4%** of in-hospital deaths: nearly double. Of pedestrian deaths 35.7% occur in hospital (as counted by BITRE), against 18.6% for all road users. Pedal cyclists look like pedestrians (34.0%); motorcyclists (16.1%) and car occupants (12.6-15.6%) do not. The share is stable by year (24.0% to 29.2%).
- **Most of the gap is who dies after reaching hospital, and it shrinks sharply in cities.** In 2017-19, in Major Cities, pedestrians are 27.8% of ARDD deaths (339 of 1,221) and 35.5% of in-hospital deaths (130 of 366); outside Major Cities 6.6% and 11.3%. Nationally in 2017-19 the figures are 14.1% and 27.7%. So the "1 in 4 in-hospital deaths" (ch3) is an in-hospital, mostly urban figure, while nationally "1 in 7 road deaths" is right. **Supports ch3 C7** as a contributor to the headline: the in-hospital share overstates pedestrians' share of all deaths because rural/high-speed car and motorcycle deaths happen mostly before hospital. It does not undo the rate excess in check 7-8.
- The 75+ figures: pedestrians 27.3% of ARDD deaths and 34.4% of in-hospital deaths; 54.4% of pedestrian ARDD deaths aged 75+ died in hospital against 43.2% for all road users 75+.

**Caveats.** ARDD = deaths within 30 days, crash location; BITRE = died in hospital during the admission, residence. BITRE car driver excludes truck drivers; ARDD "Driver" includes them (row indicative). 2017-19 Major Cities ARDD counts exclude 40 deaths with unknown remoteness.

## Check 11. Difference-in-differences against other causes of injury, March-June 2020 (ch4 C1, C2)

**Question.** How much of the April 2020 fall in crash admissions was shared with all hospital activity?
**Method.** The same workbook holds other causes: "Medical events" (non-injury admissions), "All other trauma events", "Non-traffic" (road-vehicle crashes off public roads, road user not recorded; definition as given in ch4, not re-verified), "Other transport", "Unknown traffic". Percentage change 2020 vs 2019 by month. DiD = traffic % change minus comparator % change, in percentage points (negative = traffic fell more). Placebo = March-June 2019 vs 2018.

**11. Monthly admissions 2020 vs 2019 by cause of injury, March-June**

| cause | Mar_2019 | Mar_2020 | Mar_pct | Apr_2019 | Apr_2020 | Apr_pct | May_2019 | May_2020 | May_pct | Jun_2019 | Jun_2020 | Jun_pct | MarJun_2019 | MarJun_2020 | MarJun_pct | placebo_2019_vs_2018_pct | DiD_pp_vs_traffic | Apr_pct_of_traffic_fall |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Traffic | 3,576 | 3,205 | -10.4 | 3,488 | 2,357 | -32.4 | 3,355 | 2,900 | -13.6 | 3,116 | 3,024 | -3.0 | 13,535 | 11,486 | -15.1 | -0.5 | 0.0 | 100.0 |
| Medical events | 821,578 | 780,706 | -5.0 | 766,605 | 538,891 | -29.7 | 864,266 | 673,555 | -22.1 | 780,467 | 775,785 | -0.6 | 3,232,916 | 2,768,937 | -14.4 | 2.2 | -0.8 | 91.6 |
| All other trauma events | 41,554 | 39,606 | -4.7 | 39,771 | 30,753 | -22.7 | 42,363 | 36,680 | -13.4 | 39,043 | 39,050 | 0.0 | 162,731 | 146,089 | -10.2 | 1.0 | -4.9 | 69.9 |
| Non-traffic | 1,337 | 1,467 | 9.7 | 1,545 | 1,406 | -9.0 | 1,236 | 1,678 | 35.8 | 1,158 | 1,849 | 59.7 | 5,276 | 6,400 | 21.3 | 3.2 | -36.4 | 27.7 |
| Other transport | 140 | 149 | 6.4 | 157 | 85 | -45.9 | 113 | 99 | -12.4 | 104 | 98 | -5.8 | 514 | 431 | -16.1 | 1.8 | 1.0 | 141.4 |
| Unknown traffic | 482 | 532 | 10.4 | 530 | 428 | -19.2 | 555 | 447 | -19.5 | 473 | 443 | -6.3 | 2,040 | 1,850 | -9.3 | -4.0 | -5.8 | 59.4 |

Traffic = Cause 'Traffic'; 'Non-traffic' = road-vehicle crashes off public roads (definition as given in ch4, not re-verified); 'Other transport' = other transport accidents; 'Medical events' = non-injury admissions; 'All other trauma events'. DiD_pp_vs_traffic = traffic % change minus the cause's % change (negative = traffic fell by less). placebo = Mar-Jun 2019 vs 2018.

**11b. Traffic vs the two non-transport comparators combined (medical events + all other trauma)**

| month | traffic_pct | medical_plus_other_trauma_pct | DiD_pp | ratio_of_ratios |
|---|---|---|---|---|
| March | -10.4 | -5.0 | -5.4 | 0.943 |
| April | -32.4 | -29.4 | -3.1 | 0.957 |
| May | -13.6 | -21.7 | 8.1 | 1.103 |
| June | -3.0 | -0.6 | -2.4 | 0.976 |
| Mar-Jun | -15.1 | -14.2 | -1.0 | 0.989 |

**11c. By road user: % change 2020 vs 2019 and difference from the combined non-transport comparators**

| road_user | Apr_pct | Apr_DiD_pp_vs_comparators | Apr_comparators_pct | Mar-Jun_pct | Mar-Jun_DiD_pp_vs_comparators | Mar-Jun_comparators_pct |
|---|---|---|---|---|---|---|
| Car driver | -42.9 | -13.5 | -29.4 | -24.9 | -10.7 | -14.2 |
| Car passenger | -52.7 | -23.3 | -29.4 | -28.0 | -13.9 | -14.2 |
| Motorcyclist | -37.5 | -8.2 | -29.4 | -12.1 | 2.0 | -14.2 |
| Pedal cyclist | 15.9 | 45.2 | -29.4 | 17.1 | 31.3 | -14.2 |
| Pedestrian | -59.8 | -30.5 | -29.4 | -37.8 | -23.6 | -14.2 |
| All road users | -32.4 | -3.1 | -29.4 | -15.1 | -1.0 | -14.2 |


**Interpretation.**
- April 2020: traffic -32.4%, medical events -29.7%, all other trauma -22.7%, unknown traffic -19.2%, non-traffic -9.0%. The **comparator falls are 92% (medical) and 70% (other trauma) of the traffic fall**; only 2.7 and 9.7 points are traffic-specific. March-June combined: traffic -15.1%, medical -14.4%, other trauma -10.2%, DiD -0.8 and -4.9 points; against the two non-transport comparators pooled (dominated by medical events) -1.0. The placebo shows normal year-to-year movement of -0.5% (traffic), +2.2% (medical), +1.0% (other trauma), so DiD differences under about 3 points are noise. **Supports ch4 C2 (hospital activity and admission practice) strongly for the *aggregate* April trough; the file's wording ("roughly a third could be system-wide") reads the gap rather than the match: about 70% to 92% of the fall is shared.** Note, though, that other trauma and medical admissions also fell for real reasons (sport stopped, elective lists cut), so neither is a clean control.
- **By road user the road-specific effect is large:** compared with the pooled comparators (-29.4% in April), pedestrians are 30.5 points lower, car passengers 23.3, car drivers 13.5, motorcyclists 8.2, and cyclists 45.2 points *higher* (+15.9%). Over March-June: pedestrians -23.6 points, passengers -13.9, drivers -10.7, motorcyclists +2.0, cyclists +31.3. **Supports ch4 C1 (travel collapse) for pedestrians and car occupants; the near-zero all-traffic DiD hides offsetting road-user effects (cyclists up, everyone else down).**
- Non-traffic crashes: -9.0% in April then +35.8% (May), +59.7% (June), +21.3% over March-June against traffic -15.1% (a 36.4-point gap): **supports ch4 C9 (off-road riding and driving rose, outside the "traffic" definition)** as a live hypothesis; road user is not recorded so cyclists cannot be isolated.

**Caveats.** Medical events is about 800,000 admissions a month and dominates any pooled comparator; hospital-wide admission falls partly reflect avoidance of care, not fewer injuries. DiD assumes the two series would have moved in parallel without the pandemic; the placebo supports that for 2018-19 only.

## Check 12. Cyclists, April-December 2020 vs 2019 and the 2015-19 average (ch4 C3, C4, C7)

**Question.** What kind of cyclist admissions rose, and was it already rising (Jan-Mar 2020 control) or lasting (2021 control)?
**Method.** Cyclists (Traffic, Hospitalisations). Apr-Dec 2020 against Apr-Dec 2019 and the 2015-19 average of the same months, by counterparty, sex, age, sex x age and remoteness. Controls: Jan-Mar 2020 vs Jan-Mar 2019 (before lockdowns), Apr-Dec 2021 and Jan-Mar 2021 vs 2019. Cells with fewer than 30 cases in the 2019 cell flagged.

**12. Cyclists Apr-Dec 2020 vs 2019 and vs 2015-19 average, by counterparty**

| group | n_2019 | avg_2015_19 | n_2020 | chg | pct_vs_2019 | pct_vs_2015_19 | share_of_total_rise_pct | JanMar20_pct | AprDec21_pct | JanMar21_pct | n_JanMar19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL CYCLISTS | 5,187 | 4,987.6 | 6,425 | 1,238 | 23.9 | 28.8 | 100.0 | -9.8 | 13.8 | 7.0 | 2,115 |
| Non-collision (fall etc.) | 2,164 | 2,143.6 | 3,025 | 861 | 39.8 | 41.1 | 69.5 | -8.6 | 23.6 | 13.7 | 906 |
| Car/ute/van | 1,131 | 1,110.4 | 1,198 | 67 | 5.9 | 7.9 | 5.4 | -11.7 | -0.1 | -2.0 | 454 |
| Fixed object | 300 | 285.4 | 370 | 70 | 23.3 | 29.6 | 5.7 | -3.0 | 11.3 | -1.5 | 134 |
| Another cyclist | 274 | 250.6 | 234 | -40 | -14.6 | -6.6 | -3.2 | -8.2 | -4.4 | 16.4 | 110 |
| Heavy vehicle/bus | 28† | 41.2 | 38 | 10 | 35.7 | -7.8 | 0.8 | -66.7 | 17.9 | 33.3 | 12† |
| Motorbike/2-3 wheeler | 18† | 11.2 | 13† | -5 | -27.8 | 16.1 | -0.4 | -60.0 | -38.9 | 20.0 | 5† |
| Pedestrian/animal | 51 | 54.2 | 55 | 4 | 7.8 | 1.5 | 0.3 | -6.1 | 45.1 | -27.3 | 33 |
| Other non-motor | 7† | 8.8 | 3† | -4 | -57.1 | -65.9 | -0.3 | 100.0 | -42.9 | 400.0 | 1† |
| Train | 1† | 1.4 | 0† | -1 | -100.0 | -100.0 | -0.1 | 100.0 | -100.0 | -100.0 | 1† |
| Not applicable | 0† | 0.0 | 0† | 0 | – | – | 0.0 | – | – | – | 0† |
| OTHER & UNSPECIFIED | 1,213 | 1,080.8 | 1,489 | 276 | 22.8 | 37.8 | 22.3 | -11.5 | 13.6 | 3.7 | 459 |

Cyclists, Traffic, Hospitalisations, patient residence. pct_vs_2019 and pct_vs_2015_19 are for Apr-Dec 2020; JanMar20 / AprDec21 / JanMar21 are the control windows (% change vs the same months of 2019). share_of_total_rise = this row's Apr-Dec 2020 change / total cyclist change. † = under 30 cases in 2019 cell.

**12. Cyclists Apr-Dec 2020 vs 2019 and vs 2015-19 average, by sex**

| group | n_2019 | avg_2015_19 | n_2020 | chg | pct_vs_2019 | pct_vs_2015_19 | share_of_total_rise_pct | JanMar20_pct | AprDec21_pct | JanMar21_pct | n_JanMar19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL CYCLISTS | 5,187 | 4,987.6 | 6,425 | 1,238 | 23.9 | 28.8 | 100.0 | -9.8 | 13.8 | 7.0 | 2,115 |
| Female | 1,065 | 1,051.2 | 1,499 | 434 | 40.8 | 42.6 | 35.1 | -1.1 | 19.5 | 2.7 | 452 |
| Male | 4,122 | 3,936.0 | 4,925 | 803 | 19.5 | 25.1 | 64.9 | -12.2 | 12.3 | 8.1 | 1,663 |
| intersex or indeterminate or missing | 0† | 0.4 | 1† | 1 | – | 150.0 | 0.1 | – | – | – | 0† |

**12. Cyclists Apr-Dec 2020 vs 2019 and vs 2015-19 average, by age group**

| group | n_2019 | avg_2015_19 | n_2020 | chg | pct_vs_2019 | pct_vs_2015_19 | share_of_total_rise_pct | JanMar20_pct | AprDec21_pct | JanMar21_pct | n_JanMar19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL CYCLISTS | 5,187 | 4,987.6 | 6,425 | 1,238 | 23.9 | 28.8 | 100.0 | -9.8 | 13.8 | 7.0 | 2,115 |
| 0-7 | 142 | 141.0 | 196 | 54 | 38.0 | 39.0 | 4.4 | 1.6 | 9.2 | 1.6 | 61 |
| 8-16 | 776 | 705.4 | 1,095 | 319 | 41.1 | 55.2 | 25.8 | -4.5 | 20.0 | 20.4 | 265 |
| 17-25 | 521 | 534.6 | 597 | 76 | 14.6 | 11.7 | 6.1 | -18.6 | 2.9 | -9.0 | 210 |
| 26-39 | 1,125 | 1,098.0 | 1,252 | 127 | 11.3 | 14.0 | 10.3 | -7.5 | -3.0 | -2.8 | 464 |
| 40-64 | 2,092 | 2,033.2 | 2,528 | 436 | 20.8 | 24.3 | 35.2 | -11.1 | 15.2 | 8.7 | 903 |
| 65-74 | 397 | 353.0 | 549 | 152 | 38.3 | 55.5 | 12.3 | -14.3 | 40.8 | 13.1 | 168 |
| 75+ | 134 | 122.4 | 208 | 74 | 55.2 | 69.9 | 6.0 | 2.3 | 62.7 | 52.3 | 44 |
| Missing | 0† | 0.0 | 0† | 0 | – | – | 0.0 | – | – | – | 0† |

**12. Cyclists Apr-Dec 2020 vs 2019 and vs 2015-19 average, by remoteness**

| group | n_2019 | avg_2015_19 | n_2020 | chg | pct_vs_2019 | pct_vs_2015_19 | share_of_total_rise_pct | JanMar20_pct | AprDec21_pct | JanMar21_pct | n_JanMar19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL CYCLISTS | 5,187 | 4,987.6 | 6,425 | 1,238 | 23.9 | 28.8 | 100.0 | -9.8 | 13.8 | 7.0 | 2,115 |
| Major Cities | 3,939 | 3,797.2 | 4,980 | 1,041 | 26.4 | 31.1 | 84.1 | -10.9 | 15.8 | 8.0 | 1,619 |
| Missing | 165 | 124.2 | 127 | -38 | -23.0 | 2.3 | -3.1 | 34.0 | -51.5 | -18.9 | 53 |
| Regional | 1,000 | 988.4 | 1,244 | 244 | 24.4 | 25.9 | 19.7 | -11.2 | 20.1 | 5.5 | 421 |
| Remote | 83 | 77.8 | 74 | -9 | -10.8 | -4.9 | -0.7 | -13.6 | -31.3 | 18.2 | 22† |

**12. Cyclists Apr-Dec 2020 vs 2019 and vs 2015-19 average, by sex x age**

| group | n_2019 | avg_2015_19 | n_2020 | chg | pct_vs_2019 | pct_vs_2015_19 | share_of_total_rise_pct | JanMar20_pct | AprDec21_pct | JanMar21_pct | n_JanMar19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL CYCLISTS | 5,187 | 4,987.6 | 6,425 | 1,238 | 23.9 | 28.8 | 100.0 | -9.8 | 13.8 | 7.0 | 2,115 |
| Female / 0-7 | 47 | 45.2 | 78 | 31 | 66.0 | 72.6 | 2.5 | -17.4 | 27.7 | -13.0 | 23† |
| Female / 8-16 | 113 | 107.6 | 183 | 70 | 61.9 | 70.1 | 5.7 | 4.5 | 15.0 | 0.0 | 44 |
| Female / 17-25 | 100 | 115.2 | 129 | 29 | 29.0 | 12.0 | 2.3 | 9.8 | 3.0 | -9.8 | 41 |
| Female / 26-39 | 272 | 260.8 | 297 | 25 | 9.2 | 13.9 | 2.0 | 12.7 | -6.6 | -2.7 | 110 |
| Female / 40-64 | 428 | 431.6 | 618 | 190 | 44.4 | 43.2 | 15.4 | -2.7 | 32.5 | 18.0 | 183 |
| Female / 65-74 | 86 | 74.2 | 164 | 78 | 90.7 | 121.0 | 6.3 | -28.6 | 53.5 | -14.3 | 42 |
| Female / 75+ | 19† | 16.6 | 30 | 11 | 57.9 | 80.7 | 0.9 | -44.4 | 42.1 | -55.6 | 9† |
| Male / 0-7 | 95 | 95.8 | 118 | 23 | 24.2 | 23.2 | 1.9 | 13.2 | 0.0 | 10.5 | 38 |
| Male / 8-16 | 663 | 597.8 | 912 | 249 | 37.6 | 52.6 | 20.1 | -6.3 | 20.8 | 24.4 | 221 |
| Male / 17-25 | 421 | 419.2 | 467 | 46 | 10.9 | 11.4 | 3.7 | -25.4 | 2.6 | -8.9 | 169 |
| Male / 26-39 | 853 | 837.2 | 955 | 102 | 12.0 | 14.1 | 8.2 | -13.8 | -1.9 | -2.8 | 354 |
| Male / 40-64 | 1,664 | 1,601.4 | 1,910 | 246 | 14.8 | 19.3 | 19.9 | -13.2 | 10.8 | 6.4 | 720 |
| Male / 65-74 | 311 | 278.8 | 385 | 74 | 23.8 | 38.1 | 6.0 | -9.5 | 37.3 | 22.2 | 126 |
| Male / 75+ | 115 | 105.8 | 178 | 63 | 54.8 | 68.2 | 5.1 | 14.3 | 66.1 | 80.0 | 35 |

**12b. Cyclists: counterparty shares of Apr-Dec admissions by year (coding-shift check)**

| year | other_unspec_share_AprDec_pct | other_unspec_share_year_pct | noncollision_share_AprDec_pct | car_share_AprDec_pct |
|---|---|---|---|---|
| 2011 | 21.5 | 21.8 | 43.3 | 23.2 |
| 2012 | 22.9 | 22.0 | 42.3 | 22.9 |
| 2013 | 21.0 | 20.6 | 43.9 | 22.7 |
| 2014 | 21.8 | 21.0 | 44.8 | 21.4 |
| 2015 | 21.7 | 21.1 | 43.4 | 22.2 |
| 2016 | 20.5 | 20.7 | 43.5 | 22.5 |
| 2017 | 21.0 | 20.3 | 43.1 | 23.2 |
| 2018 | 21.7 | 21.1 | 43.3 | 21.6 |
| 2019 | 23.4 | 22.9 | 41.7 | 21.8 |
| 2020 | 23.2 | 22.7 | 47.1 | 18.6 |
| 2021 | 23.4 | 22.7 | 45.3 | 19.1 |

**12c. Cyclists by month: non-collision and car-collision admissions, 2019-21**

| month | noncoll_2019 | noncoll_2020 | noncoll_2021 | car_2019 | car_2020 | car_2021 |
|---|---|---|---|---|---|---|
| Jan | 309 | 280 | 380 | 133 | 99 | 133 |
| Feb | 297 | 293 | 301 | 138 | 147 | 143 |
| Mar | 300 | 255 | 349 | 183 | 155 | 169 |
| Apr | 269 | 390 | 306 | 145 | 97 | 150 |
| May | 227 | 348 | 278 | 143 | 136 | 151 |
| Jun | 180 | 307 | 237 | 98 | 146 | 114 |
| Jul | 204 | 253 | 240 | 115 | 118 | 97 |
| Aug | 204 | 303 | 340 | 111 | 120 | 100 |
| Sep | 265 | 370 | 350 | 114 | 132 | 121 |
| Oct | 280 | 364 | 353 | 147 | 160 | 117 |
| Nov | 288 | 358 | 278 | 146 | 147 | 111 |
| Dec | 247 | 332 | 293 | 112 | 142 | 169 |


**Interpretation.**
- **Counterparty.** Of the +1,238 (+23.9%; +28.8% against the 2015-19 average): non-collision falls +861 (+39.8%; 69.5% of the rise), "other and unspecified" +276 (+22.8%; 22.3%), fixed object +70 (+23.3%), car collisions +67 (+5.9%; 5.4%), another cyclist -40 (-14.6%). **Supports ch4 C3 (exposure boom: more riding, more falls) and C4 (novice/returning riders) over C5 (faster driving):** cyclist-car collisions barely moved (+5.9% vs 2019, +7.9% vs 2015-19). Nuance: monthly car collisions fell in April (97 vs 145) and May (136 vs 143) but were above 2019 in every month from June (+0.7% in November to +49% in June, +27% in December), so "only slightly higher from June" in the file understates June and December. "Other and unspecified" is 21.0% to 23.4% of Apr-Dec cyclist admissions in every year (12b), so the rise in falls is not a re-coding artefact; its own +22.8% rise moves with the total.
- **Controls.** Jan-Mar 2020 cyclists were -9.8% (pre-lockdown, so no pre-existing surge); in 2021 they stayed high: Apr-Dec +13.8%, Jan-Mar +7.0%, with non-collision falls +23.6% and car collisions -0.1% (Apr-Dec 2021). **The rise in falls outlasted lockdown, while the small rise in car collisions did not (-0.1% in Apr-Dec 2021): supports ch4 C3 and weakens C5.**
- **Sex.** Women +40.8% (+434; 35.1% of the rise) vs men +19.5% (+803); against 2015-19: +42.6% vs +25.1%. Before lockdown women were flat (-1.1%) while men fell (-12.2%); in Apr-Dec 2021 women +19.5%, men +12.3%. Women 65-74 nearly doubled (+90.7%, 86 to 164). **Supports ch4 C3/C4** (new or returning riders, which the cited survey links to women).
- **Age.** 8-16 +41.1% (+319, 25.8% of the rise), 75+ +55.2% (n 134 to 208), 65-74 +38.3%, 0-7 +38.0%, 40-64 +20.8% (largest absolute share, 35.2%), 26-39 +11.3%, 17-25 +14.6%. Persistence in Apr-Dec 2021: 75+ +62.7%, 65-74 +40.8%, 40-64 +15.2%, 8-16 +20.0%, 26-39 -3.0%. Children's rise halved by 2021; **the older riders' rise did not** (consistent with check 5).
- **Remoteness.** Major Cities +26.4% (84.1% of the rise), Regional +24.4%, Remote -10.8% (83 to 74), Missing -23.0%; the rise is urban/regional, as ch4 says.
- **Sex x age.** Largest: women 40-64 +44.4% (+190), men 8-16 +37.6% (+249), men 40-64 +14.8% (+246). Women 75+ cells are small (19†).

**Caveats.** Residence, not crash location; "Traffic" excludes off-road paths and trails; admissions are not riders or rides. Sub-cells with <30 cases are marked †.

## Check 13. Cyclist length of stay by counterparty, 2019 vs 2020 (ch4 C4)

**Question.** Did stays shorten because falls became milder, or because the mix changed?
**Method.** Survivors' bed days / survivors. Apr-Dec shown; whole-year decomposition beneath. Decomposition: change in the mean = (change in counterparty weights x 2019 stays) + (2020 weights x change in stays within counterparty).

**13. Cyclist survivors' stay (days) by counterparty, 2019 vs 2020, Apr-Dec**

| counterparty | n_2019 | stay_2019 | n_2020 | stay_2020 | diff_days | pct_diff |
|---|---|---|---|---|---|---|
| Non-collision (fall etc.) | 2,164 | 2.8 | 3,025 | 2.4 | -0.4 | -15.8 |
| Car/ute/van | 1,131 | 4.1 | 1,198 | 4.1 | -0.0 | -0.5 |
| Fixed object | 300 | 4.0 | 370 | 3.1 | -0.9 | -22.2 |
| Another cyclist | 274 | 3.1 | 234 | 3.2 | 0.1 | 2.9 |
| Heavy vehicle/bus | 28† | 4.6 | 38 | 7.6 | 3.0 | 65.8 |
| Motorbike/2-3 wheeler | 18† | 2.1 | 13† | 4.9 | 2.8 | 133.2 |
| Pedestrian/animal | 51 | 6.0 | 55 | 8.5 | 2.6 | 43.4 |
| Other non-motor | 7† | 3.6 | 3† | 1.0 | -2.6 | -72.0 |
| Train | 1† | 1.0 | 0† | – | – | – |
| Not applicable | 0† | – | 0† | – | – | – |
| OTHER & UNSPECIFIED | 1,213 | 2.6 | 1,489 | 2.4 | -0.3 | -10.2 |
| ALL | 5,187 | 3.2 | 6,425 | 2.9 | -0.3 | -10.3 |

**13b. Decomposition of the change in mean stay, Apr-Dec**

| stay_2019 | stay_2020 | total_change | from_counterparty_mix | from_within_counterparty_stay |
|---|---|---|---|---|
| 3.20 | 2.87 | -0.33 | -0.05 | -0.28 |

**13b. Decomposition of the change in mean stay, whole year**

| stay_2019 | stay_2020 | total_change | from_counterparty_mix | from_within_counterparty_stay |
|---|---|---|---|---|
| 3.13 | 2.96 | -0.17 | -0.04 | -0.13 |

**13c. Cyclist survivors' stay (days) by age band, Apr-Dec 2019 vs 2020**

| age | n_2019 | stay_2019 | n_2020 | stay_2020 | diff_days |
|---|---|---|---|---|---|
| 0-7 | 142 | 1.7 | 196 | 1.3 | -0.3 |
| 8-16 | 776 | 1.5 | 1,095 | 2.0 | 0.5 |
| 17-25 | 521 | 2.6 | 597 | 1.8 | -0.8 |
| 26-39 | 1,125 | 2.6 | 1,252 | 2.2 | -0.4 |
| 40-64 | 2,092 | 3.5 | 2,528 | 3.1 | -0.3 |
| 65-74 | 397 | 6.3 | 549 | 4.9 | -1.4 |
| 75+ | 134 | 8.5 | 208 | 7.7 | -0.8 |


**Interpretation.** Mean stay for Apr-Dec fell 3.20 to 2.87 days (-0.33; whole year 3.13 to 2.96). Only -0.05 of the -0.33 is the changed counterparty mix; -0.28 is shorter stay *within* categories: non-collision falls 2.8 to 2.4 days (n 2,164 to 3,025), fixed object 4.0 to 3.1, other and unspecified 2.6 to 2.4, but car collisions unchanged (4.1 to 4.1). By age: 65-74 6.3 to 4.9, 40-64 3.5 to 3.1, 17-25 2.6 to 1.8, but 8-16 rose 1.5 to 2.0. **Weakly supports ch4 C4** (the extra falls were on average milder, as expected if new or occasional riders were hurt) **and ch4 C2** (hospital pressure to discharge early or a lower admission threshold). The two are not separable here: the unchanged stay after car collisions argues against a hospital-wide discharge change, which slightly favours milder falls. Cells for heavy vehicle, motorbike, train and "other non-motor" have fewer than 30 cases (†) and swing widely (e.g. 4.6 to 7.6 days after heavy vehicles, n = 28 and 38).

**Caveats.** Means only, no intervals; admission threshold may have changed in 2020.

## Check 14. Single-vehicle share for car drivers and motorcyclists, Apr-Dec 2019 vs 2020 (ch4 C5)

**Question.** Did single-vehicle crashes (non-collision + fixed object) hold up while multi-vehicle crashes fell, as expected if driving became faster/riskier on empty roads?
**Method.** Counts and shares by year (2017-21 for the baseline), Apr-Dec and April; Wilson interval for the share; two-proportion test for 2019 vs 2020; share excluding "Other and unspecified" and the share of that category.

**14. Single-vehicle (non-collision + fixed object) share of admissions, by year**

| road_user | window | year | total | single_vehicle | sv_share_pct | ci_lo | ci_hi | multi_vehicle | other_unspec_share_pct | sv_share_excl_other_pct |
|---|---|---|---|---|---|---|---|---|---|---|
| Car driver | Apr-Dec | 2017 | 10,016 | 3,704 | 37.0 | 36.0 | 37.9 | 6,202 | 1.1 | 37.4 |
| Car driver | Apr-Dec | 2018 | 10,325 | 3,820 | 37.0 | 36.1 | 37.9 | 6,386 | 1.2 | 37.4 |
| Car driver | Apr-Dec | 2019 | 10,211 | 3,714 | 36.4 | 35.4 | 37.3 | 6,370 | 1.2 | 36.8 |
| Car driver | Apr-Dec | 2020 | 9,111 | 3,662 | 40.2 | 39.2 | 41.2 | 5,355 | 1.0 | 40.6 |
| Car driver | Apr-Dec | 2021 | 9,885 | 3,656 | 37.0 | 36.0 | 37.9 | 6,118 | 1.1 | 37.4 |
| Car driver | April | 2017 | 1,046 | 375 | 35.9 | 33.0 | 38.8 | 660 | 1.1 | 36.2 |
| Car driver | April | 2018 | 1,040 | 363 | 34.9 | 32.1 | 37.9 | 664 | 1.2 | 35.3 |
| Car driver | April | 2019 | 1,117 | 411 | 36.8 | 34.0 | 39.7 | 696 | 0.9 | 37.1 |
| Car driver | April | 2020 | 638 | 287 | 45.0 | 41.2 | 48.9 | 344 | 1.1 | 45.5 |
| Car driver | April | 2021 | 1,173 | 409 | 34.9 | 32.2 | 37.6 | 751 | 1.1 | 35.3 |
| Motorcyclist | Apr-Dec | 2017 | 6,504 | 3,240 | 49.8 | 48.6 | 51.0 | 2,169 | 16.8 | 59.9 |
| Motorcyclist | Apr-Dec | 2018 | 6,529 | 3,329 | 51.0 | 49.8 | 52.2 | 2,087 | 17.0 | 61.5 |
| Motorcyclist | Apr-Dec | 2019 | 6,716 | 3,246 | 48.3 | 47.1 | 49.5 | 2,255 | 18.1 | 59.0 |
| Motorcyclist | Apr-Dec | 2020 | 6,582 | 3,627 | 55.1 | 53.9 | 56.3 | 1,870 | 16.5 | 66.0 |
| Motorcyclist | Apr-Dec | 2021 | 6,504 | 3,415 | 52.5 | 51.3 | 53.7 | 2,071 | 15.7 | 62.2 |
| Motorcyclist | April | 2017 | 778 | 380 | 48.8 | 45.3 | 52.4 | 257 | 18.1 | 59.7 |
| Motorcyclist | April | 2018 | 843 | 468 | 55.5 | 52.1 | 58.8 | 244 | 15.5 | 65.7 |
| Motorcyclist | April | 2019 | 805 | 426 | 52.9 | 49.5 | 56.3 | 245 | 16.6 | 63.5 |
| Motorcyclist | April | 2020 | 503 | 288 | 57.3 | 52.9 | 61.5 | 139 | 15.1 | 67.4 |
| Motorcyclist | April | 2021 | 779 | 412 | 52.9 | 49.4 | 56.4 | 243 | 15.9 | 62.9 |
| Pedal cyclist | Apr-Dec | 2017 | 5,114 | 2,495 | 48.8 | 47.4 | 50.2 | 1,546 | 21.0 | 61.7 |
| Pedal cyclist | Apr-Dec | 2018 | 5,007 | 2,455 | 49.0 | 47.6 | 50.4 | 1,464 | 21.7 | 62.6 |
| Pedal cyclist | Apr-Dec | 2019 | 5,187 | 2,464 | 47.5 | 46.1 | 48.9 | 1,510 | 23.4 | 62.0 |
| Pedal cyclist | Apr-Dec | 2020 | 6,425 | 3,395 | 52.8 | 51.6 | 54.1 | 1,541 | 23.2 | 68.8 |
| Pedal cyclist | Apr-Dec | 2021 | 5,901 | 3,009 | 51.0 | 49.7 | 52.3 | 1,514 | 23.4 | 66.5 |
| Pedal cyclist | April | 2017 | 619 | 289 | 46.7 | 42.8 | 50.6 | 195 | 21.8 | 59.7 |
| Pedal cyclist | April | 2018 | 668 | 340 | 50.9 | 47.1 | 54.7 | 186 | 21.3 | 64.6 |
| Pedal cyclist | April | 2019 | 667 | 309 | 46.3 | 42.6 | 50.1 | 187 | 25.6 | 62.3 |
| Pedal cyclist | April | 2020 | 773 | 441 | 57.1 | 53.5 | 60.5 | 140 | 24.8 | 75.9 |
| Pedal cyclist | April | 2021 | 700 | 348 | 49.7 | 46.0 | 53.4 | 194 | 22.6 | 64.2 |

multi_vehicle = collision with a car, heavy vehicle, motorbike, cyclist, pedestrian, other vehicle or train (excludes 'Other & unspecified' and 'Not applicable').

**14b. Apr-Dec (and April) 2019 vs 2020: single-vehicle and multi-vehicle counts and shares**

| road_user | window | total_2019 | total_2020 | total_chg_pct | sv_2019 | sv_2020 | sv_chg_pct | multi_2019 | multi_2020 | multi_chg_pct | sv_share_2019 | sv_share_2020 | dpp | p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Car driver | Apr-Dec | 10,211 | 9,111 | -10.8 | 3,714 | 3,662 | -1.4 | 6,370 | 5,355 | -15.9 | 36.4 | 40.2 | 3.8 | 0.0000 |
| Car driver | April | 1,117 | 638 | -42.9 | 411 | 287 | -30.2 | 696 | 344 | -50.6 | 36.8 | 45.0 | 8.2 | 0.0007 |
| Motorcyclist | Apr-Dec | 6,716 | 6,582 | -2.0 | 3,246 | 3,627 | 11.7 | 2,255 | 1,870 | -17.1 | 48.3 | 55.1 | 6.8 | 0.0000 |
| Motorcyclist | April | 805 | 503 | -37.5 | 426 | 288 | -32.4 | 245 | 139 | -43.3 | 52.9 | 57.3 | 4.3 | 0.1254 |
| Pedal cyclist | Apr-Dec | 5,187 | 6,425 | 23.9 | 2,464 | 3,395 | 37.8 | 1,510 | 1,541 | 2.1 | 47.5 | 52.8 | 5.3 | 0.0000 |
| Pedal cyclist | April | 667 | 773 | 15.9 | 309 | 441 | 42.7 | 187 | 140 | -25.1 | 46.3 | 57.1 | 10.7 | 0.0000 |


**Interpretation.**
- **Car drivers.** Single-vehicle admissions held (3,714 to 3,662, -1.4%) while multi-vehicle fell -15.9% (6,370 to 5,355) and all fell -10.8%; the single-vehicle share rose 36.4% to 40.2% (+3.8 points, p < 0.0001). In April the share went from 36.8% to 45.0% (+8.2 points, p = 0.0007; single-vehicle -30.2% vs multi-vehicle -50.6%). The 2019 value is not unusual (2017 37.0%, 2018 37.0%, 2021 37.0%), but the 2020 value is above all of them (95% interval 39.2-41.2). The "other and unspecified" share is 1.0-1.2% every year, so it is not a coding shift.
- **Motorcyclists.** Single-vehicle admissions +11.7% (3,246 to 3,627) while multi-vehicle -17.1% and total -2.0%; share 48.3% to 55.1% (+6.8 points, p < 0.0001); 2017-18 were 49.8% and 51.0%, 2021 52.5%. In April the share rose 52.9% to 57.3% (+4.3 points, p = 0.13, not significant). The "other and unspecified" share dropped 18.1% to 16.5%; excluding it the single-vehicle share is 59.0% to 66.0%.
- For comparison, cyclists 47.5% to 52.8% (+5.3 points).
- **Supports ch4 C5 moderately for car occupants and motorcyclists**: single-vehicle admissions did not fall even though travel fell by tens of percent (the file cites 27-35%), so per-trip single-vehicle risk rose. It is **not specific to speeding**: multi-vehicle encounters necessarily fall faster when roads empty (the file says so), and the motorcycle rise fits more recreational riding (or hidden e-bikes, ch4 C8) as well. Check 12 shows cyclist-car collisions did not rise, so any speed effect did not reach cyclists.

**Caveats.** No exposure; no speed field; "single-vehicle" is a counterparty-code proxy.

## Cross-chapter reading: which causes the checks support or weaken

| Chapter / cause | Result | Check |
|---|---|---|
| Ch1 C1 population growth | Strongly supports the count (93.1% of the rise) | 1, 2c |
| Ch1 C4 ageing | Weakened: ageing lowers expected admissions (-9.0% of rise); within-age rate rose +2.2%, not fell | 1, 2c, 2d |
| Ch1 C3 vulnerable-user mix | Strongly supported (cyclists + motorcyclists = 74.8% of the rise); not the whole story (car drivers 43.5%) | 1b, 2 |
| Ch1 C8 regional roads | Weakened as a source of the rise (Regional +9.0%, 17.3% of rise) | 2 |
| Ch1 C7 measurement | Supported: NSW -11.1% 2017 to 2018, Vic -13.2% 2011 to 2012; ex NSW+Vic the rise is +38.9% | 3 |
| Ch1 occupancy (drivers up, passengers down) | Consistent (driver share 69.3% to 74.8%), not testable further | 4 |
| Ch2 C1 more riding | Supported (proportional growth across counterparties; flatter seasonality; step in 2020-21) | 5, 6 |
| Ch2 C3 frailty | Supported for level (see check 7, 9 for severity), neutral for trend | 5, 7, 9 |
| Ch2 C4 single-bike/path hazards | Level yes (44%); trend share unchanged; fixed-object and cyclist-cyclist shares +2 points (weak) | 5 |
| Ch2 C5 car collisions / network gaps | Weakened as a trend driver (share 22.2% to 20.6%); city rise larger than regional | 5 |
| Ch2 C2 e-bikes / C7 motorcyclists | Weak: older motorcyclists rose only before 2020 (no 2020-21 step); cyclists did step up | 5d |
| Ch3 C1 impact speed / unprotected body | Supported: pedestrian rate 2.3 to 4.7 times others at every age, also in Major Cities (5.4 times) | 7, 8 |
| Ch3 C2 age and frailty | Supported for the gradient (3.7 times within car crashes), not for the pedestrian gap | 7, 9 |
| Ch3 C3 SUVs | Not visible: no trend in rates per admission 2011-19 (low power) | 7d |
| Ch3 C5 heavy vehicles | Supported: 2.6-2.9 times car rate in both age groups; stay 21.8 vs 10.1 days; few cases | 7b, 9b |
| Ch3 C7 measurement | Partly supported for the "1 in 4" headline: 26.4% in hospital vs 13.7% of all road deaths, shrinking to 35.5% vs 27.8% in Major Cities; the rate excess is not an artefact | 8, 10 |
| Ch4 C1 travel collapse | Supported for pedestrians and car occupants (DiD -30.5 and -13.5 to -23.3 points in April) | 11c |
| Ch4 C2 hospital activity | Strongly supported for the aggregate April fall (70-92% shared with other hospital activity) | 11 |
| Ch4 C3 cycling exposure boom, C4 novice riders | Supported: 69.5% of the rise is falls, women +40.8%, shorter stays within falls; persists in 2021 | 12, 13 |
| Ch4 C5 faster driving | Weak-to-moderate for car occupants and motorcyclists (single-vehicle share +3.8 and +6.8 points); not for cyclists (car collisions +5.9%) | 12, 14 |
| Ch4 C9 off-road scope | Supported as a live hypothesis: non-traffic crashes +21.3% Mar-Jun, +59.7% in June | 11 |

## What could not be done

- State-level rates (check 3): the supplied ERP is Australia only, so no rates for the rest of Australia.
- No confidence intervals for stays (checks 9 and 13): the workbook is aggregated.
- C3 (SUVs), speed, road type and e-bikes cannot be tested in BITRE data (no vehicle type, speed or e-bike field).
- Check 10 area comparison uses 2017-19 because ARDD remoteness is missing for most earlier deaths.

## Appendix A. Full list of re-derived numbers

<details><summary>396 numbers (click to expand)</summary>

| File | Claim | Their value | Our value | Status | Note |
|---|---|---|---|---|---|
| ch1 | Admissions 2011 | 34,033 | 34,033 | confirmed |  |
| ch1 | Admissions 2021 | 39,505 | 39,505 | confirmed |  |
| ch1 | Admissions change 2011->21 (%) | 16.1 | 16.1 | confirmed |  |
| ch1 | Population 2011 | 22,340,024 | 22,340,024 | confirmed |  |
| ch1 | Population 2021 | 25,685,412 | 25,685,412 | confirmed |  |
| ch1 | Population change (%) | 15.0 | 15.0 | confirmed |  |
| ch1 | Crude rate 2011 per 100k | 152.3 | 152.3 | confirmed |  |
| ch1 | Crude rate 2021 per 100k | 153.8 | 153.8 | confirmed |  |
| ch1 | Rate change (%) | 1.0 | 1.0 | confirmed |  |
| ch1 | Road deaths 2011 / 2021 (ARDD) | 1,277 | 1,277 | confirmed |  |
| ch1 | Road deaths 2021 (ARDD) | 1,130 | 1,130 | confirmed |  |
| ch1 | Deaths change (%) | -11.5 | -11.5 | confirmed |  |
| ch1 | Deaths per 100k 2011 | 5.72 | 5.72 | confirmed |  |
| ch1 | Deaths per 100k 2021 | 4.40 | 4.40 | confirmed |  |
| ch1 | Deaths per 100k change (%) | -23 | -23 | confirmed |  |
| ch1 | Admissions per death 2011 | 26.7 | 26.7 | confirmed |  |
| ch1 | Admissions per death 2021 | 35.0 | 35.0 | confirmed |  |
| ch1 | Admissions per death change (%) | 31 | 31 | confirmed |  |
| ch1 | ln(1.161) / ln(1.150) share of log-rise from population (%) | 93 | 94 | confirmed (rounds differently) | their ln figures 0.149 and 0.139 |
| ch1 | Rate 2016 | 161.1 | 161.1 | confirmed |  |
| ch1 | Rate 2017-19 range, low (157) | 157 | 157 | confirmed | 2017-19 rates 160.0, 158.6, 157.4 |
| ch1 | Rate 2017-19 range, high (160) | 160 | 160 | confirmed |  |
| ch1 | Rate 2020 | 148.0 | 148.0 | confirmed |  |
| ch1 | Pedal cyclist admissions change 2011->21 (%) | 51 | 51 | confirmed |  |
| ch1 | Car driver admissions change 2011->21 (%) | 22 | 22 | confirmed |  |
| ch1 | Motorcyclist admissions change 2011->21 (%) | 17 | 17 | confirmed |  |
| ch1 | Car passenger admissions change 2011->21 (%) | -7 | -7 | confirmed |  |
| ch1 | Pedestrian admissions change 2011->21 (%) | -15 | -15 | confirmed |  |
| ch1 | Qld admissions change 2011->21 (%), state workbook | 65 | 65 | confirmed |  |
| ch1 | Tas admissions change 2011->21 (%), state workbook | 63 | 63 | confirmed |  |
| ch1 | NT admissions change 2011->21 (%), state workbook | 56 | 56 | confirmed |  |
| ch1 | NSW admissions change 2011->21 (%), state workbook | -15 | -15 | confirmed |  |
| ch1 | All in-hospital deaths 2011 | 261 | 261 | confirmed |  |
| ch1 | All in-hospital deaths 2019 | 194 | 194 | confirmed |  |
| ch1 | Expected deaths 2021 at 2011 rate | 1,469 | 1,469 | confirmed |  |
| ch1 | Deaths avoided vs expected | 339 | 339 | confirmed |  |
| ch1 | 339 as % of 2021 admissions | 1 | 1 | confirmed |  |
| ch1 | Share of population aged 65+, 2011 (ERP; file quotes Census 14%) | 14 | 14 | confirmed | file cites Census, not our data |
| ch1 | Share of population aged 65+, 2021 (ERP; file quotes Census 17%) | 17 | 17 | confirmed | file cites Census, not our data |
| ch2 | Cyclists 65-74 avg 2011-13 | 281.0 | 281.0 | confirmed |  |
| ch2 | Cyclists 65-74 avg 2019-21 | 669.0 | 669.0 | confirmed |  |
| ch2 | Cyclists 65-74 count change (%) | 138 | 138 | confirmed |  |
| ch2 | Cyclists 65-74 per-person change (%) | 78 | 78 | confirmed |  |
| ch2 | Cyclists 75+ avg 2011-13 | 98.7 | 98.7 | confirmed |  |
| ch2 | Cyclists 75+ avg 2019-21 | 238.7 | 238.7 | confirmed |  |
| ch2 | Cyclists 75+ count change (%) | 142 | 142 | confirmed |  |
| ch2 | Cyclists 75+ per-person change (%) | 92 | 92 | confirmed |  |
| ch2 | Cyclists 65+ avg 2011-13 | 379.7 | 379.7 | confirmed |  |
| ch2 | Cyclists 65+ avg 2019-21 | 907.7 | 907.7 | confirmed |  |
| ch2 | Cyclists 65+ count change (%) | 139 | 139 | confirmed |  |
| ch2 | Cyclists 65+ multiple (x) | 2.39 | 2.39 | confirmed |  |
| ch2 | Cyclists 65+ per-person change (%) | 84 | 84 | confirmed |  |
| ch2 | 65+ population 2011-13 (m) | 3.21 | 3.21 | confirmed |  |
| ch2 | 65+ population 2019-21 (m) | 4.18 | 4.18 | confirmed |  |
| ch2 | 65+ population change (%) | 30 | 30 | confirmed |  |
| ch2 | Population's share of the rise in cyclist 65+ count (%) | 30 | 30 | confirmed | log-share; their 'about 30%' |
| ch2 | Cyclists 40-64 avg 2011-13 | 2,230 | 2,230 | confirmed |  |
| ch2 | Cyclists 40-64 avg 2019-21 | 3,240 | 3,240 | confirmed |  |
| ch2 | Cyclists 40-64 count change (%) | 45 | 45 | confirmed |  |
| ch2 | Cyclists 40-64 per-person change (%) | 34.5 | 34.5 | confirmed |  |
| ch2 | Cyclists 17-25 per-person change (%) | -1 | -1 | confirmed |  |
| ch2 | Cyclists 26-39 per-person change (%) | 1 | 1 | confirmed |  |
| ch2 | Motorcyclist 65-74 avg 2011-13 | 177 | 177 | confirmed |  |
| ch2 | Motorcyclist 65-74 avg 2019-21 | 388 | 388 | confirmed |  |
| ch2 | Motorcyclist 75+ avg 2011-13 | 52 | 52 | confirmed |  |
| ch2 | Motorcyclist 75+ avg 2019-21 | 106 | 106 | confirmed |  |
| ch2 | Car driver 65-74 avg 2011-13 | 849 | 849 | confirmed |  |
| ch2 | Car driver 65-74 avg 2019-21 | 1,110 | 1,110 | confirmed |  |
| ch2 | Car driver 75+ avg 2011-13 | 923 | 923 | confirmed |  |
| ch2 | Car driver 75+ avg 2019-21 | 1,242 | 1,242 | confirmed |  |
| ch2 | Pedestrian 65-74 avg 2011-13 | 228 | 228 | confirmed |  |
| ch2 | Pedestrian 65-74 avg 2019-21 | 253 | 253 | confirmed |  |
| ch2 | Pedestrian 75+ avg 2011-13 | 352 | 352 | confirmed |  |
| ch2 | Pedestrian 75+ avg 2019-21 | 288 | 288 | confirmed |  |
| ch2 | Motorcyclist 65-74 count change (%) | 119 | 119 | confirmed |  |
| ch2 | Motorcyclist 65-74 per-person change (%) | 64 | 64 | confirmed |  |
| ch2 | Motorcyclist 75+ count change (%) | 105 | 104 | confirmed (rounds differently) |  |
| ch2 | Motorcyclist 75+ per-person change (%) | 62 | 62 | confirmed |  |
| ch2 | Car driver 65-74 per-person change (%) | -2 | -2 | confirmed |  |
| ch2 | Car driver 75+ per-person change (%) | 7 | 7 | confirmed |  |
| ch2 | Pedestrian 65-74 per-person change (%) | -17 | -17 | confirmed |  |
| ch2 | Pedestrian 75+ per-person change (%) | -35 | -35 | confirmed |  |
| ch2 | Cyclists 65-74 2011 | 240 | 240 | confirmed |  |
| ch2 | Cyclists 65-74 2019 | 565 | 565 | confirmed |  |
| ch2 | Cyclists 65-74 2021 | 749 | 749 | confirmed |  |
| ch2 | Cyclists 75+ 2011 | 87 | 87 | confirmed |  |
| ch2 | Cyclists 75+ 2019 | 178 | 178 | confirmed |  |
| ch2 | Cyclists 75+ 2021 | 285 | 285 | confirmed |  |
| ch2 | All-age cyclist admissions change 2011->21 (%) | 51 | 51 | confirmed |  |
| ch2 | Cyclists 65+ share of cyclist admissions 2011 (%) | 6.1 | 6.1 | confirmed |  |
| ch2 | Cyclists 65+ share 2021 (%) | 12.7 | 12.7 | confirmed |  |
| ch2 | Cyclists 65+ count 2011 | 327 | 327 | confirmed |  |
| ch2 | Cyclists 65+ count 2021 | 1,034 | 1,034 | confirmed |  |
| ch2 | 65-74 rise 2011->2019 (count) | 325 | 325 | confirmed |  |
| ch2 | 65-74 rise 2011->2021 (count) | 509 | 509 | confirmed |  |
| ch2 | 65-74: share of rise before 2020 (%) | 64 | 64 | confirmed |  |
| ch2 | 75+ rise 2019->2021 (count) | 107 | 107 | confirmed |  |
| ch2 | 75+ rise 2011->2021 (count) | 198 | 198 | confirmed |  |
| ch2 | 75+: share of rise in 2020-21 (%) | 54 | 54 | confirmed |  |
| ch2 | Older-cyclist stay, lowest year 2016-21 (days) | 5.5 | 5.5 | confirmed | all years: 6.5, 5.7, 5.5, 6.5, 6.1, 6.3 |
| ch2 | Older-cyclist stay, highest year 2016-21 (days) | 6.5 | 6.5 | confirmed |  |
| ch2 | Cyclists 65+ no-collision 2011 (count) | 147 | 147 | confirmed |  |
| ch2 | Cyclists 65+ no-collision 2021 (count) | 452 | 452 | confirmed |  |
| ch2 | Cyclists 65+ no-collision share 2011 (%) | 45 | 45 | confirmed |  |
| ch2 | Cyclists 65+ no-collision share 2021 (%) | 44 | 44 | confirmed |  |
| ch2 | Cyclists 65+ car counterparty 2011 (count) | 74 | 74 | confirmed |  |
| ch2 | Cyclists 65+ car counterparty 2021 (count) | 216 | 216 | confirmed |  |
| ch2 | Cyclists 65+ car share 2011 (%) | 23 | 23 | confirmed |  |
| ch2 | Cyclists 65+ car share 2021 (%) | 21 | 21 | confirmed |  |
| ch2 | Cyclists 65+ fixed-object per year 2011-13 | 20 | 20 | confirmed |  |
| ch2 | Cyclists 65+ fixed-object per year 2019-21 | 65 | 65 | confirmed |  |
| ch2 | Fixed-object change (%) | 225 | 225 | confirmed |  |
| ch2 | Cyclists 65+ cyclist-cyclist per year 2011-13 | 21 | 21 | confirmed |  |
| ch2 | Cyclists 65+ cyclist-cyclist per year 2019-21 | 66 | 66 | confirmed |  |
| ch2 | Cyclist-cyclist change (%) | 216 | 216 | confirmed |  |
| ch2 | Cyclists 65+ heavy vehicle per year (2019-21) | 8.7 | 8.7 | confirmed | 2011-13: 6.7 |
| ch2 | Cyclists 65+ no-collision share, first period (%) (ch2 s6 item 1) | 45 | 45 | confirmed | 3-yr average basis |
| ch2 | Cyclists 65+ no-collision share, later period (%) (ch2 s6 item 1) | 44 | 44 | confirmed | 3-yr average basis |
| ch2 | Cyclists 65+ car share, first period (%) (ch2 s6 item 1) | 23 | 22 | confirmed (rounds differently) | 3-yr average basis |
| ch2 | Cyclists 65+ car share, later period (%) (ch2 s6 item 1) | 21 | 21 | confirmed | 3-yr average basis |
| ch2 | Cyclists 65+ fixed object share, first period (%) (ch2 s6 item 1) | 6 | 5 | confirmed (rounds differently) | 3-yr average basis |
| ch2 | Cyclists 65+ fixed object share, later period (%) (ch2 s6 item 1) | 7 | 7 | confirmed | 3-yr average basis |
| ch2 | Cyclists 65+ cyclist-cyclist share, first period (%) (ch2 s6 item 1) | 5 | 6 | confirmed (rounds differently) | 3-yr average basis |
| ch2 | Cyclists 65+ cyclist-cyclist share, later period (%) (ch2 s6 item 1) | 8 | 7 | confirmed (rounds differently) | 3-yr average basis |
| ch2 | Cyclists 65+ no-collision share 2011 (%) (single-year basis) | 45 | 45 | confirmed | 2011 vs 2021 |
| ch2 | Cyclists 65+ no-collision share 2021 (%) (single-year basis) | 44 | 44 | confirmed | 2011 vs 2021 |
| ch2 | Cyclists 65+ car share 2011 (%) (single-year basis) | 23 | 23 | confirmed | 2011 vs 2021 |
| ch2 | Cyclists 65+ car share 2021 (%) (single-year basis) | 21 | 21 | confirmed | 2011 vs 2021 |
| ch2 | Cyclists 65+ fixed object share 2011 (%) (single-year basis) | 6 | 6 | confirmed | 2011 vs 2021 |
| ch2 | Cyclists 65+ fixed object share 2021 (%) (single-year basis) | 7 | 7 | confirmed | 2011 vs 2021 |
| ch2 | Cyclists 65+ cyclist-cyclist share 2011 (%) (single-year basis) | 5 | 5 | confirmed | 2011 vs 2021 |
| ch2 | Cyclists 65+ cyclist-cyclist share 2021 (%) (single-year basis) | 8 | 8 | confirmed | 2011 vs 2021 |
| ch2 | Cyclists 65+ Regional count change (%) | 106 | 106 | confirmed |  |
| ch2 | Cyclists 65+ Major Cities count change (%) | 155 | 155 | confirmed |  |
| ch2 | Cyclists 65+ Female count change (%) | 156 | 156 | confirmed |  |
| ch2 | Cyclists 65+ Male count change (%) | 135 | 135 | confirmed |  |
| ch2 | Motorcyclists 65+ no-collision share, 2011-13 (%) | 40 | 40 | confirmed |  |
| ch2 | Motorcyclists 65+ no-collision share, 2019-21 (%) | 44 | 44 | confirmed |  |
| ch2 | Motorcyclists 65+ car-involved share, 2011-13 (%) | 29 | 29 | confirmed |  |
| ch2 | Motorcyclists 65+ car-involved share, 2019-21 (%) | 29 | 29 | confirmed |  |
| ch2 | Motorcyclists 65+ Regional count change (%) | 123 | 123 | confirmed |  |
| ch2 | Motorcyclists 65+ Major Cities count change (%) | 118 | 118 | confirmed |  |
| ch2 | Cyclists 40-64 added admissions per year (about 1,000) | 1,000 | 1,009 | confirmed |  |
| ch2 | Cyclists 65+ added admissions per year (about 530) | 530 | 528 | confirmed |  |
| ch3 | Pedestrian cases 2011-19 | 24,633 | 24,633 | confirmed |  |
| ch3 | All road users cases 2011-19 | 335,454 | 335,454 | confirmed |  |
| ch3 | Pedestrian in-hospital deaths 2011-19 | 538 | 538 | confirmed |  |
| ch3 | All in-hospital deaths 2011-19 | 2,041 | 2,041 | confirmed |  |
| ch3 | Pedestrian share of admissions (cases, %) | 7.3 | 7.3 | confirmed |  |
| ch3 | Pedestrian share of in-hospital deaths (%) | 26.4 | 26.4 | confirmed |  |
| ch3 | Pedestrian share of bed days 2016-21 (%) | 13.1 | 13.1 | confirmed |  |
| ch3 | Pedestrian share of admissions 2016-21 (%) | 6.5 | 6.5 | confirmed |  |
| ch3 | Pedestrian deaths per 1,000 admitted | 21.8 | 21.8 | confirmed |  |
| ch3 | All road users deaths per 1,000 admitted | 6.1 | 6.1 | confirmed |  |
| ch3 | Pedestrians 75+ deaths | 205 | 205 | confirmed |  |
| ch3 | Pedestrians 75+ cases | 3,344 | 3,344 | confirmed |  |
| ch3 | Pedestrians 75+ deaths per 1,000 | 61.3 | 61.3 | confirmed |  |
| ch3 | All road users 75+ deaths per 1,000 | 28.1 | 28.1 | confirmed |  |
| ch3 | Pedestrians 75+ stay (days) | 19.2 | 19.2 | confirmed |  |
| ch3 | All road users 75+ stay (days) | 11.1 | 11.1 | confirmed |  |
| ch3 | Pedestrians 65+ share of pedestrian admissions (%) | 23.2 | 23.2 | confirmed |  |
| ch3 | Pedestrians 65+ share of pedestrian deaths (%) | 51.7 | 51.7 | confirmed |  |
| ch3 | Pedestrian penalty (ped rate / all-user rate) 0-7 | 2.4 | 2.4 | confirmed |  |
| ch3 | Pedestrian penalty (ped rate / all-user rate) 8-16 | 2.0 | 2.0 | confirmed |  |
| ch3 | Pedestrian penalty (ped rate / all-user rate) 17-25 | 3.4 | 3.4 | confirmed |  |
| ch3 | Pedestrian penalty (ped rate / all-user rate) 26-39 | 3.1 | 3.1 | confirmed |  |
| ch3 | Pedestrian penalty (ped rate / all-user rate) 40-64 | 3.8 | 3.9 | confirmed (rounds differently) |  |
| ch3 | Pedestrian penalty (ped rate / all-user rate) 65-74 | 3.1 | 3.1 | confirmed |  |
| ch3 | Pedestrian penalty (ped rate / all-user rate) 75+ | 2.2 | 2.2 | confirmed |  |
| ch3 | Pedestrians 40-64 deaths per 1,000 | 17.7 | 17.7 | confirmed |  |
| ch3 | Pedestrians 65-74 deaths per 1,000 | 30.8 | 30.8 | confirmed |  |
| ch3 | Pedestrian admissions 2011 | 2,754 | 2,754 | confirmed |  |
| ch3 | Pedestrian admissions 2016 | 2,743 | 2,743 | confirmed |  |
| ch3 | Pedestrian admissions 2017 | 2,714 | 2,714 | confirmed |  |
| ch3 | Pedestrian admissions 2019 | 2,713 | 2,713 | confirmed |  |
| ch3 | Pedestrian admissions 2020 | 2,103 | 2,103 | confirmed |  |
| ch3 | Pedestrian admissions 2021 | 2,334 | 2,334 | confirmed |  |
| ch3 | Pedestrian admissions 2011->2019 (%) | -1.5 | -1.5 | confirmed |  |
| ch3 | Pedestrian admissions 2011->2021 (%) | -15 | -15 | confirmed |  |
| ch3 | All road users 2021 vs 2019 (%) | -0.9 | -0.9 | confirmed |  |
| ch3 | Pedestrians 75+ admissions 2011 | 355 | 355 | confirmed |  |
| ch3 | Pedestrians 75+ admissions 2019 | 346 | 346 | confirmed |  |
| ch3 | Pedestrians 75+ admissions 2021 | 278 | 278 | confirmed |  |
| ch3 | 75+ population 2011-13 (m) | 1.44 | 1.44 | confirmed |  |
| ch3 | 75+ population 2019-21 (m) | 1.81 | 1.81 | confirmed |  |
| ch3 | 75+ population growth (%) | 26 | 26 | confirmed |  |
| ch3 | Pedestrians 75+ deaths per 1,000, 2011-13 | 70.4 | 70.4 | confirmed |  |
| ch3 | Pedestrians 40-64 deaths per 1,000, 2011-13 | 17.3 | 17.3 | confirmed |  |
| ch3 | Pedestrians 75+ deaths per 1,000, 2014-16 | 55.0 | 55.0 | confirmed |  |
| ch3 | Pedestrians 40-64 deaths per 1,000, 2014-16 | 22.9 | 22.9 | confirmed |  |
| ch3 | Pedestrians 75+ deaths per 1,000, 2017-19 | 58.4 | 58.4 | confirmed |  |
| ch3 | Pedestrians 40-64 deaths per 1,000, 2017-19 | 13.1 | 13.1 | confirmed |  |
| ch3 | Pedestrians all-age deaths per 1,000, 2011 | 24.1 | 24.1 | confirmed |  |
| ch3 | Pedestrians all-age deaths per 1,000, 2019 | 18.1 | 18.1 | confirmed |  |
| ch3 | Pedestrians 75+ Male cases | 1,624 | 1,624 | confirmed |  |
| ch3 | Pedestrians 75+ Male deaths | 135 | 135 | confirmed |  |
| ch3 | Pedestrians 75+ Male deaths per 1,000 | 83.1 | 83.1 | confirmed |  |
| ch3 | Pedestrians 75+ Female cases | 1,720 | 1,720 | confirmed |  |
| ch3 | Pedestrians 75+ Female deaths | 70 | 70 | confirmed |  |
| ch3 | Pedestrians 75+ Female deaths per 1,000 | 40.7 | 40.7 | confirmed |  |
| ch3 | Pedestrian 75+ / 40-64 death-rate ratio | 3.5 | 3.5 | confirmed |  |
| ch3 | All road users 75+ / 40-64 death-rate ratio | 6.1 | 6.2 | confirmed (rounds differently) |  |
| ch3 | Pedestrian deaths per 1,000, Major Cities | 21.8 | 21.8 | confirmed |  |
| ch3 | Pedestrian deaths per 1,000, Regional | 19.6 | 19.6 | confirmed |  |
| ch3 | Pedestrian deaths per 1,000, Remote | 11.2 | 11.2 | confirmed |  |
| ch3 | Pedestrian survivors' stay 0-7 (days) | 4.2 | 4.2 | confirmed |  |
| ch3 | Pedestrian survivors' stay 40-64 (days) | 11.9 | 11.9 | confirmed |  |
| ch3 | Pedestrian survivors' stay 65-74 (days) | 15.6 | 15.6 | confirmed |  |
| ch3 | Pedestrian survivors' stay 75+ (days) | 19.2 | 19.2 | confirmed |  |
| ch3 | Pedestrian x heavy vehicle/bus cases | 1,081 | 1,081 | confirmed |  |
| ch3 | ... deaths | 57 | 57 | confirmed |  |
| ch3 | ... per 1,000 | 52.7 | 52.7 | confirmed |  |
| ch3 | Pedestrian x car cases | 21,583 | 21,583 | confirmed |  |
| ch3 | ... deaths | 442 | 442 | confirmed |  |
| ch3 | ... per 1,000 | 20.5 | 20.5 | confirmed |  |
| ch3 | Pedestrian x train deaths | 14 | 14 | confirmed |  |
| ch3 | Pedestrian x train per 1,000 | 125 | 125 | confirmed | cases 112 |
| ch3 | Ped 75+ x heavy vehicle cases | 122 | 122 | confirmed |  |
| ch3 | ... deaths | 18 | 18 | confirmed |  |
| ch3 | ... per 1,000 | 147.5 | 147.5 | confirmed |  |
| ch3 | Ped 75+ x car cases | 2,972 | 2,972 | confirmed |  |
| ch3 | ... deaths | 176 | 176 | confirmed |  |
| ch3 | ... per 1,000 | 59.2 | 59.2 | confirmed |  |
| ch3 | Ped 75+ car share of admissions (%) | 89 | 89 | confirmed |  |
| ch3 | Ped 75+ car share of in-hospital deaths (%) | 86 | 86 | confirmed |  |
| ch3 | Ped 75+ x heavy vehicle stay (days) | 26.9 | 26.6 | CORRECTED |  |
| ch3 | ... survivors | 60 | 60 | confirmed |  |
| ch3 | Ped 75+ x car stay (days) | 19.3 | 19.0 | CORRECTED |  |
| ch3 | ... survivors | 1,660 | 1,660 | confirmed |  |
| ch3 | Pedestrian deaths after heavy vehicle/bus or train | 71 | 71 | confirmed |  |
| ch3 | ... as % of pedestrian deaths | 13 | 13 | confirmed |  |
| ch3 | ... as % of pedestrian admissions | 4.8 | 4.8 | confirmed |  |
| ch3 | ARDD pedestrian deaths 2011-19 | 1,505 | 1,505 | confirmed |  |
| ch3 | ARDD all road deaths 2011-19 | 10,957 | 10,957 | confirmed |  |
| ch3 | Pedestrians % of ARDD deaths | 13.7 | 13.7 | confirmed |  |
| ch3 | In-hospital deaths as % of ARDD, pedestrians | 36 | 36 | confirmed |  |
| ch3 | ... all road users | 19 | 19 | confirmed |  |
| ch3 | ARDD pedestrian deaths 75+ | 377 | 377 | confirmed |  |
| ch3 | ARDD all deaths 75+ | 1,379 | 1,379 | confirmed |  |
| ch3 | In-hospital as % of ARDD, pedestrians 75+ | 54 | 54 | confirmed |  |
| ch3 | In-hospital as % of ARDD, all users 75+ | 43 | 43 | confirmed |  |
| ch3 | ARDD pedestrian deaths 40-64 | 423 | 423 | confirmed |  |
| ch3 | In-hospital as % of ARDD, pedestrians 40-64 | 26 | 26 | confirmed |  |
| ch3 | In-hospital as % of ARDD, all users 40-64 | 15 | 15 | confirmed |  |
| ch3 | ARDD pedestrian deaths with a recorded speed limit | 1,488 | 1,488 | confirmed | rows non-numeric or -9: 17; '<40' text counts: 1 |
| ch3 | ... limit 60 or less (count) | 1,013 | 1,013 | confirmed |  |
| ch3 | ... limit 60 or less (%) | 68 | 68 | confirmed |  |
| ch3 | ... limit 50 or less (%) | 33 | 33 | confirmed |  |
| ch3 | ... limit 40 or less (%) | 5 | 5 | confirmed |  |
| ch3 | ARDD pedestrian deaths 75+ with limit | 369 | 369 | confirmed |  |
| ch3 | 75+: limit 60 or less (%) | 90 | 90 | confirmed |  |
| ch3 | 75+: limit 50 or less (%) | 44 | 44 | confirmed |  |
| ch3 | 75+: limit 40 or less (%) | 6 | 6 | confirmed |  |
| ch3 | Pedestrian deaths with a road type | 762 | 762 | confirmed | includes 'Undetermined' etc.: Arterial Road 210; Local Road 207; National Or State Highway 147; Collector Road 97; Sub-Arterial Road 92; Access Road 6; Undetermined 2; Pedestrian Thoroughfare 1 |
| ch3 | Pedestrian deaths on Local Road | 207 | 207 | confirmed |  |
| ch3 | Pedestrian deaths on Arterial Road | 210 | 210 | confirmed |  |
| ch3 | Pedestrian deaths on National Or State Highway | 147 | 147 | confirmed |  |
| ch3 | Pedestrian deaths on Collector Road | 97 | 97 | confirmed |  |
| ch3 | Pedestrian deaths on Sub-Arterial Road | 92 | 92 | confirmed |  |
| ch3 | Pedestrian deaths 75+ with road type | 197 | 197 | confirmed | Local Road 70; Arterial Road 57; Collector Road 27; National Or State Highway 24; Sub-Arterial Road 17; Access Road 2 |
| ch3 | Pedestrian deaths 75+ on Local Road | 70 | 70 | confirmed |  |
| ch3 | Pedestrian deaths 75+ on Arterial Road | 57 | 57 | confirmed |  |
| ch3 | Pedestrian deaths 75+ on Collector Road | 27 | 27 | confirmed |  |
| ch3 | Pedestrian deaths 75+ on National Or State Highway | 24 | 24 | confirmed |  |
| ch3 | Pedestrian deaths 75+ on Sub-Arterial Road | 17 | 17 | confirmed |  |
| ch3 | Pedestrian deaths at night (%) | 47 | 47 | confirmed |  |
| ch3 | Pedestrian 75+ at night (count) | 69 | 69 | confirmed |  |
| ch3 | ... of 377 | 377 | 377 | confirmed |  |
| ch3 | ... % | 18 | 18 | confirmed |  |
| ch3 | Pedestrian 40-64 at night (count) | 254 | 254 | confirmed |  |
| ch3 | ... of 423 | 423 | 423 | confirmed |  |
| ch3 | ... % | 60 | 60 | confirmed |  |
| ch3 | ARDD pedestrian deaths involving bus/rigid/articulated truck | 244 | 244 | confirmed |  |
| ch3 | ... % | 16 | 16 | confirmed |  |
| ch3 | ... aged 75+ (count) | 50 | 50 | confirmed |  |
| ch3 | ... aged 75+ (%) | 13 | 13 | confirmed |  |
| ch4 | April 2019 admissions | 3,488 | 3,488 | confirmed |  |
| ch4 | April 2020 admissions | 2,357 | 2,357 | confirmed |  |
| ch4 | April 2020 vs 2019 (%) | -32.4 | -32.4 | confirmed |  |
| ch4 | April 2020 is the lowest of 132 months (rank) | 1 | 1 | confirmed |  |
| ch4 | April 2020 vs 2019, Pedestrian (%) | -59.8 | -59.8 | confirmed |  |
| ch4 | April 2020 vs 2019, Car passenger (%) | -52.7 | -52.7 | confirmed |  |
| ch4 | April 2020 vs 2019, Car driver (%) | -42.9 | -42.9 | confirmed |  |
| ch4 | April 2020 vs 2019, Motorcyclist (%) | -37.5 | -37.5 | confirmed |  |
| ch4 | April 2020 vs 2019, Pedal cyclist (%) | 15.9 | 15.9 | confirmed |  |
| ch4 | Cyclists April 2019 | 667 | 667 | confirmed |  |
| ch4 | Cyclists April 2020 | 773 | 773 | confirmed |  |
| ch4 | Cyclists June 2020 | 682 | 682 | confirmed |  |
| ch4 | Cyclists June max 2015-19 | 510 | 510 | confirmed |  |
| ch4 | Cyclists exceed 2015-19 max every month Apr-Dec 2020 (1=yes) | 1 | 1 | confirmed |  |
| ch4 | Cyclists 2019 year | 7,302 | 7,302 | confirmed |  |
| ch4 | Cyclists 2020 year | 8,332 | 8,332 | confirmed |  |
| ch4 | Cyclists 2020 vs 2019 (%) | 14.1 | 14.1 | confirmed |  |
| ch4 | Cyclist trend projection for 2020 (2019 x (2019/2011)^(1/8)) | 7,584 | 7,584 | confirmed | '(2019 x 3.9% a year)': 2011->2019 CAGR = 3.87% |
| ch4 | Vic cyclists Jul-Dec 2020 vs 2019 (%) | 40.5 | 40.5 | confirmed | 1010 -> 1419 |
| ch4 | Tas cyclists Jul-Dec 2020 vs 2019 (%) | 40.7 | 40.7 | confirmed | 54 -> 76 |
| ch4 | NSW cyclists Jul-Dec 2020 vs 2019 (%) | 24.6 | 24.6 | confirmed | 792 -> 987 |
| ch4 | Qld cyclists Jul-Dec 2020 vs 2019 (%) | 7.6 | 7.6 | confirmed | 778 -> 837 |
| ch4 | WA cyclists Jul-Dec 2020 vs 2019 (%) | 4.9 | 4.9 | confirmed | 365 -> 383 |
| ch4 | Cyclists Apr-Dec 2019 | 5,187 | 5,187 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020 | 6,425 | 6,425 | confirmed |  |
| ch4 | ... change | 1,238 | 1,238 | confirmed |  |
| ch4 | ... change (%) | 23.9 | 23.9 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, non-collision | 2,164 | 2,164 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, non-collision | 3,025 | 3,025 | confirmed |  |
| ch4 | ... change, non-collision | 861 | 861 | confirmed |  |
| ch4 | ... change (%), non-collision | 39.8 | 39.8 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, other & unspecified | 1,213 | 1,213 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, other & unspecified | 1,489 | 1,489 | confirmed |  |
| ch4 | ... change, other & unspecified | 276 | 276 | confirmed |  |
| ch4 | ... change (%), other & unspecified | 22.8 | 22.8 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, car | 1,131 | 1,131 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, car | 1,198 | 1,198 | confirmed |  |
| ch4 | ... change, car | 67 | 67 | confirmed |  |
| ch4 | ... change (%), car | 5.9 | 5.9 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, another cyclist | 274 | 274 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, another cyclist | 234 | 234 | confirmed |  |
| ch4 | ... change, another cyclist | -40 | -40 | confirmed |  |
| ch4 | ... change (%), another cyclist | -14.6 | -14.6 | confirmed |  |
| ch4 | Non-collision share of the rise (%) | 70 | 70 | confirmed |  |
| ch4 | Cyclists April car collisions 2019 | 145 | 145 | confirmed |  |
| ch4 | ... 2020 | 97 | 97 | confirmed |  |
| ch4 | ... change (%) | -33 | -33 | confirmed |  |
| ch4 | Cyclists April non-collision 2019 | 269 | 269 | confirmed |  |
| ch4 | ... 2020 | 390 | 390 | confirmed |  |
| ch4 | ... change (%) | 45 | 45 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, Female | 1,065 | 1,065 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, Female | 1,499 | 1,499 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), Female | 40.8 | 40.8 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), Male | 19.5 | 19.5 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, age 8-16 | 776 | 776 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, age 8-16 | 1,095 | 1,095 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), age 8-16 | 41 | 41 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, age 0-7 | 142 | 142 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, age 0-7 | 196 | 196 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), age 0-7 | 38 | 38 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, age 17-25 | 521 | 521 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, age 17-25 | 597 | 597 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), age 17-25 | 15 | 15 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, age 26-39 | 1,125 | 1,125 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, age 26-39 | 1,252 | 1,252 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), age 26-39 | 11 | 11 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, age 40-64 | 2,092 | 2,092 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, age 40-64 | 2,528 | 2,528 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), age 40-64 | 21 | 21 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, age 65-74 | 397 | 397 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, age 65-74 | 549 | 549 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), age 65-74 | 38 | 38 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, age 75+ | 134 | 134 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, age 75+ | 208 | 208 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), age 75+ | 55 | 55 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, Major Cities | 3,939 | 3,939 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, Major Cities | 4,980 | 4,980 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), Major Cities | 26 | 26 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, Regional | 1,000 | 1,000 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, Regional | 1,244 | 1,244 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), Regional | 24 | 24 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2019, Remote | 83 | 83 | confirmed |  |
| ch4 | Cyclists Apr-Dec 2020, Remote | 74 | 74 | confirmed |  |
| ch4 | Cyclists Apr-Dec change (%), Remote | -11 | -11 | confirmed |  |
| ch4 | Mean stay per admitted cyclist Apr-Dec 2019 (days) | 3.20 | 3.20 | confirmed |  |
| ch4 | ... 2020 | 2.87 | 2.87 | confirmed |  |
| ch4 | Cyclists 65-74 stay Apr-Dec 2019 (days) | 6.3 | 6.3 | confirmed |  |
| ch4 | ... 2020 | 4.9 | 4.9 | confirmed |  |
| ch4 | April 2020 vs 2019, Medical events (%) | -29.7 | -29.7 | confirmed |  |
| ch4 | April 2020 vs 2019, All other trauma events (%) | -22.7 | -22.7 | confirmed |  |
| ch4 | April 2020 vs 2019, Non-traffic (%) | -9.0 | -9.0 | confirmed |  |
| ch4 | April 2020 vs 2019, Traffic (%) | -32.4 | -32.4 | confirmed |  |
| ch4 | June 2020 vs 2019, medical events (%) | -0.6 | -0.6 | confirmed |  |
| ch4 | June 2020 vs 2019, other trauma (%) | 0.0 | 0.0 | confirmed |  |
| ch4 | Non-traffic May 2020 vs 2019 (%) | 36 | 36 | confirmed |  |
| ch4 | Non-traffic June 2020 vs 2019 (%) | 60 | 60 | confirmed |  |
| ch4 | Non-traffic 2019 year | 16,264 | 16,264 | confirmed |  |
| ch4 | Non-traffic 2020 year | 19,665 | 19,665 | confirmed |  |
| ch4 | Non-traffic 2020 vs 2019 (%) | 21 | 21 | confirmed |  |
| ch4 | Cyclists January 2020 vs 2019 (%) | -14 | -14 | confirmed |  |
| ch4 | Cyclists February 2020 vs 2019 (%) | -6 | -6 | confirmed |  |
| ch4 | Cyclists March 2020 vs 2019 (%) | -9 | -9 | confirmed |  |
| ch4 | Cyclists 2021 year | 8,163 | 8,163 | confirmed |  |
| ch4 | Cyclists 2021 vs 2019 (%) | 11.8 | 11.8 | confirmed |  |
| ch4 | Cyclists January 2021 vs 2019 (%) | 12 | 12 | confirmed |  |
| ch4 | Cyclists March 2021 vs 2019 (%) | 10 | 10 | confirmed |  |
| ch4 | 'Roughly a third of the April fall could be system-wide': other trauma fall as % of traffic fall | 33 | 70 | CORRECTED | their sentence reads the gap, not the match; the comparator fall is about 70% of the traffic fall |
| ch4 | Same with medical events as comparator (% of traffic fall) | 33 | 92 | CORRECTED | no figure in the file; compared with 'a third' |
| ch4 | Car drivers single-vehicle Apr-Dec 2019 | 3,714 | 3,714 | confirmed |  |
| ch4 | ... 2020 | 3,662 | 3,662 | confirmed |  |
| ch4 | ... change (%) | -1.4 | -1.4 | confirmed |  |
| ch4 | Car drivers all Apr-Dec 2019 | 10,211 | 10,211 | confirmed |  |
| ch4 | ... 2020 | 9,111 | 9,111 | confirmed |  |
| ch4 | ... change (%) | -10.8 | -10.8 | confirmed |  |
| ch4 | Car drivers SV share Apr-Dec 2019 (%) | 36.4 | 36.4 | confirmed |  |
| ch4 | ... 2020 (%) | 40.2 | 40.2 | confirmed |  |
| ch4 | Car drivers SV share April 2019 (%) | 36.8 | 36.8 | confirmed |  |
| ch4 | ... April 2020 (%) | 45.0 | 45.0 | confirmed |  |
| ch4 | Motorcyclists single-vehicle Apr-Dec change (%) | 11.7 | 11.7 | confirmed |  |
| ch4 | Motorcyclists total Apr-Dec change (%) | -2 | -2 | confirmed |  |

</details>

## Check 3b (added by the orchestrator, 2026-12-02). Per-person rates by state of residence

**Question.** Check 3 found admissions excluding NSW and Vic rose 38.9%. Is that a real per-person rise, or population growth?
**Method.** State workbook annual admissions (Check 3, `processing/research_checks/out/c3_state_annual.csv`) divided by ABS ERP at 30 June, total persons by state (`data/supplementary/raw/ABS_ERP_Q_states_total_2011Q2-2021Q2.csv`, ABS Data API dataflow `ABS:ERP_Q(1.0.0)`, key `1.3.TOT.1+2+3+4+5+6+7+8.Q`, pulled 2026-12-02). Per 100,000. State counts exclude deaths within 30 days and are by residence.

| state | rate 2011 | rate 2019 | rate 2021 | rate change 2011→21 | population change |
|---|---|---|---|---|---|
| NSW | 147.1 | 123.6 | 111.2 | −24.4% | +12.2% |
| Vic | 168.4 | 174.3 | 170.0 | +0.9% | +18.2% |
| Qld | 141.2 | 187.0 | 200.3 | +41.8% | +16.5% |
| WA | 146.3 | 132.9 | 129.8 | −11.3% | +16.8% |
| SA | 143.9 | 139.0 | 146.0 | +1.5% | +9.9% |
| Tas | 96.4 | 129.2 | 141.9 | +47.2% | +10.9% |
| ACT | 145.9 | 152.6 | 163.5 | +12.1% | +23.0% |
| NT | 197.2 | 266.1 | 286.1 | +45.1% | +7.3% |
| Excl NSW+Vic | 142.0 | 163.2 | 171.3 | **+20.6%** | +15.2% |

**Interpretation.** The flat national rate is an average of very different state paths. NSW's fall is largely the 2017 series break (Check 3 shows −11.1% from 2017 to 2018), and Vic's 2012 break lowers its later counts. Outside those two states the per-person rate rose about 21%, driven by Qld (+42%), Tas (+47%) and NT (+45%); WA fell 11% and SA was flat. This strengthens ch1's point that the national figure understates the problem, but it does not by itself say the rise is real: Qld admission practice (ch1 C7) must be ruled out before calling it a safety failure. Next step for ch1: look for documented admission-policy or coding changes in Qld, Tas and NT 2011–21, and compare with their road deaths (ARDD by state).


## Part 2 — Chapter 5 (First Nations) checks

Test of the hypotheses in `ch5_first_nations.md` against `Datas/First-Nations-hospitalised-injuries-2023.xlsx` (sheet `raw`, T1) and the national workbook. Code: `processing/research_checks/data_checks_ch5.py`; every number below was produced by it, and the tables are also in `processing/research_checks/out/c5x_*.csv` and `c5x_tables.md`. Run 2026-12-02.

**Sanity checks passed.** The counterparty block totals equal T1 (First Nations and non-Indigenous) in every year 2011-21, T1's total equals the national traffic Hospitalisations (34,033 in 2011, 39,505 in 2021), and all agree with `data/processed/ch5_first_nations_trend.csv`. The two age blocks in the workbook are identical.

**Language.** "First Nations people" throughout. Differences between groups are described as differences in recorded admissions and in structural conditions (where people live, how records are kept), not in behaviour.

**Conventions.** Counts = `Hospitalisations`, cause Traffic, calendar year. Rates = calendar-year count / ABS ERP at 30 June, per 100,000 (site convention). Stay = bed days / admissions, 2016-21 only. Suppressed cells (`n.p.`) are read as missing, never zero. "Non-Indigenous" admissions exclude "not stated"; non-Indigenous population = total ERP minus First Nations ERP, as on the site. Remoteness is the patient's residence; "Remote" = Remote + Very Remote. All First Nations denominators are the ABS 2021-based back-cast, which assumes no change in identification (ch5 C2).

**Population data downloaded (ABS Data API, pulled 2026-12-02).** The workbook has no population by age, so these were pulled and saved to `data/supplementary/raw/`:

| File | Dataflow | Key | Content |
|---|---|---|---|
| `ABS_ERP_ATSI_AUS_persons_by_5yr_age_2011-2021.csv` | `ABS:ERP_ATSI(1.0.0)` | `1.3..AUS.A`, 2011-2021 | First Nations ERP, persons, Australia, 5-year age groups (0-4 to 80-84, 85+), annual. Sums to 806,090 / 898,515 / 983,709 in 2011 / 2016 / 2021, as in `abs_first_nations_population.csv` |
| `ABS_ERP_ATSI_REMOTE_persons_total_2011-2021.csv` | `ABS:ERP_ATSI_REMOTE(1.0.0)` | `1.3.TOT.AUS+1+2+3.A`, 2011-2021 | First Nations ERP, persons, all ages, by remoteness (1 Major Cities, 2 Inner and Outer Regional, 3 Remote and Very Remote) |

Five API calls were used (dataflow list, structure and data for each of the two flows). Total ERP by single age is the existing `ABS_ERP_Q_AUS_persons_2011Q2-2021Q2.csv`. Approximations, all repeated in the relevant checks: (a) BITRE age bands are 0-7, 8-16, 17-25, 26-39, 40-64, 65+ (this workbook does not split 65+), but ABS gives 5-year groups, so the three groups that straddle a band edge (5-9, 15-19, 25-29) were split using the single-year shape of the *total* population, with an equal split as a sensitivity; (b) there is no non-Indigenous population by remoteness in the files we hold, so no non-Indigenous per-person rates by remoteness; (c) the 2011 and 2016 First Nations denominators are back-cast values.

## Summary (Chapter 5)

113 "own analysis" numbers re-derived: 108 match, 1 rounds differently, 4 are wrong (two statements): the fixed-age expected 2021 count is 1,450 (+24%), not 1,436 (+23%); and "roughly 600 (57%)" is 636 (60%) by subtraction, 602 (57%) only multiplicatively.

1. Age-standardised ratio, First Nations to non-Indigenous: 0.97 (2011), 1.17 (2016), 1.49 (2021); crude 0.97, 1.18, 1.52. Age does not explain it. With the 669,900 Census-based 2011 population, 2011 is 1.18.
2. The rise is spread across areas: Major Cities 41%, Regional 41%, Remote 16%; per person +70%, +58%, +41%.
3. Ages 17-64 supply 90%; motorcyclists 32%; pedestrians 5%.
4. After population growth and a maximum identification correction, 57% of the rise remains (25% under extreme stacking).
5. The rise is split 48% / 52% across 2011-16 and 2016-21.

## Own-analysis numbers in `ch5_first_nations.md`: confirmed / corrected

Every number marked "own analysis" or "own arithmetic" (and the unmarked figures from the same workbook, such as the pooled 2016-21 profile and the section 5 fact-check) was re-derived: 113 numbers, listed in full in Appendix B and in `processing/research_checks/out/c5x_claims.csv`.

| Result | Numbers |
|---|---|
| Confirmed (match at the file's rounding) | 108 |
| Rounds differently (under one unit in the last digit) | 1 |
| Corrected | 4 |

Every number that is not an exact match:

| Claim | Their value | Our value | Status | Note |
|---|---|---|---|---|
| ... as admissions on the 2011 count ('about +160') | 160 | 159 | confirmed (rounds differently) |  |
| C3: expected 2021 FN count holding 2011 age-specific counts fixed, back-cast growth by age band | 1,436 | 1,450 | CORRECTED |  |
| ... as % rise | 23 | 24 | CORRECTED |  |
| Remainder, additive reading: rise - 257 - 160 | 600 | 636 | CORRECTED | 1,053 - 257 - 160 = 636; their '600' is the multiplicative remainder (check 5.8) |
| ... as % of the rise, additive reading | 57 | 60 | CORRECTED | additive gives 60.4%; 57% is the multiplicative result (602) |

What was verified (all matched): admissions 2011 / 2016 / 2021 and their changes (+90% First Nations, +15% non-Indigenous); the back-cast population change (+22%); the crude rates per 100,000 (144.8 / 185.8 / 225.7 and 148.6 / 157.5 / 148.8) and ratios (0.97 / 1.18 / 1.52); the pooled 2016-21 profile (pedestrians 11.0% vs 6.3%; Remote residence 24.0% vs 1.8%, 2,767/11,539 and 3,949/215,229; remote stays 6.1 vs 4.9 and Major Cities 5.1); the not-stated count in every year (869 to 530, 2.6% to 1.3%, a fall of 339); the remoteness counts and changes (Major Cities +116%, Regional +95%, Remote +52%, non-Indigenous Remote -24%); the four 6-monthly counts (559, 608, 648, 756); ages 17-64 (+112%, 90% of the rise) and ages 0-7 (92 to 86); the 1/0.88 bound (+13.6%); the 669,900 rate (174.2, +30% vs +56%); the split rise (+43% then +33%); fixed-object plus non-collision shares (1,111/2,220 = 50% vs 15,016/36,755 = 41%); the Remote and Major Cities shares of all admissions (29.5% to 45.6%, 1.7% to 3.1%); car occupants (54.5% of pooled admissions, +88%); non-collision +105%; pedestrians (180 to 235, +31%, 5% of the rise; non-Indigenous -18%; stays 8.3 vs 10.6); motorcyclists (187 to 520, +178%, 333 = 32% of the rise; non-Indigenous +15%; 353 to 545 in 2020; half-years 186 to 297); the 2019-to-2020 jump (+23% vs -6%); bed days per admission (5.4 to 6.0 vs 5.6 to 4.9); the +257 and +160.

Two notes. (a) The file's summary says "the per-person rise is probably +30% to +55%". That range is the denominator choice only (+29.5% with 669,900, +55.9% with the back-cast); it leaves out the numerator correction. With the maximum 88%-to-100% correction the back-cast rise is +37.2%, and with both corrections +14.0% (check 5.8, table 8b). (b) The file's C3 sentence "changing age mix explains about one percentage point of the trend" is two points: expected growth from fixed age-specific counts is +24.2% against +22.0% for population (check 5.1, table 1d). The direction is the same: ageing of the First Nations population toward the high-risk adult ages adds to the expected count.

## Check 5.1. Age-specific and age-standardised rates (ch5 C3, section 6 item 2)

**Question.** The file could not compute an age-standardised ratio. Does the age structure of the First Nations population explain the 2011 parity (crude ratio 0.97) or the widening to 1.52?
**Method.** Age blocks (BITRE bands 0-7, 8-16, 17-25, 26-39, 40-64, 65+; no `n.p.` cells in 2011, 2016 or 2021). First Nations population by band from ABS ERP_ATSI (5-year groups, split at band edges as described above); non-Indigenous population = total ERP by band minus First Nations. Direct standardisation to the total Australian ERP 2021 in the same bands (weights in table 1c). 95% intervals are Poisson (variance of the weighted sum; ratio interval by the log method). 2011 is shown three ways: back-cast denominator (main), equal split inside 5-year groups, and a denominator scaled to the Census-based total 669,900 (all ages scaled equally, so the age shape is the back-cast shape).

**Table 1a. Age-specific hospitalisation rates per 100,000, First Nations vs non-Indigenous**

| year | age | fn_count | fn_pop | fn_rate | ni_count | ni_pop | ni_rate | ratio | ratio_lo | ratio_hi |
|---|---|---|---|---|---|---|---|---|---|---|
| 2011 | 0-7 | 92 | 169,689 | 54.2 | 614 | 2,132,096 | 28.8 | 1.88 | 1.51 | 2.34 |
| 2011 | 8-16 | 204 | 156,064 | 130.7 | 2,277 | 2,347,565 | 97.0 | 1.35 | 1.17 | 1.56 |
| 2011 | 17-25 | 335 | 127,644 | 262.4 | 7,546 | 2,697,215 | 279.8 | 0.94 | 0.84 | 1.05 |
| 2011 | 26-39 | 286 | 149,282 | 191.6 | 7,659 | 4,287,421 | 178.6 | 1.07 | 0.95 | 1.21 |
| 2011 | 40-64 | 226 | 176,187 | 128.3 | 10,166 | 7,008,950 | 145.0 | 0.88 | 0.78 | 1.01 |
| 2011 | 65+ | 24 | 27,224 | 88.2 | 3,735 | 3,060,687 | 122.0 | 0.72 | 0.48 | 1.08 |
| 2016 | 0-7 | 89 | 176,041 | 50.6 | 634 | 2,341,752 | 27.1 | 1.87 | 1.50 | 2.33 |
| 2016 | 8-16 | 254 | 174,217 | 145.8 | 2,200 | 2,456,042 | 89.6 | 1.63 | 1.43 | 1.85 |
| 2016 | 17-25 | 501 | 145,524 | 344.3 | 7,839 | 2,809,500 | 279.0 | 1.23 | 1.13 | 1.35 |
| 2016 | 26-39 | 422 | 161,694 | 261.0 | 8,897 | 4,692,898 | 189.6 | 1.38 | 1.25 | 1.52 |
| 2016 | 40-64 | 374 | 202,425 | 184.8 | 12,157 | 7,358,563 | 165.2 | 1.12 | 1.01 | 1.24 |
| 2016 | 65+ | 29 | 38,614 | 75.1 | 4,957 | 3,633,637 | 136.4 | 0.55 | 0.38 | 0.79 |
| 2021 | 0-7 | 86 | 170,761 | 50.4 | 610 | 2,301,523 | 26.5 | 1.90 | 1.52 | 2.38 |
| 2021 | 8-16 | 291 | 194,352 | 149.7 | 2,533 | 2,687,907 | 94.2 | 1.59 | 1.41 | 1.79 |
| 2021 | 17-25 | 686 | 158,437 | 433.0 | 7,225 | 2,689,394 | 268.6 | 1.61 | 1.49 | 1.74 |
| 2021 | 26-39 | 597 | 187,444 | 318.5 | 8,689 | 5,049,012 | 172.1 | 1.85 | 1.70 | 2.01 |
| 2021 | 40-64 | 515 | 219,367 | 234.8 | 12,337 | 7,712,996 | 160.0 | 1.47 | 1.34 | 1.60 |
| 2021 | 65+ | 45 | 53,348 | 84.4 | 5,361 | 4,260,871 | 125.8 | 0.67 | 0.50 | 0.90 |

Ratio = First Nations rate / non-Indigenous rate; 95% interval from the two counts (log method), populations treated as exact.

**Table 1b. Crude and age-standardised rates per 100,000 (standard = total Australian ERP 2021, BITRE bands) and the ratios**

| year | denominator | fn_crude | ni_crude | crude_ratio | fn_asr | ni_asr | asr_ratio | ratio_lo | ratio_hi |
|---|---|---|---|---|---|---|---|---|---|
| 2011 | main (national-shape split) | 144.8 | 148.6 | 0.97 | 142.5 | 146.4 | 0.97 | 0.91 | 1.04 |
| 2011 | uniform split | 144.8 | 148.6 | 0.97 | 142.5 | 146.4 | 0.97 | 0.91 | 1.04 |
| 2011 | 2011 denominator 669,900 (age shape as back-cast) | 174.2 | 147.7 | 1.18 | 171.4 | 145.5 | 1.18 | 1.10 | 1.26 |
| 2016 | main (national-shape split) | 185.8 | 157.5 | 1.18 | 182.3 | 156.2 | 1.17 | 1.10 | 1.23 |
| 2016 | uniform split | 185.8 | 157.5 | 1.18 | 182.4 | 156.2 | 1.17 | 1.11 | 1.23 |
| 2021 | main (national-shape split) | 225.7 | 148.8 | 1.52 | 221.3 | 148.5 | 1.49 | 1.42 | 1.56 |
| 2021 | uniform split | 225.7 | 148.8 | 1.52 | 221.1 | 148.5 | 1.49 | 1.42 | 1.56 |

**Table 1c. Population shares by band, 2021 (First Nations, non-Indigenous, standard)**

| age | fn_pop_share_2021_pct | ni_pop_share_2021_pct | standard_weight_pct |
|---|---|---|---|
| 0-7 | 17.4 | 9.3 | 9.6 |
| 8-16 | 19.8 | 10.9 | 11.2 |
| 17-25 | 16.1 | 10.9 | 11.1 |
| 26-39 | 19.1 | 20.4 | 20.4 |
| 40-64 | 22.3 | 31.2 | 30.9 |
| 65+ | 5.4 | 17.2 | 16.8 |

**Table 1d. Expected 2021 First Nations count if each age band's 2011 admissions grew only with its population (C3)**

| method | expected_2021 | pct_rise_vs_2011 | actual_2021 | pop_growth_pct |
|---|---|---|---|---|
| national | 1,450.0 | 24.2 | 2,220 | 22.0 |
| uniform | 1,451.3 | 24.4 | 2,220 | 22.0 |

**Interpretation.**
- Age adjustment makes almost no difference: the age-standardised ratio is 0.97 (0.91-1.04) in 2011, 1.17 (1.10-1.23) in 2016 and 1.49 (1.42-1.56) in 2021, against crude 0.97, 1.18 and 1.52. The First Nations population is younger (ages 0-16 are 37% of it in 2021 against 20% for non-Indigenous people, table 1c), but children have low rates in both groups, so the age effect is small and slightly lowers the 2021 ratio. The age-standardised First Nations rate rose 142.5 to 221.3 (+55%); the non-Indigenous rate went 146.4 to 148.5 (+1%).
- The 2011 parity is made of unlike parts: children at 1.4-1.9 times the non-Indigenous rate, adults 17-64 at 0.9-1.1 times, 65+ below 1 (24 admissions). By 2021 every band from 8 to 64 is well above 1 (1.47 to 1.85) while 0-7 is unchanged (1.88 to 1.90) and 65+ is 0.67 (0.50-0.90).
- Per person, the First Nations rate rose by 65% (17-25), 66% (26-39) and 83% (40-64) (table 3d, check 5.3); in 0-7 and 65+ it did not rise.
- The 2011 parity depends on the denominator, not on age: with the Census-based 669,900 the 2011 age-standardised ratio is 1.18 (1.10-1.26), close to 2016. The research file quotes an AIHW age-standardised ratio of about 1.3 for serious land-transport injury in 2010-11 to 2014-15; that is a different measure and period, but it is nearer to 1.18 than to 0.97.
- The two ways of splitting the 5-year groups give the same answer to two decimals.

**Caveats.** Back-cast denominators assume 2021-level identification throughout (C2). The split of boundary groups is an approximation. Children's ratio rests on 86-92 admissions a year (interval roughly 1.5-2.4), so a change of up to about 20% cannot be excluded. The ratio is of admissions per head, not of crash risk per kilometre.

## Check 5.2. The rise by remoteness (ch5 C1, C4)

**Question.** Interpretation key: a rise spread evenly across areas, including Major Cities, fits better identification; a rise concentrated in remote areas fits a real change.
**Method.** Remoteness blocks (no `n.p.` cells in any year), 2011 vs 2021 counts for each group, share of each group's rise, and 3-year averages as a robustness check. First Nations per-person rates by remoteness use ABS ERP_ATSI_REMOTE (back-cast, 2021 boundaries).

**Table 2a. Admissions by remoteness of residence, 2011 vs 2021**

| group | remoteness | 2011 | 2021 | change | pct_change | share_of_group_rise_pct | share_2011_pct | share_2021_pct |
|---|---|---|---|---|---|---|---|---|
| First Nations | Major Cities | 368 | 795 | 427 | 116.0 | 40.6 | 31.5 | 35.8 |
| First Nations | Regional | 455 | 885 | 430 | 94.5 | 40.8 | 39.0 | 39.9 |
| First Nations | Remote | 330 | 503 | 173 | 52.4 | 16.4 | 28.3 | 22.7 |
| First Nations | not classified (total - 3 bands) | 14 | 37 | 23 | 164.3 | 2.2 | 1.2 | 1.7 |
| First Nations | TOTAL | 1,167 | 2,220 | 1,053 | 90.2 | 100.0 | 100.0 | 100.0 |
| Non-Indigenous | Major Cities | 20,985 | 25,254 | 4,269 | 20.3 | 89.7 | 65.6 | 68.7 |
| Non-Indigenous | Regional | 9,717 | 10,332 | 615 | 6.3 | 12.9 | 30.4 | 28.1 |
| Non-Indigenous | Remote | 789 | 600 | -189 | -24.0 | -4.0 | 2.5 | 1.6 |
| Non-Indigenous | not classified (total - 3 bands) | 506 | 569 | 63 | 12.5 | 1.3 | 1.6 | 1.5 |
| Non-Indigenous | TOTAL | 31,997 | 36,755 | 4,758 | 14.9 | 100.0 | 100.0 | 100.0 |

**Table 2b. Same, 3-year averages (2011-13 vs 2019-21)**

| group | remoteness | avg_2011_13 | avg_2019_21 | pct_change |
|---|---|---|---|---|
| First Nations | Major Cities | 414.3 | 771.0 | 86.1 |
| First Nations | Regional | 513.3 | 833.3 | 62.3 |
| First Nations | Remote | 392.0 | 484.7 | 23.6 |
| Non-Indigenous | Major Cities | 21,355.7 | 24,859.7 | 16.4 |
| Non-Indigenous | Regional | 9,490.3 | 10,166.7 | 7.1 |
| Non-Indigenous | Remote | 785.3 | 632.7 | -19.4 |

**Table 2c. First Nations per-person rate by remoteness (ABS back-cast ERP by remoteness, Remote = Remote + Very Remote)**

| remoteness | adm_2011 | adm_2021 | count_pct | pop_2011 | pop_2021 | pop_pct | rate_2011 | rate_2016 | rate_2021 | rate_pct | rise_beyond_pop_growth |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Major Cities | 368 | 795 | 116 | 316,074 | 401,674 | 27 | 116.4 | 153.4 | 197.9 | 70 | 327.3 |
| Regional | 455 | 885 | 95 | 350,519 | 431,162 | 23 | 129.8 | 164.9 | 205.3 | 58 | 325.3 |
| Remote | 330 | 503 | 52 | 139,497 | 150,873 | 8 | 236.6 | 310.0 | 333.4 | 41 | 146.1 |

**Interpretation.**
- The First Nations rise is not concentrated in remote areas. Major Cities supply 40.6% of the rise (+116%), Regional 40.8% (+95%), Remote 16.4% (+52%). Remote residents were 28.3% of First Nations admissions in 2011 and 22.7% in 2021. On the interpretation key this fits better identification (or urban growth) more than a remote-driven real change. The 3-year averages sharpen the contrast: +86%, +62% and +24%.
- Per person the gradient is smaller but the ordering is the same: +70% (Major Cities), +58% (Regional), +41% (Remote). Population growth differs by band (+27%, +23%, +8%), which is why counts and rates give different pictures; the share of the rise beyond population growth is 41%, 41% and 18%.
- Remote is the band where the AIHW completeness figure was highest (99% for Very Remote in 2011-12, ch5 C1), so its +41% per-person rise (330 to 503 admissions on a population up 8%) is the least exposed to identification error. It is still a large rise. Whether the excess in the other two bands is identification or real is not decided by these data; check 5.8 (table 8e) puts a number on it.
- Remote admissions of both groups taken together barely changed (1,119 to 1,103), so First Nations people's share of Remote admissions went from 29.5% to 45.6% because 173 more First Nations admissions replaced 189 fewer non-Indigenous ones. These data cannot say why (the non-Indigenous Remote population is not in the files we hold).

**Caveats.** Residence, not crash location. The Remote population by band is a back-cast; an unclassified remainder (14 admissions in 2011, 37 in 2021) is shown separately. There are no non-Indigenous population estimates by remoteness here, so no non-Indigenous per-person comparison by band.

## Check 5.3. The rise by road user and by age band (ch5 C5-C8)

**Question.** Does the rise sit in motorcyclists and in adults, and not in pedestrians or children?
**Method.** Road-user block: four categories are complete; the other four (heavy transport, pick-up or van, bus, other) have 16 suppressed cells in 2011/2016/2021 and 62 over the series (table 3b), so their reported counts are lower bounds and they are combined into "all other" as total minus the four listed. Age block: no suppressed cells in 2011/2016/2021 (the only four are 2014 July-December, ages 0-7 and 65+, so 2014 is not used for age). "Car" is the workbook's combined "Car driver, passenger or unknown position".

**Table 3a. Admissions by road user, 2011 vs 2021**

| group | road_user | 2011 | 2021 | change | pct_change | share_of_group_rise_pct | share_2011_pct | share_2021_pct |
|---|---|---|---|---|---|---|---|---|
| First Nations | Car driver, passenger or unknown position | 617 | 1,158 | 541 | 87.7 | 51.4 | 52.9 | 52.2 |
| First Nations | Motorcyclist | 187 | 520 | 333 | 178.1 | 31.6 | 16.0 | 23.4 |
| First Nations | Pedal cyclist | 121 | 207 | 86 | 71.1 | 8.2 | 10.4 | 9.3 |
| First Nations | Pedestrian | 180 | 235 | 55 | 30.6 | 5.2 | 15.4 | 10.6 |
| First Nations | all other road users (total - 4 listed; includes suppressed cells) | 62 | 100 | 38 | 61.3 | 3.6 | 5.3 | 4.5 |
| First Nations | TOTAL | 1,167 | 2,220 | 1,053 | 90.2 | 100.0 | 100.0 | 100.0 |
| Non-Indigenous | Car driver, passenger or unknown position | 15,597 | 17,098 | 1,501 | 9.6 | 31.5 | 48.7 | 46.5 |
| Non-Indigenous | Motorcyclist | 7,185 | 8,259 | 1,074 | 14.9 | 22.6 | 22.5 | 22.5 |
| Non-Indigenous | Pedal cyclist | 5,174 | 7,861 | 2,687 | 51.9 | 56.5 | 16.2 | 21.4 |
| Non-Indigenous | Pedestrian | 2,522 | 2,072 | -450 | -17.8 | -9.5 | 7.9 | 5.6 |
| Non-Indigenous | all other road users (total - 4 listed; includes suppressed cells) | 1,519 | 1,465 | -54 | -3.6 | -1.1 | 4.7 | 4.0 |
| Non-Indigenous | TOTAL | 31,997 | 36,755 | 4,758 | 14.9 | 100.0 | 100.0 | 100.0 |

**Table 3b. The four small road-user categories: suppressed cells (their reported counts are lower bounds, so they are lumped as 'all other' above)**

| category | group | np_cells_all_years | cells | np_cells_2011_2021 | reported_2011 | reported_2021 |
|---|---|---|---|---|---|---|
| Heavy transport driver, passenger or unknown position | First Nations people | 5 | 22 | 2 | 11 | 7 |
| Heavy transport driver, passenger or unknown position | Non-Indigenous | 5 | 22 | 2 | 287 | 223 |
| Pick-up truck or van occupant | First Nations people | 11 | 22 | 2 | – | 28 |
| Pick-up truck or van occupant | Non-Indigenous | 11 | 22 | 2 | – | 312 |
| Bus occupant | First Nations people | 14 | 21 | 2 | – | 7 |
| Bus occupant | Non-Indigenous | 14 | 22 | 2 | 117 | 84 |
| Other or unknown | First Nations people | 1 | 22 | 0 | 34 | 52 |
| Other or unknown | Non-Indigenous | 1 | 22 | 0 | 559 | 541 |

**Table 3c. Admissions by age band, 2011 vs 2021**

| group | age | 2011 | 2021 | change | pct_change | share_of_group_rise_pct | share_2011_pct | share_2021_pct |
|---|---|---|---|---|---|---|---|---|
| First Nations | 0-7 | 92 | 86 | -6 | -6.5 | -0.6 | 7.9 | 3.9 |
| First Nations | 8-16 | 204 | 291 | 87 | 42.6 | 8.3 | 17.5 | 13.1 |
| First Nations | 17-25 | 335 | 686 | 351 | 104.8 | 33.3 | 28.7 | 30.9 |
| First Nations | 26-39 | 286 | 597 | 311 | 108.7 | 29.5 | 24.5 | 26.9 |
| First Nations | 40-64 | 226 | 515 | 289 | 127.9 | 27.4 | 19.4 | 23.2 |
| First Nations | 65+ | 24 | 45 | 21 | 87.5 | 2.0 | 2.1 | 2.0 |
| First Nations | age not stated / suppressed (total - bands) | 0 | 0 | 0 | – | 0.0 | 0.0 | 0.0 |
| First Nations | TOTAL | 1,167 | 2,220 | 1,053 | 90.2 | 100.0 | 100.0 | 100.0 |
| Non-Indigenous | 0-7 | 614 | 610 | -4 | -0.7 | -0.1 | 1.9 | 1.7 |
| Non-Indigenous | 8-16 | 2,277 | 2,533 | 256 | 11.2 | 5.4 | 7.1 | 6.9 |
| Non-Indigenous | 17-25 | 7,546 | 7,225 | -321 | -4.3 | -6.7 | 23.6 | 19.7 |
| Non-Indigenous | 26-39 | 7,659 | 8,689 | 1,030 | 13.4 | 21.6 | 23.9 | 23.6 |
| Non-Indigenous | 40-64 | 10,166 | 12,337 | 2,171 | 21.4 | 45.6 | 31.8 | 33.6 |
| Non-Indigenous | 65+ | 3,735 | 5,361 | 1,626 | 43.5 | 34.2 | 11.7 | 14.6 |
| Non-Indigenous | age not stated / suppressed (total - bands) | 0 | 0 | 0 | – | 0.0 | 0.0 | 0.0 |
| Non-Indigenous | TOTAL | 31,997 | 36,755 | 4,758 | 14.9 | 100.0 | 100.0 | 100.0 |

**Table 3d. Change 2011 to 2021 by age band: counts and per-person rates (First Nations vs non-Indigenous)**

| age | fn_count_pct | fn_rate_pct | ni_count_pct | ni_rate_pct |
|---|---|---|---|---|
| 0-7 | -6.5 | -7.1 | -0.7 | -8.0 |
| 8-16 | 42.6 | 14.5 | 11.2 | -2.8 |
| 17-25 | 104.8 | 65.0 | -4.3 | -4.0 |
| 26-39 | 108.7 | 66.2 | 13.4 | -3.7 |
| 40-64 | 127.9 | 83.0 | 21.4 | 10.3 |
| 65+ | 87.5 | -4.3 | 43.5 | 3.1 |

**Table 3e. Motorcyclists by year (the one cut the blocks allow: road user x year; no age, remoteness or state split exists for motorcyclists)**

| year | fn_motorcyclists | fn_total | fn_share_pct | ni_motorcyclists | ni_share_pct |
|---|---|---|---|---|---|
| 2011 | 187 | 1,167 | 16.0 | 7,185 | 22.5 |
| 2012 | 218 | 1,404 | 15.5 | 7,348 | 23.1 |
| 2013 | 267 | 1,414 | 18.9 | 7,617 | 23.2 |
| 2014 | 254 | 1,456 | 17.4 | 7,919 | 23.7 |
| 2015 | 273 | 1,600 | 17.1 | 7,855 | 22.6 |
| 2016 | 296 | 1,669 | 17.7 | 8,111 | 22.1 |
| 2017 | 319 | 1,733 | 18.4 | 8,318 | 22.5 |
| 2018 | 333 | 1,930 | 17.3 | 8,200 | 22.0 |
| 2019 | 353 | 1,856 | 19.0 | 8,463 | 22.6 |
| 2020 | 545 | 2,290 | 23.8 | 8,038 | 22.8 |
| 2021 | 520 | 2,220 | 23.4 | 8,259 | 22.5 |

**Interpretation.**
- Every road-user group rose faster for First Nations people than for non-Indigenous people: car occupants +88% (non-Indigenous +10%), motorcyclists +178% (+15%), cyclists +71% (+52%), pedestrians +31% (-18%). Car occupants supply 51.4% of the First Nations rise, motorcyclists 31.6% (333 of 1,053, confirmed), cyclists 8.2%, pedestrians 5.2% (confirmed), all other 3.6%. The non-Indigenous rise is mostly cyclists (56.5%).
- Motorcyclists were 16.0% of First Nations admissions in 2011 and 23.4% in 2021; for non-Indigenous people the share stayed at 22.5%. The step is in 2020 (353 to 545, +192 of the year's +434, 44%) and it stayed in 2021 (520). Half-year counts: 2019 July-December 186, 2020 January-June 248, July-December 297, 2021 274.
- By age, ages 17-64 supply 90.2% of the rise (33.3% + 29.5% + 27.4%); 0-7 fell 6.5%. Per person the First Nations rate rose 65-83% in these bands against -4% to +10% for non-Indigenous people. Ages 8-16 rose 43% in count but only 14.5% per person; ages 65+ show no per-person rise (-4%, on 24 and 45 admissions).
- A uniform improvement in identification would lift every age band; the flat 0-7 and 65+ rates do not show that, but they rest on small counts (24 to 92).

**What cannot be crossed.** The blocks are one-way (age, road user, remoteness and counterparty are separate tables), so motorcyclists cannot be split by age, remoteness, state or counterparty, and the claim that the motorcyclist rise is among adults or in remote areas cannot be tested here. Table 3e is the only motorcyclist cut available (by year, and by half-year above). A new data request would be needed (ch5 section 6 item 4).

## Check 5.4. The rise by counterparty (ch5 C4, C6)

**Method.** Counterparty block (four categories, no suppressed cells). Single-vehicle = fixed or stationary object plus non-collision transport accident.

**Table 4a. Admissions by counterparty (what the person's vehicle hit or whether it was single-vehicle), 2011 vs 2021**

| group | counterparty | 2011 | 2021 | change | pct_change | share_of_group_rise_pct | share_2011_pct | share_2021_pct |
|---|---|---|---|---|---|---|---|---|
| First Nations | Car, pick-up truck or van | 391 | 746 | 355 | 90.8 | 33.7 | 33.5 | 33.6 |
| First Nations | Fixed or stationary object | 192 | 369 | 177 | 92.2 | 16.8 | 16.5 | 16.6 |
| First Nations | Non-collision transport accident | 362 | 742 | 380 | 105.0 | 36.1 | 31.0 | 33.4 |
| First Nations | Other | 222 | 363 | 141 | 63.5 | 13.4 | 19.0 | 16.4 |
| First Nations | TOTAL | 1,167 | 2,220 | 1,053 | 90.2 | 100.0 | 100.0 | 100.0 |
| Non-Indigenous | Car, pick-up truck or van | 13,293 | 15,252 | 1,959 | 14.7 | 41.2 | 41.5 | 41.5 |
| Non-Indigenous | Fixed or stationary object | 4,601 | 5,150 | 549 | 11.9 | 11.5 | 14.4 | 14.0 |
| Non-Indigenous | Non-collision transport accident | 8,059 | 9,866 | 1,807 | 22.4 | 38.0 | 25.2 | 26.8 |
| Non-Indigenous | Other | 6,044 | 6,487 | 443 | 7.3 | 9.3 | 18.9 | 17.6 |
| Non-Indigenous | TOTAL | 31,997 | 36,755 | 4,758 | 14.9 | 100.0 | 100.0 | 100.0 |

**Table 4b. Single-vehicle share (fixed object + non-collision) of each group's admissions**

| year | fn_single_vehicle_pct | ni_single_vehicle_pct |
|---|---|---|
| 2011 | 47.5 | 39.6 |
| 2012 | 49.3 | 39.9 |
| 2013 | 53.6 | 40.5 |
| 2014 | 51.5 | 40.8 |
| 2015 | 53.0 | 40.4 |
| 2016 | 51.4 | 39.3 |
| 2017 | 50.2 | 39.0 |
| 2018 | 54.7 | 39.5 |
| 2019 | 50.6 | 38.5 |
| 2020 | 52.4 | 43.1 |
| 2021 | 50.0 | 40.9 |

**Interpretation.** The First Nations rise is broad across what the vehicle hit: +91% (car, pick-up or van), +92% (fixed object), +105% (non-collision), +64% (other), against +15%, +12%, +22% and +7% for non-Indigenous people. The crash-type mix barely moved (each category within 2.4 points of its 2011 share). So the rise is not a change in crash type. Single-vehicle crashes are a larger share for First Nations people throughout (47.5% to 50.0%, peak 54.7% in 2018) than for non-Indigenous people (39.6% to 40.9%), which supports the level difference in C4 (residence in places with long single-vehicle trips), not the trend. A better-identification explanation and a broad real increase both predict an unchanged mix, so this check does not discriminate between them.

## Check 5.5. "Not stated" Indigenous status (ch5 C1)

**Question.** The not-stated pool fell from 869 to 530. If every reduction were a First Nations person newly identified, how much of the +1,053 could that explain?
**Method.** Not stated = T1 Total minus First Nations minus non-Indigenous (confirmed identical to the national traffic total). Three scenarios: (A) hard cap, all 339 fewer not-stated records are First Nations; (B) if the 2011 not-stated share (2.55%) had held in 2021, the shortfall would be 479; all of it First Nations; (C) the reduction shared between groups in proportion to First Nations people's share of identified records (5.7% in 2021).

**Table 5a. Not-stated Indigenous status per year (total - First Nations - non-Indigenous; T1)**

| year | total | fn | ni | not_stated | share_pct | fn_share_of_identified_pct | not_stated_change_vs_2011 |
|---|---|---|---|---|---|---|---|
| 2011 | 34,033 | 1,167 | 31,997 | 869 | 2.6 | 3.5 | 0 |
| 2012 | 34,024 | 1,404 | 31,790 | 830 | 2.4 | 4.2 | -39 |
| 2013 | 35,001 | 1,414 | 32,839 | 748 | 2.1 | 4.1 | -121 |
| 2014 | 35,515 | 1,456 | 33,361 | 698 | 2.0 | 4.2 | -171 |
| 2015 | 37,082 | 1,600 | 34,773 | 709 | 1.9 | 4.4 | -160 |
| 2016 | 38,963 | 1,669 | 36,684 | 610 | 1.6 | 4.4 | -259 |
| 2017 | 39,339 | 1,733 | 37,030 | 576 | 1.5 | 4.5 | -293 |
| 2018 | 39,590 | 1,930 | 37,198 | 462 | 1.2 | 4.9 | -407 |
| 2019 | 39,866 | 1,856 | 37,482 | 528 | 1.3 | 4.7 | -341 |
| 2020 | 37,966 | 2,290 | 35,186 | 490 | 1.3 | 6.1 | -379 |
| 2021 | 39,505 | 2,220 | 36,755 | 530 | 1.3 | 5.7 | -339 |

**Table 5b. How much of the +1,053 First Nations rise could the shrinking not-stated pool explain?**

| scenario | admissions | pct_of_fn_rise |
|---|---|---|
| A. every one of the 339 fewer not-stated records is a newly identified First Nations admission (hard cap) | 339 | 32.2 |
| B. not-stated share had stayed at its 2011 share (2.55%): the shortfall in 2021 is all First Nations | 479 | 45.5 |
| C. the 339 reduction split between groups in proportion to First Nations share of identified records (2021 share 5.7%) | 19 | 1.8 |

**Table 5c. The same cap (scenario A) by period; a negative fall means the not-stated pool grew**

| period | fn_rise | not_stated_fall | cap_pct_of_rise |
|---|---|---|---|
| 2011-2016 | 502 | 259 | 51.6 |
| 2016-2021 | 551 | 80 | 14.5 |
| 2011-2018 | 763 | 407 | 53.3 |
| 2018-2021 | 290 | -68 | -23.4 |
| 2011-2021 | 1,053 | 339 | 32.2 |

**Interpretation.**
- The most the shrinking not-stated pool could explain is 339 admissions, 32.2% of the rise (scenario A); 45.5% if the 2011 share had held (B). Both are caps, not estimates: First Nations people are 3.5-5.7% of identified records, and a proportional split (C) gives 19 admissions, 1.8%.
- The pool did not fall steadily. It fell by 407 to 2018 (462), then grew to 528 in 2019 and 530 in 2021. The cap is 53.3% of the First Nations rise to 2018 (407 of 763), but 2018-21 is the opposite sign: the pool grew by 68 while First Nations admissions rose by 290. By period: 2011-16 51.6%, 2016-21 14.5%.
- So not-stated records can account for some of the early rise at most, and almost none of the later rise.

**Caveats.** This bounds only the not-stated route. It does not cover First Nations people recorded as non-Indigenous (the 88% completeness route, check 5.8). The two routes partly overlap. National totals only; state and remoteness splits of not stated are not available (ch5 section 6 item 3).

## Check 5.6. The rise in two halves: 2011-16 and 2016-21 (ch5 C2)

**Question.** The Census identification jump is between 2016 and 2021. Is the rise larger in the second half?
**Method.** Counts in 2011, 2016, 2021 by group, by remoteness and by road user; per-person rates with back-cast denominators; six-monthly counts for timing.

**Table 6a. Counts: the two halves of the decade**

| group | y2011 | y2016 | y2021 | change_11_16 | pct_11_16 | change_16_21 | pct_16_21 | share_of_rise_in_11_16 | share_of_rise_in_16_21 |
|---|---|---|---|---|---|---|---|---|---|
| First Nations | 1,167 | 1,669 | 2,220 | 502 | 43.0 | 551 | 33.0 | 47.7 | 52.3 |
| Non-Indigenous | 31,997 | 36,684 | 36,755 | 4,687 | 14.6 | 71 | 0.2 | 98.5 | 1.5 |

**Table 6b. First Nations rise by remoteness and road user in each half**

| cut | category | y2011 | y2016 | y2021 | pct_11_16 | pct_16_21 | share_of_fn_rise_11_16 | share_of_fn_rise_16_21 |
|---|---|---|---|---|---|---|---|---|
| remoteness | Major Cities | 368 | 551 | 795 | 49.7 | 44.3 | 36.5 | 44.3 |
| remoteness | Regional | 455 | 648 | 885 | 42.4 | 36.6 | 38.4 | 43.0 |
| remoteness | Remote | 330 | 454 | 503 | 37.6 | 10.8 | 24.7 | 8.9 |
| road user | Car driver, passenger or unknown position | 617 | 928 | 1,158 | 50.4 | 24.8 | 62.0 | 41.7 |
| road user | Motorcyclist | 187 | 296 | 520 | 58.3 | 75.7 | 21.7 | 40.7 |
| road user | Pedal cyclist | 121 | 190 | 207 | 57.0 | 8.9 | 13.7 | 3.1 |
| road user | Pedestrian | 180 | 190 | 235 | 5.6 | 23.7 | 2.0 | 8.2 |

**Table 6c. Per-person view of the two halves (back-cast denominators)**

| period | fn_pop_pct | fn_count_pct | fn_rate_pct |
|---|---|---|---|
| 2011-16 | 11.5 | 43.0 | 28.3 |
| 2016-21 | 9.5 | 33.0 | 21.5 |

**Table 6d. Year-by-year counts**

| year | fn | fn_yoy_pct | ni | ni_yoy_pct |
|---|---|---|---|---|
| 2011 | 1,167 | – | 31,997 | – |
| 2012 | 1,404 | 20.3 | 31,790 | -0.6 |
| 2013 | 1,414 | 0.7 | 32,839 | 3.3 |
| 2014 | 1,456 | 3.0 | 33,361 | 1.6 |
| 2015 | 1,600 | 9.9 | 34,773 | 4.2 |
| 2016 | 1,669 | 4.3 | 36,684 | 5.5 |
| 2017 | 1,733 | 3.8 | 37,030 | 0.9 |
| 2018 | 1,930 | 11.4 | 37,198 | 0.5 |
| 2019 | 1,856 | -3.8 | 37,482 | 0.8 |
| 2020 | 2,290 | 23.4 | 35,186 | -6.1 |
| 2021 | 2,220 | -3.1 | 36,755 | 4.5 |

**Table 6e. Six-monthly admissions (no single step is visible before 2020)**

| year | FN Jan-Jun | FN Jul-Dec | NI Jan-Jun | NI Jul-Dec |
|---|---|---|---|---|
| 2011 | 559 | 608 | 15,644 | 16,353 |
| 2012 | 648 | 756 | 16,097 | 15,693 |
| 2013 | 683 | 731 | 16,017 | 16,822 |
| 2014 | 728 | 728 | 16,578 | 16,783 |
| 2015 | 746 | 854 | 17,293 | 17,480 |
| 2016 | 809 | 860 | 18,363 | 18,321 |
| 2017 | 832 | 901 | 18,605 | 18,425 |
| 2018 | 894 | 1,036 | 18,680 | 18,518 |
| 2019 | 898 | 958 | 18,789 | 18,693 |
| 2020 | 990 | 1,300 | 16,496 | 18,690 |
| 2021 | 1,117 | 1,103 | 19,260 | 17,495 |

**Interpretation.**
- The two halves are about equal: +502 (47.7%) then +551 (52.3%); +43.0% then +33.0% in count and +28.3% then +21.5% per person. The per-person rise is larger in the first half, which does not fit a late identification step. Non-Indigenous admissions rose +14.6% in 2011-16 and +0.2% in 2016-21, so the national flattening after 2016 (NSW break, ch1) did not occur for First Nations people.
- The mix of the rise changes. In 2011-16 the rise is spread like the 2011 profile (Major Cities 36.5%, Regional 38.4%, Remote 24.7%; cars 62.0%, motorcyclists 21.7%). In 2016-21 Remote supplies only 8.9% (+10.8%) while Major Cities and Regional supply 87.3% (+44.3%, +36.6%), and motorcyclists supply 40.7% (+75.7%) against car occupants 41.7% (+24.8%). The later rise is more urban and more motorcycle-driven, which fits the later-half pattern in 5.2 and 5.3.
- The year-by-year path has no single step before 2020: no six-monthly change exceeds 17% before 2020 (largest: 2012 July-December on January-June +16.7%; 2018 +15.9%). In 2020 July-December First Nations admissions jumped +31.3% on January-June while non-Indigenous admissions rose +13.3% (the lockdown recovery); 2020's annual +23.4% (non-Indigenous -6.1%) is the largest year-on-year change.

**Caveats.** Vic (2012) and NSW (2017) admission-policy breaks lower later counts for both groups; they do not explain a First Nations rise. The back-cast population grows smoothly by construction (+11.5%, +9.5%) and cannot show a jump in identification.

## Check 5.7. Length of stay by remoteness, 2016-21 (ch5 C10)

**Method.** Remoteness block, bed days / admissions (bed days exclude people who died in hospital within 30 days), no suppressed cells. Aggregated cells, so no variance and no confidence interval for stays.

**Table 7a. Average stay (bed days per admission) by remoteness, 2016-21 pooled and selected years**

| remoteness | group | admissions_2016_21 | bed_days | avg_stay_pooled | stay_2016 | stay_2019 | stay_2021 |
|---|---|---|---|---|---|---|---|
| Major Cities | First Nations | 4,123 | 21,198 | 5.1 | 4.6 | 6.2 | 6.5 |
| Major Cities | Non-Indigenous | 150,493 | 731,574 | 4.9 | 5.3 | 4.9 | 4.6 |
| Regional | First Nations | 4,649 | 24,896 | 5.4 | 5.3 | 4.8 | 5.9 |
| Regional | Non-Indigenous | 60,787 | 361,793 | 6.0 | 6.3 | 5.8 | 5.7 |
| Remote | First Nations | 2,767 | 16,821 | 6.1 | 6.4 | 5.7 | 5.4 |
| Remote | Non-Indigenous | 3,949 | 19,357 | 4.9 | 5.1 | 4.7 | 6.3 |

**Table 7b. Average stay by year, remoteness and group**

| year | FN Major Cities | NI Major Cities | FN Regional | NI Regional | FN Remote | NI Remote |
|---|---|---|---|---|---|---|
| 2016 | 4.6 | 5.3 | 5.3 | 6.3 | 6.4 | 5.1 |
| 2017 | 4.3 | 5.0 | 4.5 | 6.2 | 7.0 | 5.4 |
| 2018 | 3.9 | 4.8 | 5.5 | 6.2 | 6.7 | 3.8 |
| 2019 | 6.2 | 4.9 | 4.8 | 5.8 | 5.7 | 4.7 |
| 2020 | 4.9 | 4.6 | 5.7 | 5.5 | 5.4 | 4.3 |
| 2021 | 6.5 | 4.6 | 5.9 | 5.7 | 5.4 | 6.3 |

**Table 7c. How much of the overall First Nations vs non-Indigenous stay difference (2016-21) is the remoteness mix?**

| measure | days |
|---|---|
| First Nations average stay, own remoteness mix (classified admissions only) | 5.45 |
| First Nations average stay if they had the non-Indigenous remoteness mix | 5.22 |
| Non-Indigenous average stay | 5.17 |
| First Nations minus non-Indigenous, as observed | 0.28 |
| ... of which remoteness mix | 0.23 |
| ... of which differences within bands | 0.05 |

**Interpretation.**
- Pooled 2016-21, First Nations residents of Remote areas stay 6.1 days against 4.9 for non-Indigenous residents (confirmed), a gap of 1.2 days. In Major Cities the gap is +0.3 (5.1 vs 4.9); in Regional areas First Nations stays are shorter (5.4 vs 6.0).
- The Remote gap is not stable. By year, First Nations Remote stays are 6.4, 7.0, 6.7, 5.7, 5.4, 5.4 and non-Indigenous Remote 5.1, 5.4, 3.8, 4.7, 4.3, 6.3 (about 650 non-Indigenous Remote admissions a year), so the gap goes from +2.9 days in 2018 to -0.9 in 2021. The pooled figure is carried by 2016-18.
- Between 2016 and 2021 the First Nations average stay rose in Major Cities (4.6 to 6.5) and Regional areas (5.3 to 5.9) and fell in Remote areas (6.4 to 5.4). The rise from 5.4 to 6.0 days quoted in C10 is an urban rise.
- Most of the overall First Nations vs non-Indigenous stay difference (+0.28 days) is the remoteness mix: 0.23 days would disappear if First Nations admissions had the non-Indigenous distribution across the three bands.

**Caveats.** A longer stay may mean severity, transfers (stays are counted by episode) or discharge circumstances; these data cannot separate them. The claim "root causes of remote severity" on the site (fact-check row 8) is not supported by a stable gap.

## Check 5.8. The bound arithmetic (ch5 section 0 and section 3)

**Question.** Does "roughly 60% of the +1,053 rise standing after population growth and a generous identification correction" follow from the numbers?
**Method.** Step by step from the 2011 count and the ABS population change; the 88%-to-100% completeness figure is the file's own (AIHW, 2011-12, public hospitals) and is not re-derived. Also done by remoteness band using completeness 77% for Major Cities and 99% for Very Remote (AIHW 2011-12, as quoted in the file); Regional (88%) is an assumption because the file gives no regional figure.

**Table 8a. The file's bound, step by step**

| step | value | pct_of_rise |
|---|---|---|
| 1. Rise in First Nations admissions 2011->2021 | 1,053 | 100.0 |
| 2. Population growth +22.03% applied to 2011 count: expected rise | 257 | 24.4 |
| 3. Identification 88% -> 100% (x1/0.88 = +13.64%) applied to the 2011 count alone | 159 | 15.1 |
| 4a. Remainder, additive (1 - 2 - 3), as the file's section 3 does | 637 | 60.5 |
| 4b. Remainder, multiplicative: 2021 count - 2011 x pop growth x 1/0.88 | 602 | 57.1 |
| 5. Remainder after population growth only (2021 count - 2011 x pop growth) | 796 | 75.6 |

**Table 8b. Per-person rise under each assumption**

| measure | pct |
|---|---|
| headline per-person rise (back-cast denominators) | 55.9 |
| after the 88%->100% identification correction (headline / 1.136) | 37.2 |
| with the Census-based 2011 denominator 669,900 (no numerator correction) | 29.5 |
| Census-based 2011 denominator AND identification correction | 14.0 |

**Table 8c. The same bound by remoteness band (assumed completeness: Major Cities 77% and Very Remote 99% from AIHW 2011-12; Regional 88% is an assumption)**

| remoteness | assumed_completeness_2011 | rise | pop_growth_part | identification_part | remainder_multiplicative | remainder_pct_of_band_rise |
|---|---|---|---|---|---|---|
| Major Cities | 77.0 | 427 | 100 | 110 | 188 | 43.9 |
| Regional | 88.0 | 430 | 105 | 62 | 249 | 57.9 |
| Remote | 99.0 | 173 | 27 | 3 | 142 | 82.4 |
| Sum of bands | – | 1,030 | 231 | 175 | 579 | 56.2 |

**Table 8d. Stacking the bounds (identification and not-stated overlap only partly; this is the extreme case)**

| layer | admissions | pct_of_rise |
|---|---|---|
| Rise 2011->21 | 1,053 | 100.0 |
| less population growth (back-cast) | -257 | -24.4 |
| less identification 88%->100% (multiplicative cross-term included) | -194 | -18.4 |
| = remainder (rate rise not explained by either) | 602 | 57.1 |
| less not-stated reduction, scenario A (all 339 are First Nations) | -339 | -32.2 |
| = remainder under the most generous stacking | 263 | 24.9 |

**Table 8e. Excess over the Remote band's per-person rise (Remote completeness about 99% in 2011-12; Remote rate rise = +41%)**

| remoteness | adm_2021 | expected_if_rate_rose_like_Remote | excess | rate_pct | excess_pct_of_fn_rise |
|---|---|---|---|---|---|
| Major Cities | 795 | 659 | 136 | 70 | 12.9 |
| Regional | 885 | 789 | 96 | 58 | 9.1 |
| Remote | 503 | 503 | 0 | 41 | 0.0 |
| Sum | 2,183 | 1,951 | 232 | – | 22.0 |

**Interpretation.**
- The steps check. Population growth (+22.03%) gives +257 (24.4% of the rise); the maximum identification correction is +13.64% of the 2011 count, +159 (15.1%). Applied one after the other, as multiplicative effects should be, they leave 602 (57.1%) as a rise in per-person recorded rate. Subtracted as in the file's section 3 arithmetic they leave 637 (60.5%). Both "roughly 60%" and "roughly 600 (about 57%)" are right readings of different calculations; the file should use the multiplicative one (602, 57%).
- After population growth alone, 796 (75.6%) remains. The identification correction applied by remoteness band (77% Major Cities, 88% Regional assumed, 99% Remote) leaves 579 of 1,030 classified (56.2%): it is larger in Major Cities (110 of 427) and almost nothing in Remote (3).
- Per person, the headline +55.9% becomes +37.2% after the identification correction, +29.5% with the Census-based 2011 denominator (669,900), and +14.0% with both. The file's "+30% to +55%" omits the numerator correction; the full range is about +14% to +56%.
- Table 8e is an identification-free comparison: if First Nations per-person rates in Major Cities and Regional areas had risen only as much as in Remote areas (+41%), 2021 admissions would be 232 lower (136 and 96), 22.0% of the rise. That is the share of the rise that identification, or a real change specific to towns and cities, would have to account for.
- Stacking the extreme cases (population growth, maximum identification correction, and all 339 fewer not-stated records as First Nations) still leaves 263 admissions (25%) unexplained. The routes overlap in part, so this is a floor, not an estimate.

**How much of the rise looks real.** Between about 25% (extreme stacking) and 76% (population growth only) of the rise in counts; 57% after the two corrections the file proposes. The per-person rise is likely in the range +30% to +40% (clean reference: +41% in Remote areas, where identification was already close to complete) and not below +14%. Identification and denominator effects are real but bounded; they cannot remove the rise. No post-2012 completeness estimate exists in our sources, so the correction factor remains a hypothesis.

## What could not be done (Chapter 5)

- Motorcyclists by age, remoteness or state: the blocks are one-way (check 5.3). Needs a new data request.
- State-level First Nations counts, so the NT/WA/SA vs NSW/Vic/Qld test (ch5 section 6 item 1) is not possible; the workbook is national.
- Non-Indigenous per-person rates by remoteness: no non-Indigenous population by remoteness in the files we hold (First Nations rates by remoteness were done).
- Age-specific First Nations population by single year: ABS gives 5-year groups; boundary groups were split (check 5.1), and 65+ is one band because the workbook does not split it.
- Confidence intervals for stays (aggregated cells).
- Not-stated counts by state or remoteness (national residual only).
- Any estimate of identification completeness after 2011-12.

## Appendix B. Full list of re-derived Chapter 5 numbers

<details><summary>113 numbers (click to expand)</summary>

| Claim | Their value | Our value | Status | Note |
|---|---|---|---|---|
| FN admissions 2011 | 1,167 | 1,167 | confirmed |  |
| FN admissions 2016 | 1,669 | 1,669 | confirmed |  |
| FN admissions 2021 | 2,220 | 2,220 | confirmed |  |
| FN admissions change 2011->21 (%) | 90 | 90 | confirmed |  |
| Non-Indigenous admissions 2011 | 31,997 | 31,997 | confirmed |  |
| Non-Indigenous admissions 2021 | 36,755 | 36,755 | confirmed |  |
| Non-Indigenous change (%) | 15 | 15 | confirmed |  |
| FN population change, back-cast 2011->21 (%) | 22 | 22 | confirmed |  |
| FN crude rate 2011 per 100k | 144.8 | 144.8 | confirmed |  |
| FN crude rate 2016 per 100k | 185.8 | 185.8 | confirmed |  |
| FN crude rate 2021 per 100k | 225.7 | 225.7 | confirmed |  |
| Non-Indigenous crude rate 2011 per 100k | 148.6 | 148.6 | confirmed |  |
| Non-Indigenous crude rate 2016 per 100k | 157.5 | 157.5 | confirmed |  |
| Non-Indigenous crude rate 2021 per 100k | 148.8 | 148.8 | confirmed |  |
| Crude ratio 2011 | 0.97 | 0.97 | confirmed |  |
| Crude ratio 2016 | 1.18 | 1.18 | confirmed |  |
| Crude ratio 2021 | 1.52 | 1.52 | confirmed |  |
| Pedestrian share of FN admissions 2016-21 (%), share of road-user block sum | 11.0 | 11.0 | confirmed |  |
| Pedestrian share of non-Indigenous admissions 2016-21 (%) | 6.3 | 6.3 | confirmed |  |
| FN in Remote 2016-21: count (numerator of 24.0%) | 2,767 | 2,767 | confirmed |  |
| FN remoteness-block total 2016-21 (denominator of 24.0%) | 11,539 | 11,539 | confirmed |  |
| FN share living Remote 2016-21 (%) | 24.0 | 24.0 | confirmed |  |
| Non-Indigenous in Remote 2016-21: count | 3,949 | 3,949 | confirmed |  |
| Non-Indigenous remoteness-block total 2016-21 | 215,229 | 215,229 | confirmed |  |
| Non-Indigenous share living Remote 2016-21 (%) | 1.8 | 1.8 | confirmed |  |
| Remote FN average stay 2016-21 (days) | 6.1 | 6.1 | confirmed |  |
| Remote non-Indigenous average stay 2016-21 (days) | 4.9 | 4.9 | confirmed |  |
| Major Cities FN average stay 2016-21 (days) | 5.1 | 5.1 | confirmed |  |
| Not stated 2011 | 869 | 869 | confirmed |  |
| Not stated 2012 | 830 | 830 | confirmed |  |
| Not stated 2013 | 748 | 748 | confirmed |  |
| Not stated 2014 | 698 | 698 | confirmed |  |
| Not stated 2015 | 709 | 709 | confirmed |  |
| Not stated 2016 | 610 | 610 | confirmed |  |
| Not stated 2017 | 576 | 576 | confirmed |  |
| Not stated 2018 | 462 | 462 | confirmed |  |
| Not stated 2019 | 528 | 528 | confirmed |  |
| Not stated 2020 | 490 | 490 | confirmed |  |
| Not stated 2021 | 530 | 530 | confirmed |  |
| Not stated share 2011 (%) | 2.6 | 2.6 | confirmed |  |
| Not stated share 2021 (%) | 1.3 | 1.3 | confirmed |  |
| Not-stated pool shrank by (2011->21) | 339 | 339 | confirmed |  |
| FN count grew by (2011->21) | 1,053 | 1,053 | confirmed |  |
| FN Major Cities 2011 | 368 | 368 | confirmed |  |
| FN Major Cities 2021 | 795 | 795 | confirmed |  |
| FN Remote 2011 | 330 | 330 | confirmed |  |
| FN Remote 2021 | 503 | 503 | confirmed |  |
| FN Major Cities change (%) | 116 | 116 | confirmed |  |
| FN Regional change (%) | 95 | 95 | confirmed |  |
| FN Remote change (%) | 52 | 52 | confirmed |  |
| Non-Indigenous Remote change (%) | -24 | -24 | confirmed |  |
| FN admissions half-year 2011 Jan-Jun | 559 | 559 | confirmed |  |
| FN admissions half-year 2011 Jul-Dec | 608 | 608 | confirmed |  |
| FN admissions half-year 2012 Jan-Jun | 648 | 648 | confirmed |  |
| FN admissions half-year 2012 Jul-Dec | 756 | 756 | confirmed |  |
| FN ages 17-64 change 2011->21 (%) | 112 | 112 | confirmed |  |
| FN ages 17-64 share of the rise (%) | 90 | 90 | confirmed |  |
| FN ages 0-7 2011 | 92 | 92 | confirmed |  |
| FN ages 0-7 2021 | 86 | 86 | confirmed |  |
| Identification bound: 1/0.88 - 1 (%) | 13.6 | 13.6 | confirmed |  |
| ... as admissions on the 2011 count ('about +160') | 160 | 159 | confirmed (rounds differently) |  |
| FN rate 2011 with 669,900 denominator | 174.2 | 174.2 | confirmed |  |
| ... change 2011->21 with 669,900 (%) | 30 | 30 | confirmed |  |
| ... change with back-cast denominator (%) ('+56%') | 56 | 56 | confirmed |  |
| FN count change 2011->16 (%) | 43 | 43 | confirmed |  |
| FN count change 2016->21 (%) | 33 | 33 | confirmed |  |
| C3: expected 2021 FN count holding 2011 age-specific counts fixed, back-cast growth by age band | 1,436 | 1,450 | CORRECTED |  |
| ... as % rise | 23 | 24 | CORRECTED |  |
| FN fixed-object + non-collision 2021 (count) | 1,111 | 1,111 | confirmed |  |
| ... share of FN 2021 (%) | 50 | 50 | confirmed |  |
| Non-Indigenous fixed-object + non-collision 2021 (count) | 15,016 | 15,016 | confirmed |  |
| ... share of non-Indigenous 2021 (%) | 41 | 41 | confirmed |  |
| FN share of all admissions in Remote 2011 (%) | 29.5 | 29.5 | confirmed |  |
| ... 2021 (%) | 45.6 | 45.6 | confirmed |  |
| FN share of all admissions in Major Cities 2011 (%) | 1.7 | 1.7 | confirmed |  |
| ... 2021 (%) | 3.1 | 3.1 | confirmed |  |
| FN car occupants share of FN admissions 2016-21 (%), road-user block sum | 54.5 | 54.5 | confirmed |  |
| FN car occupants change 2011->21 (%) | 88 | 88 | confirmed |  |
| FN non-collision change 2011->21 (%) | 105 | 105 | confirmed |  |
| FN pedestrians 2011 | 180 | 180 | confirmed |  |
| FN pedestrians 2021 | 235 | 235 | confirmed |  |
| FN pedestrians change (%) | 31 | 31 | confirmed |  |
| FN pedestrians share of the total rise (%) | 5 | 5 | confirmed |  |
| Non-Indigenous pedestrians change (%) | -18 | -18 | confirmed |  |
| FN pedestrian average stay 2016-21 (days) | 8.3 | 8.3 | confirmed |  |
| Non-Indigenous pedestrian average stay 2016-21 (days) | 10.6 | 10.6 | confirmed |  |
| FN motorcyclists 2011 | 187 | 187 | confirmed |  |
| FN motorcyclists 2021 | 520 | 520 | confirmed |  |
| FN motorcyclists change (%) | 178 | 178 | confirmed |  |
| FN motorcyclists rise | 333 | 333 | confirmed |  |
| ... share of the total rise (%) | 32 | 32 | confirmed |  |
| Non-Indigenous motorcyclists change (%) | 15 | 15 | confirmed |  |
| FN admissions 2019 | 1,856 | 1,856 | confirmed |  |
| FN admissions 2020 | 2,290 | 2,290 | confirmed |  |
| FN change 2019->20 (%) | 23 | 23 | confirmed |  |
| Non-Indigenous change 2019->20 (%) | -6 | -6 | confirmed |  |
| FN motorcyclists 2019 | 353 | 353 | confirmed |  |
| FN motorcyclists 2020 | 545 | 545 | confirmed |  |
| FN motorcyclists change 2019->20 (%) | 54 | 54 | confirmed |  |
| FN motorcyclists 2019 Jul-Dec | 186 | 186 | confirmed |  |
| FN motorcyclists 2020 Jul-Dec | 297 | 297 | confirmed |  |
| FN bed days per admission 2016 | 5.4 | 5.4 | confirmed |  |
| Non-Indigenous bed days per admission 2016 | 5.6 | 5.6 | confirmed |  |
| FN bed days per admission 2021 | 6.0 | 6.0 | confirmed |  |
| Non-Indigenous bed days per admission 2021 | 4.9 | 4.9 | confirmed |  |
| Population growth part of the rise (22% of 1,167) | 257 | 257 | confirmed |  |
| Remainder, additive reading: rise - 257 - 160 | 600 | 636 | CORRECTED | 1,053 - 257 - 160 = 636; their '600' is the multiplicative remainder (check 5.8) |
| ... as % of the rise, additive reading | 57 | 60 | CORRECTED | additive gives 60.4%; 57% is the multiplicative result (602) |
| Summary: '+22 points' from population growth | 22 | 22 | confirmed |  |
| Summary: 'about +14 points' from identification | 14 | 14 | confirmed |  |
| Fact-check: 2011 FN rate with 669,900 denominator | 174 | 174 | confirmed |  |
| Fact-check: crude ratio 2021 (225.7/148.8) | 1.52 | 1.52 | confirmed |  |
| Summary: per-person rise headline (+56%) | 56 | 56 | confirmed |  |

</details>
