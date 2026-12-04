# QA of SOLUTIONS.md (T6), 2 December 2026

Scope: fact-check and copy edit. Only `SOLUTIONS_v2.md` was written (plus this file); no repo file or `website/` file was touched.

## Summary

| Measure | Count |
|---|---|
| Numbers traced | about 330: every number in §0, §1 and §7; every table cell in §2–6; about 70 prose numbers in §2–6 (target was 40) |
| Numbers that failed | 3 errors (§0.2 "1–2%", §1.4 "about 5%" hospital share, §3 tie) plus 1 untraceable-as-stated (§0.1 "of that") |
| Rounding or wording inconsistencies | 7 (listed below) |
| Citation problems | 0 [S] sources in §7. §10: no URL or DOI on any T2, T3, T3b or T4 entry (pointers to origin files by design); T3b-3 lacked a mark (fixed); CtG is [S] but cited in §2.5 without "(unconfirmed)" (flagged, not changed) |
| Rule violations | 1 (§7.1 Chapter 5 heading "community-led"); 0 banned claims; 0 hype words ("unproven" is used as an evidence label, not as a claim) |
| Word-limit breaches | 0 in v1 and v2 (see the table at the end) |

Confirmed correct (no change): every figure in §1.1–1.3 and the §1.4 and §7.4 scenario tables against `sol_burden_summary.csv`, `sol_scenarios.csv`, `sol_overlap_*`, `sol_union.csv`, `sol_indicators.csv`, `t2_*.csv`; ageing 541 to 773, 908 to 1,220, 1,449 to 1,993 (+37.5%) against `T4_projection_out.csv`; 27.7% of deaths, 20.7% and 48.8% older-pedestrian shares; 36,807 sum; 70.1% union; 2.3 to 4.7 and about 4.5 times pedestrian rate; 1,314 (preliminary) and 1,130/1,129; ADR 98/01 scope (MA, MB, MC, NA, no retrofit); ADR 98/02 and 107/00 dates; E1 wording; hospital cost kept out of social cost; scenarios never summed; costs (Perth, WA bands, Victoria cycleway, Cairns 7.4, David Low Way 4.3, Veloway 0.4, $7,600 per life year); SYNTHESIS-derived figures (16.1%, 15.0%, 93%, 84%, 69.5%, 1.52/1.49, 31.6%).

## Findings

