"""T2: dollar costs of the typical-year hospitalised road-injury toll and illustrative costs averted per T1 scenario.
Run: python -I T2_costs_calc.py   (needs pandas). Reads out/sol_scenarios.csv (from T1). Writes out/t2_*.csv and prints markdown.
Every unit cost below is quoted from a source in T2_costs.md section 7; nothing is estimated except where labelled "derived"."""
import os
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

# ---- T1 typical year 2017-19 (T1_burden.md section 2) ----
ADM, BED, DEATHS = 39598, 210074, 197.7

# ---- ABS CPI, All groups, weighted average of 8 capital cities (ABS Data API, dataflow CPI 2.0.0, index 10001, region 50) ----
cpi = {"2020-Q1": 81.0, "2020-Q2": 79.44, "2020-Q3": 80.67, "2020-Q4": 81.4,
       "2023-Q3": 93.94, "2023-Q4": 94.53, "2024-Q1": 95.41, "2024-Q2": 96.41, "2025-Q4": 100.32}
cpi_2020 = sum(cpi[f"2020-Q{i}"] for i in range(1, 5)) / 4            # calendar 2020 (BITRE/ANU price year)
cpi_fy2324 = sum(cpi[k] for k in ["2023-Q3", "2023-Q4", "2024-Q1", "2024-Q2"]) / 4  # 2023-24 financial year (IHACPA)
cpi_now = cpi["2025-Q4"]
f2020 = cpi_now / cpi_2020
f2324 = cpi_now / cpi_fy2324
print(f"CPI factors to 2025-Q4 dollars: from calendar 2020 x{f2020:.4f}; from FY2023-24 x{f2324:.4f}")

# ---- Hospital unit costs: IHACPA NHCDC public sector report 2023-24, Table 9 ----
all_acute_cost, all_acute_alos = 6415, 2.41       # average cost per admitted acute separation; average length of stay
overnight_cost, overnight_alos = 13126, 4.5       # overnight separations
per_day_all = all_acute_cost / all_acute_alos       # derived
per_day_overnight = overnight_cost / overnight_alos # derived
road_alos = BED / ADM

hosp = pd.DataFrame([
    ["A. Bed days x cost per patient day, all admitted acute (derived $6,415/2.41)", BED, per_day_all, 2324],
    ["A. Bed days x cost per patient day, overnight (derived $13,126/4.5)", BED, per_day_overnight, 2324],
    ["B. Admissions x overnight average cost ($13,126)", ADM, overnight_cost, 2324],
    ["B. Admissions x all-acute average cost ($6,415; includes same-day; floor)", ADM, all_acute_cost, 2324],
    ["C. Admissions x BITRE/ANU medical-related cost per hospitalised injury ($39,800, 2020$; hospital+medical+paramedical)", ADM, 39800, 2020],
], columns=["method", "volume", "unit_cost", "price_year"])
hosp["annual_cost_native_$m"] = hosp.volume * hosp.unit_cost / 1e6
hosp["factor"] = hosp.price_year.map({2324: f2324, 2020: f2020})
hosp["annual_cost_2025Q4_$m"] = hosp["annual_cost_native_$m"] * hosp.factor
hosp.to_csv(os.path.join(OUT, "t2_hospital_cost_typical_year.csv"), index=False)
print(f"Road-injury mean stay (T1) = {road_alos:.2f} days")
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',70); print(hosp.round(1).to_string())

