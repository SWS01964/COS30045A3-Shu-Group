# T3b. Verification of snippet-only policy claims

Checked 2 December 2026. No existing file or website file was touched.

**Access result.** The Mid-term Review PDF, the Department and Minister pages, roadsafety.gov.au, AIHW (HTTP 403 / Cloudflare), IHACPA and archive.ph (CAPTCHA) all refused or timed out. The Wayback Machine opened two Data Hub or Office of Road Safety pages, then rate-limited (HTTP 429). Marks: [V] = page text read by me. [S] = search-engine summary or quoted extract only. Nothing below is guessed.

| # | Claim | Verdict | Exact quote and location | URL |
|---|---|---|---|---|
| 1 | Data Hub publishes hospitalised road injuries | **Confirmed [V]; series is older than T3 implied** | "A hospitalised injury is defined as an injury which results in the person being admitted to hospital, and subsequently discharged alive either on the same day or after one or more nights' stay in a hospital bed (deaths are excluded)." "Data is sourced from the Australian Institute of Health and Welfare." "Reference period: 2011 to 2021" (release 22 Sep 2023; last updated 18 Sep 2024). "Published data is current to 2021, and in general has a publication lag of approximately 2 years. Transfers between hospitals are only counted once in this dataset." Breakdowns listed: "year, remoteness, road user and vehicle type, sex, age group and 'counterparty'". 2021 = 39,505 hospitalised injuries (67% major cities, 29% regional, 3% remote). **No Indigenous status listed.** | Wayback 20260214: http://web.archive.org/web/20260214014020/https://datahub.roadsafety.gov.au/progress-reporting/hospitalised-injuries ; Office of Road Safety (Wayback 20260722): http://web.archive.org/web/20260722230048/https://www.officeofroadsafety.gov.au/data-hub/serious-injuries-data |
| 2a | Mid-term Review published Sep 2026 | **Confirmed [S, secondary]** | AfMA, 24 Sep 2026: "Released on 17 September by Ernst & Young (EY), the independent review ..." (I read this page.) | https://afma.org.au/road-safety-review-calls-for-renewed-focus/ |
| 2b | Review findings on deaths | **Confirmed [V as quoted by ACRS]** | ACRS: "average annual road deaths increased from 1,139 during the 2018–2020 baseline period to 1,217 during 2021–2024 – an increase of almost seven percent." Also: the review "did not directly assess implementation and outcomes of the National Road Safety Action Plan 2023-2025". | https://acrs.org.au/nrss-mid-term-review-must-be-a-turning-point-for-australias-road-safety-strategy/ |
| 2c | 30% serious-injury target kept / changed | **Still snippet-only [S]; not found** | Only the original NRSS wording surfaced: "an interim target that will be carefully assessed as part of the mid-term review" and baseline footnote "This baseline will be reassessed in 2025 as part of the mid-term review." (NRSS text via search extract.) I found no sentence from the review that says what happened to either. | https://www.roadsafety.gov.au/sites/default/files/documents/National-Road-Safety-Strategy-2021-30.pdf |
| 2d | National serious-injury data source now exists | **Not found in review; Data Hub series is the source (see 1)** | One search summary of the review says it notes no nationally agreed "serious injury" definition. [S], could not open the PDF to confirm wording. | Review PDF (not opened): https://www.officeofroadsafety.gov.au/sites/default/files/documents/Mid-term-Review-of-the-National-Road-Safety-Strategy-2021-30.pdf |
| 2e | Successor action plan | **Confirmed not yet published [S]** | McBain, quoted by AfMA (24 Sep 2026): "...how we can sharpen our collective efforts for the next action plan, which is in development." ACRS (23 Sep) also treats it as still to come. | AfMA link above |
| 3 | First Nations fatality baseline/target "due late 2025" published? | **Not found** | No published baseline or target surfaced. The performance-monitoring factsheet lists "number of deaths of Aboriginal and Torres Strait Islander people" as an indicator only [S]. A search summary of the review says it reports higher First Nations fatality rates but gives no target [S]. | https://www.roadsafety.gov.au/node/93 |
| 4 | ICD-10-AM Twelfth Edition groups e-bikes with mopeds | **Partly confirmed [S]; edition not confirmed** | AIHW technical note (search extract): "E-bike rider injuries are captured in a separate category covering motor scooters (seated vehicles similar to mopeds), mopeds and motorised bicycles." Codes shown include V20.10 and V21.10. AIHW: new e-mobility codes "expected from July 2026". IHACPA Thirteenth Edition advice: ICD-10-AM "classifies an electric bike (e-bike) as a motorcycle" (V20–V29, fifth character 0) and an e-scooter as a pedestrian conveyance [S]. The words "Twelfth Edition" and the 1 Jul 2022 date were **not** seen. | https://www.aihw.gov.au/reports/injury/e-scooter-e-bike-injuries-deaths-in-australia/contents/technical-notes/identification-e-scooter-e-bike-hospitalisations |
| 5 | Black Spot $150m 2026–27; Active Transport Fund | **Not checked** (time spent on 1–4) | – | – |

## Notes

**1. Data Hub.** It does publish hospitalised road injuries. Source AIHW. Definition: any admission, same day or longer, deaths excluded. That matches the agreed "any admission" measure. Latest year on the page is 2021, with a stated lag of about two years. The snapshot is from Feb 2026, so a later update could exist; I could not open the May 2026 snapshot (rate-limited). It gives remoteness, road user, vehicle type, sex and age, but not Indigenous status. T3 said "key figures for 2023 ... 9,395 pedestrians plus cyclists"; this page shows 2021 data, so that 2023 claim stays unverified. A related page dated 12 Jan 2026 exists in the page's link list.

**2. Mid-term Review.** Release date is 17 Sep 2026, written by EY. Deaths figures match ACRS. I could not read the review itself, so the serious-injury target status is open. The review headline is about data, e-mobility and rural/regional/remote roads (AfMA).

**3. First Nations.** No evidence it was published. Treat as "not published as far as I could find".

**4. E-bikes.** The grouping with mopeds and motorised bicycles is supported by AIHW wording. Do not name the Twelfth Edition on the website until the technical note is opened.

## What this changes

- **E1, "no national data source reports the agreed measure":** wrong as worded. A national AIHW-sourced series using "any admission" exists on the Data Hub [V]. Reword to: "the series runs 2011–2021, lags about two years, and has no Indigenous status".
- **T3 section 1, Data Hub "key figures for 2023 ... 9,395":** replace with 2021 = 39,505 [V], or drop 9,395 until checked.
- **T3 section 1, "From when the series starts: not verified":** now 2011 [V].
- **T3 section 1, Mid-term Review "mid-September 2026":** make it "17 September 2026, independent review by EY" [S secondary].
- **T3 section 1, serious-injury target status:** stays "not verified". Do not say the 30% target was kept or dropped.
- **T3 successor plan "none found":** keep, add "government says it is in development" [S].
- **M8, First Nations baseline "due late 2025: not verified":** change to "not found published".
- **E1 e-bike sentence:** keep the mopeds/motorised bicycles grouping; remove the "Twelfth Edition, 1 Jul 2022" and the "1 Jul vs 1 Oct 2026" detail unless opened.
- **Black Spot $150m and Active Transport Fund:** still [S].