| # | Location | Issue | Severity | Fix applied | Source |
|---|---|---|---|---|---|
| 1 | §0.2 | "about 1–2% of all admissions" at half reach; the best case is 1.6–2.3% | error | "about 2%" | sol_scenarios.csv (M2sv 0.5 reach: 1.62–2.26%) |
| 2 | §1.4 last bullets | "Hospital cost averted is about 5% of social cost averted" holds for the typical year (590–647 / 11,879 = 5.0–5.4%) but not the scenarios (6%–34% by scenario) | error | Reworded: about 5% for the typical year, roughly 6–34% across scenarios | t2_scenarios_costs_averted.csv |
| 3 | §1.4 "Key honest message" | "no single measure moves the national total by more than about 2%" not scenario-bound; best case 2.3% | error (note 6a) | "in our scenarios … (best case 2.3%, at 50% reach)" | sol_scenarios.csv |
| 4 | §3 ranking | Method says ties go to the stronger evidence, yet M6 (evidence 2) and M5 (evidence 1) are both "8=" on score 4 | error (note 6e) | M6 rank 8, M5 rank 9; M8 10 and M10 11 unchanged; §8 item 11 updated | SYNTHESIS §3 rule |
| 5 | §7.1 Ch 5 heading | "Evaluated community-led licensing" describes government-run and George Institute-led programmes as community-led | error (note 6c) | "Licensing support with evaluation, safer rural roads, and better data" | SYN-56–58, T3-25, REPORT §4.4 |
| 6 | §7.2 intro | "Each action says how strong the evidence is" but bullets carry no labels; "about 2%" not tied to half reach | error (note 6b) | Added a label to all nine bullets (strong evidence = grade A; some evidence = B/C; unproven = D; "data step" for the linkage bullet); intro now "even at half reach … Each action carries an evidence label." (79 words) | §2–3 grades; §7.3 usage |
| 7 | §7.4 headline | "No single measure could cut … by more than about 2%" overstates and is not scenario-bound | error (note 6a) | "In our scenarios, even at half reach, no single measure cuts admissions over about 2%." (15 words) | sol_scenarios.csv |
| 8 | §7.4 alt text | "No single measure passes about 2%" contradicts the 2.3% best case in the same paragraph; "ten groups" but table has nine | error | "In our scenarios no single measure passes 2.3% of the national total"; "nine groups" | sol_scenarios.csv |
| 9 | §7.4 caveat | "together they cover 70.1%" reads as the groups shown, but 70.1% is the ten-group union (includes M6b, M11, all M2, not shown) | inconsistency | "the ten sizeable groups in this report (not all shown) together cover 70.1%" | sol_union.csv |
| 10 | §7.4 source note | M7b (same pedestrian group) gives 101–303 at 25% and 202–607 at 50% (0.5–1.5%), omitted | inconsistency | Added to the source note; still under 2% | sol_scenarios.csv |
| 11 | §0.1 | "197.7 more died" | style (note 6d) | "about 200" (exact kept in §1.1, §1.2, §2.1) | sol_overall.csv |
| 12 | §0.1 | "hospital care is about $0.6 billion of that" mixes 2023–24 and 2020 dollars and implies a subset | inconsistency | "(2023–24 dollars), roughly 5% of it" (5% as in §1.1, 2025 dollars); word count 145 to 148 | t2_hospital_cost_typical_year.csv |
| 13 | §3 M10 row | "+34% by 2031" is for all cyclists 65+, not M10's falls group | inconsistency | "all cyclists 65+ are projected +34% by 2031" | T4_projection_out.csv |
| 14 | §3 item 5, §8 item 12 | "about 2%" not scenario-bound | style | Added "in our scenarios" | as 3 |
| 15 | §2.1 | Mid-term Review release date rests on secondary sources (AfMA, ACRS) but is not marked unconfirmed, unlike §8 and §9 | inconsistency | Added "(secondary source, unconfirmed [T3b-2a])" | T3b #2a |
| 16 | §2.1 | "the second interim" unclear | style | "the serious-injury target being interim" | SYN-7 |
| 17 | §10 | T2, T3, T3b and T4 entries have no URL or DOI (origin lists hold them); T3b-3 had no mark | style | T3b-3 now "[not found; no URL]"; others not changed (by design, stated in §10 intro) | n/a |
| 18 | §10, §2.5 | CtG is [S] in §10 but cited in §2.5 as support for a direction without "(unconfirmed)" | style | Not changed; it supports a recommendation, not a number | n/a |
| 19 | §3 M7, M8 injuries scores | By the stated rule, M7's group (all pedestrians: 6.8% of admissions, 27.7% of deaths) could score 3; scored 2 as "large group, smaller gap". M8 deaths are not in the file, so "under 10% of deaths" cannot be checked. Every other score follows from the rule (M1 3, M2 3, M3 1, M4 2, M5 2, M6 1, M9 2, M10 1, M11 1). All products are correct | style (judgement) | Not changed; flag for the team | sol_burden_summary.csv |

Notes 6f (Melbourne BCR 13): SYNTHESIS §7 marks ref 22 (Stephan et al. 2019) [V: CC ch4 R32], and `CITATION_CHECK.md` R32 quotes "benefit-cost ratio of 13" from the paper's text, so the BCR may be used. `T2_costs.md` and `SOLUTIONS_PLAN.md` still call it [S] because T2 did not re-open it; that is a conflict between files, and the SYNTHESIS/CITATION_CHECK mark governs. SOLUTIONS.md does not use the figure (§2.3 uses only the −14% and −17%). Not added to §7 or elsewhere in v2.

## Changes made in SOLUTIONS_v2.md

1. §0.1 heading "(148 words)"; "197.7" to "about 200"; hospital sentence reworded (findings 11, 12).
2. §0.2 "about 1–2%" to "about 2%" (1).
3. §1.4 hospital-share bullet and key message (2, 3).
4. §2.1 interim wording and Mid-term Review mark (15, 16).
5. §3 table: M6 rank "8 (7)", M5 rank "9 (9)"; M10 row note (4, 13); change-list item 5 scoped (14).
6. §7.1 Chapter 5 heading (5).
7. §7.2 intro and nine pillar-bullet labels (6).
8. §7.4 headline, source note, caveat line, alt text (7–10).
9. §8 item 11 (ranking) and item 12 (scoped) (4, 14).
10. §10 T3b-3 mark (17).

## Word limits after edits (words, excluding labels and source tags)

| Item | Limit | v2 |
|---|---|---|
| Card headings | 12 | 9–11 |
| Card bullets | 50 | 36–49 |
| Closing intro | 80 | 79 |
| Pillar bullets (with label) | 25 | 17–25 |
| "What you can do" items | 20 | 19–20 |
| Figure headline | 15 | 15 |
| §0.1 / §0.2 | notes updated | 148 / 148 |