# ---- Social cost: BITRE/ANU 2022 (2020 dollars) ----
soc_central = 241100                 # per hospitalised injury, hybrid human capital incl. disability costs
# WTP sensitivity (BITRE/ANU p.18): WTP values for severe (MAIS3+) disabling injuries 35% to 63% lower. Applied here to
# both MAIS3+ groups only (assumption); MAIS1-2 left unchanged (assumption). Table 4.41 totals ($m 2020):
sev, mild = 4587 + 2987, 1777
n_hosp = 1098 + 2721 + 34975
low_total = mild + sev * (1 - 0.63)
high_total = mild + sev * (1 - 0.35)
soc_wtp_low = low_total * 1e6 / n_hosp
soc_wtp_high = high_total * 1e6 / n_hosp
print(f"BITRE hospitalised injuries n={n_hosp}; cost/injury check = {(mild+sev)*1e6/n_hosp:,.0f}; WTP-sensitivity per injury {soc_wtp_low:,.0f} to {soc_wtp_high:,.0f}")
soc = pd.DataFrame([
    ["Admissions x $241,100 (BITRE hybrid human capital, central)", ADM * soc_central / 1e6, 2020],
    ["Admissions x WTP-sensitivity low (severe injuries 63% lower)", ADM * soc_wtp_low / 1e6, 2020],
    ["Admissions x WTP-sensitivity high (severe injuries 35% lower)", ADM * soc_wtp_high / 1e6, 2020],
], columns=["method", "annual_cost_native_$m", "price_year"])
soc["annual_cost_2025Q4_$m"] = soc["annual_cost_native_$m"] * f2020
# deaths valued separately
vsl_oia = 5.87e6         # OIA Jan 2026, 2025 dollars (5.87 m; headline 5.9 m)
fat_bitre = 2.9e6        # BITRE/ANU ~ per fatality, 2020 dollars
deaths = pd.DataFrame([
    ["In-hospital deaths x BITRE ~$2.9m per fatality (2020$)", DEATHS * fat_bitre / 1e6, 2020, DEATHS * fat_bitre / 1e6 * f2020],
    ["In-hospital deaths x OIA VSL $5.87m (2025$)", DEATHS * vsl_oia / 1e6, 2025, DEATHS * vsl_oia / 1e6],
], columns=["method", "annual_cost_native_$m", "price_year", "annual_cost_2025Q4_$m"])
soc.to_csv(os.path.join(OUT, "t2_social_cost_admissions.csv"), index=False)
deaths.to_csv(os.path.join(OUT, "t2_social_cost_deaths.csv"), index=False)
print(soc.round(0).to_string()); print(deaths.round(0).to_string())
print(f"In-hospital deaths as share of BITRE 1,187 deaths a year: {DEATHS/1187:.1%}")

# ---- Scenarios (T1) ----
sc = pd.read_csv(os.path.join(OUT, "sol_scenarios.csv"))
sc = sc[["scenario", "reach", "adm_averted_low", "adm_averted_high", "bed_days_averted_low", "bed_days_averted_high", "deaths_averted"]].copy()
# Hospital cost averted (NHCDC per-day cost x bed days averted), 2025-Q4 dollars
sc["hosp_low_$m"] = sc.bed_days_averted_low * per_day_all * f2324 / 1e6
sc["hosp_high_$m"] = sc.bed_days_averted_high * per_day_overnight * f2324 / 1e6
# Medical-related (BITRE) cost averted, 2025-Q4 dollars
sc["med_low_$m"] = sc.adm_averted_low * 39800 * f2020 / 1e6
sc["med_high_$m"] = sc.adm_averted_high * 39800 * f2020 / 1e6
# Social cost of admissions averted, 2025-Q4 dollars
sc["soc_low_$m"] = sc.adm_averted_low * soc_wtp_low * f2020 / 1e6
sc["soc_high_$m"] = sc.adm_averted_high * soc_central * f2020 / 1e6
# Deaths averted valued separately (BITRE $2.9m 2020$ -> OIA VSL), only where T1 gives a deaths effect
sc["death_low_$m"] = sc.deaths_averted * fat_bitre * f2020 / 1e6
sc["death_high_$m"] = sc.deaths_averted * vsl_oia / 1e6
sc.to_csv(os.path.join(OUT, "t2_scenarios_costs_averted.csv"), index=False)
pd.set_option("display.width", 250)
print(sc.round(1).to_string())
