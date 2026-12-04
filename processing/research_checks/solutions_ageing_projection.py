"""T4: illustrative ageing projection. Constant 2019-21 per-person admission rates x ABS projected population 2031.
Run: python -I T4_projection.py <repo_root> <popproj_medium_csv> <popproj_scen_csv>"""
import sys, os
import pandas as pd
root, pj, ps = sys.argv[1:4]
raw = pd.read_excel(os.path.join(root, "Datas/hospitalisation_injury_publication_sep2023.xlsx"), sheet_name="raw")
raw = raw.rename(columns={"Calendar year": "year", "Cause of injury": "cause", "Age group": "age_group",
                          "Road user": "road_user", "Hospitalisations": "hosp"})
raw["hosp"] = raw["hosp"].fillna(0); raw["year"] = raw["year"].astype(int)
b = raw[raw.cause == "Traffic"]
print("road users:", sorted(b.road_user.unique()))
# ERP June quarter, as in data_checks.py
erp = pd.read_csv(os.path.join(root, "data/supplementary/raw/ABS_ERP_Q_AUS_persons_2011Q2-2021Q2.csv"), dtype={"AGE": str})
erp = erp[erp.TIME_PERIOD.str.endswith("-Q2")].copy(); erp["year"] = erp.TIME_PERIOD.str[:4].astype(int)
erp = erp[erp.AGE.str.isdigit()]; erp["n"] = erp.AGE.astype(int); erp = erp[erp.n <= 100]
def pop_erp(y, lo, hi): return erp[(erp.year == y) & erp.n.between(lo, hi)].OBS_VALUE.sum()
BANDS = {"65-74": (65, 74), "75+": (75, 200)}
def proj(path, scen=None):
    p = pd.read_csv(path, dtype={"AGE": str})
    p = p[(p.TIME_PERIOD == 2031)].copy(); p["AGE"] = p.AGE.replace({"A99": "100"})   # A99 = 100 and over
    p = p[p.AGE.str.isdigit()].copy(); p["n"] = p.AGE.astype(int)
    return p
pm = proj(pj)
pm = pm[(pm.ASGS_2011 == 0) & (pm.SEX_ABS == 3) & (pm.FERTILITY == 2) & (pm.MORTALITY == 2) & (pm.NOM == 2)]
print("ages in projection:", pm.n.min(), pm.n.max(), len(pm))
rows = []
for ru in ["Pedestrian", "Pedal cyclist"]:
    for bd, (lo, hi) in BANDS.items():
        cnt = [b[(b.year == y) & (b.road_user == ru) & (b.age_group == bd)].hosp.sum() for y in (2019, 2020, 2021)]
        c = sum(cnt) / 3
        pp = sum(pop_erp(y, lo, hi) for y in (2019, 2020, 2021)) / 3
        rate = c / pp * 1e5
        p31 = pm[pm.n.between(lo, hi)].OBS_VALUE.sum()
        rows.append(dict(road_user=ru, band=bd, avg_admissions_2019_21=c, avg_pop_2019_21=pp, rate_per_100k=rate,
                         pop_2031=p31, pop_growth_pct=(p31 / pp - 1) * 100, admissions_2031_const_rate=rate * p31 / 1e5))
df = pd.DataFrame(rows)
df["change_pct"] = (df.admissions_2031_const_rate / df.avg_admissions_2019_21 - 1) * 100
pd.set_option("display.max_columns", 20); pd.set_option("display.width", 250); pd.set_option("display.float_format", "{:,.1f}".format)
print(df)
for ru, g in df.groupby("road_user"):
    a, z = g.avg_admissions_2019_21.sum(), g.admissions_2031_const_rate.sum()
    print(ru, "65+ total: 2019-21 avg", round(a, 1), "-> 2031", round(z, 1), f"({(z/a-1)*100:.1f}%)")
# scenario range: all mortality/NOM combos (medium fertility not relevant to 65+ in 2031)
sc = pd.read_csv(ps, dtype={"AGE": str}); sc["AGE"] = sc.AGE.replace({"A99": "100"}); sc = sc[sc.AGE.str.isdigit()].copy(); sc["n"] = sc.AGE.astype(int)
out = []
for (f, m, nm), g in sc.groupby(["FERTILITY", "MORTALITY", "NOM"]):
    tot = {}
    for ru in ["Pedestrian", "Pedal cyclist"]:
        t = 0
        for _, r in df[df.road_user == ru].iterrows():
            lo, hi = BANDS[r.band]; t += r.rate_per_100k * g[g.n.between(lo, hi)].OBS_VALUE.sum() / 1e5
        tot[ru] = t
    out.append((f, m, nm, tot["Pedestrian"], tot["Pedal cyclist"]))
o = pd.DataFrame(out, columns=["fert", "mort", "nom", "ped_2031", "cyc_2031"])
print(o.describe().loc[["min", "max"]])
df.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t4data", "T4_projection_out.csv"), index=False)
