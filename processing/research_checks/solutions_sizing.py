"""T1: addressable injury burden per road-safety measure (M1-M11, E1), illustrative scenarios and indicator baselines.
Project: Beyond the Road Toll (COS30045 A3); plan: report/research/SOLUTIONS_PLAN.md (T1); measures: report/research/SYNTHESIS.md section 3.

Run:  python -I solutions_sizing.py
Writes (OUT): sol_*.csv (one per table), sol_tables.md (every table as markdown) and ../T1_burden.md (the report; every
number in it is filled in from this script's results, so the report cannot drift from the data).

Conventions (follow processing/research_checks/data_checks.py):
 * national file Datas/hospitalisation_injury_publication_sep2023.xlsx, sheet "raw", cause "Traffic" only
 * admissions = Hospitalisations (= cases - died); sanity check 2011 = 34,033 and 2021 = 39,505
 * "typical year" = average of 2017-19 (pre-COVID, in-hospital deaths complete, bed days comparable)
 * bed days: all (Bed days) and survivors' (Bed days - Died_bed_days); survivors' stay = survivors' bed days / admissions
 * deaths = in-hospital deaths within 30 days (Died_cases); deaths per 1,000 admitted = died / cases * 1000, Wilson 95% interval,
   computed on the 3-year totals; deaths are not complete for 2020-21 (2021 = 0 in the file), so no 2021 death figure is used
 * "car occupants" = Car driver + Car passenger + Car unknown position (as in data_checks.py section 4)
 * remoteness = patient's residence, not crash site; no all-person population by remoteness exists, so no remoteness rates
 * dagger = fewer than 30 admissions a year in the cell; double dagger = fewer than 10 deaths a year
 * % change = yearly average 2011-13 -> yearly average 2019-21 (site convention)
 * Missing age / remoteness rows are dropped whenever the group is defined on that field; the amount dropped is reported
 * First Nations workbook: one-way blocks (age, road user, ...), 6-monthly rows summed to calendar years; "n.p." = suppressed
   = missing, never zero (sums skip n.p. cells, so they are lower bounds where any cell is suppressed; the count is reported)
 * scenarios: admissions averted = typical-year admissions x reach x effect (effects from SYNTHESIS section 3); illustrative, not forecasts
"""
import math, os
import numpy as np, pandas as pd

ROOT = "/Users/tritran2411/Desktop/COS30045A3-Shu-Group"
S_DIR = os.path.join(ROOT, "report/research/solutions")
OUT = os.path.join(ROOT, "processing/research_checks/out")
os.makedirs(OUT, exist_ok=True)
NAT = os.path.join(ROOT, "Datas/hospitalisation_injury_publication_sep2023.xlsx")
FNX = os.path.join(ROOT, "Datas/First-Nations-hospitalised-injuries-2023.xlsx")
YEARS = list(range(2011, 2022))
TY = [2017, 2018, 2019]
P1, P2 = [2011, 2012, 2013], [2019, 2020, 2021]
AGES = ["0-7", "8-16", "17-25", "26-39", "40-64", "65-74", "75+"]
Z = 1.96
TABLES = []          # (title, markdown)
MDT = {}             # key -> markdown, for the report
N = {}               # named numbers used in the report


# ------------------------------------------------------------------ helpers (copied from data_checks.py)
def wilson(d, n):
    if n == 0:
        return (np.nan, np.nan)
    p = d / n
    den = 1 + Z * Z / n
    ctr = (p + Z * Z / (2 * n)) / den
    hw = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / den
    return max(0.0, ctr - hw), min(1.0, ctr + hw)


def rr_ci(d1, n1, d2, n2):
    if min(d1, d2) == 0:
        return (np.nan, np.nan, np.nan)
    rr = (d1 / n1) / (d2 / n2)
    se = math.sqrt(1 / d1 - 1 / n1 + 1 / d2 - 1 / n2)
    return rr, rr * math.exp(-Z * se), rr * math.exp(Z * se)


def pct(a, b):
    return np.nan if (b == 0 or pd.isna(b) or pd.isna(a)) else (a / b - 1) * 100


def cell(x, dp=1):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    if isinstance(x, (int, np.integer)):
        return f"{x:,}"
    if isinstance(x, (float, np.floating)):
        return f"{x:,.{dp}f}"
    return str(x)


def md(df, dp=1, dps=None):
    dps = dps or {}
    head = "| " + " | ".join(str(c) for c in df.columns) + " |\n|" + "|".join("---" for _ in df.columns) + "|\n"
    cols = [[cell(v, dps.get(c, dp)) for v in df[c].tolist()] for c in df.columns]
    return head + "\n".join("| " + " | ".join(col[i] for col in cols) + " |" for i in range(len(df))) + "\n"


def emit(key, title, df, note="", dp=1, dps=None, csv=None, numeric=None):
    body = md(df, dp, dps) + (("\n" + note + "\n") if note else "")
    TABLES.append((title, body))
    MDT[key] = md(df, dp, dps)
    print("\n### " + title); print(body)
    out = numeric if numeric is not None else df
    if csv:
        out.to_csv(os.path.join(OUT, csv), index=False)


def f0(x):
    return "–" if pd.isna(x) else f"{x:,.0f}"


def f1(x):
    return "–" if pd.isna(x) else f"{x:,.1f}"


# ------------------------------------------------------------------ 0. load + sanity check
raw = pd.read_excel(NAT, sheet_name="raw")
raw = raw.rename(columns={"Calendar year": "year", "Month": "month", "ABS remoteness area": "remoteness",
                          "Cause of injury": "cause", "Age group": "age_group", "Sex": "sex",
                          "Road user": "road_user", "Counterparty": "counterparty",
                          "Count of cases": "cases", "Bed days": "bed_days", "Died_cases": "died",
                          "Died_bed_days": "died_bed_days", "Hospitalisations": "hosp"})
for c in ["cases", "bed_days", "died", "died_bed_days", "hosp"]:
    raw[c] = raw[c].fillna(0)
raw["year"] = raw["year"].astype(int)
raw["bed_surv"] = raw["bed_days"] - raw["died_bed_days"]
b = raw[raw.cause == "Traffic"].copy().reset_index(drop=True)
hy = b.groupby("year").hosp.sum()
assert int(hy[2011]) == 34033 and int(hy[2021]) == 39505, "sanity check failed"
print("SANITY OK: national traffic admissions 2011 =", int(hy[2011]), " 2021 =", int(hy[2021]))
ch1 = pd.read_csv(os.path.join(ROOT, "data/processed/ch1_trend.csv")).set_index("year")
assert all(int(hy[y]) == int(ch1.hosp[y]) for y in YEARS), "differs from ch1_trend.csv"

erp = pd.read_csv(os.path.join(ROOT, "data/supplementary/raw/ABS_ERP_Q_AUS_persons_2011Q2-2021Q2.csv"), dtype={"AGE": str})
erp = erp[erp["TIME_PERIOD"].str.endswith("-Q2")].copy()
erp["year"] = erp["TIME_PERIOD"].str[:4].astype(int)


def band(a):
    if a == "TOT":
        return "All ages"
    if not a.isdigit():
        return None
    n = int(a)
    if n > 100:
        return None
    for lo, hi, lab in [(0, 7, "0-7"), (8, 16, "8-16"), (17, 25, "17-25"), (26, 39, "26-39"), (40, 64, "40-64"), (65, 74, "65-74")]:
        if lo <= n <= hi:
            return lab
    return "75+"


erp["band"] = erp["AGE"].map(band)
pop = erp.dropna(subset=["band"]).groupby(["year", "band"])["OBS_VALUE"].sum()
assert abs(sum(pop[(2021, a)] for a in AGES) - pop[(2021, "All ages")]) < 1


def popy(y, kind):
    if kind == "all":
        return pop[(y, "All ages")]
    if kind == "65+":
        return pop[(y, "65-74")] + pop[(y, "75+")]
    if kind == "0-7":
        return pop[(y, "0-7")]
    raise ValueError(kind)


# ------------------------------------------------------------------ 1. group definitions (row masks over b)
CARS = ["Car driver", "Car passenger", "Car unknown position"]
HEAVY = ["Heavy transport driver", "Heavy transport passenger", "Heavy transport unknown position"]
MV_OCC = CARS + HEAVY + ["Bus occupant", "Pick-up truck or van occupant"]
CP_CAR, CP_HEAVY = "Car, pick-up truck or van", "Heavy transport vehicle or bus"
CP_2W = "2- or 3-wheeled motor vehicle"
CP_SV = ["Fixed or stationary object", "Non-collision transport accident"]
CP_MV = [CP_2W, CP_CAR, CP_HEAVY]                     # "another motor vehicle"
CP_PATH = ["Non-collision transport accident", "Fixed or stationary object", "Pedal cycle", "Pedestrian or animal"]
OLD = ["65-74", "75+"]
RURAL = ["Regional", "Remote"]

DIMS = {"road_user": "road_user", "cp": "counterparty", "rem": "remoteness", "age": "age_group"}
SPEC = {}      # name -> (label, filters)


def define(name, label, **f):
    SPEC[name] = (label, f)


def mask(f, skip=()):
    m = pd.Series(True, index=b.index)
    for k, v in f.items():
        if k in skip:
            continue
        v = v if isinstance(v, (list, tuple, set)) else [v]
        m &= b[DIMS[k]].isin(v)
    return m


RUN = ["Pedestrian", "Pedal cyclist", "Motorcyclist"]
define("ALL", "All traffic admissions (national)")
define("M1a", "M1a pedestrians, cyclists, motorcyclists hit by car/pick-up/van or heavy vehicle/bus, Major Cities residents",
       road_user=RUN, cp=[CP_CAR, CP_HEAVY], rem="Major Cities")
for ru in RUN:
    define(f"M1a_{ru}", f"  of which {ru.lower()}s", road_user=ru, cp=[CP_CAR, CP_HEAVY], rem="Major Cities")
define("M1b", "M1b all pedestrians (national); also M7b", road_user="Pedestrian")
define("M2", "M2 car occupants + motorcyclists, Regional + Remote residents", road_user=CARS + ["Motorcyclist"], rem=RURAL)
define("M2_sv", "  single-vehicle (fixed object + non-collision)", road_user=CARS + ["Motorcyclist"], rem=RURAL, cp=CP_SV)
define("M2_coll", "  collision with another motor vehicle (2-3-wheeler, car/pick-up/van, heavy/bus)", road_user=CARS + ["Motorcyclist"], rem=RURAL, cp=CP_MV)
define("M2_oth", "  other counterparty (cycle, pedestrian/animal, train, other, unspecified)", road_user=CARS + ["Motorcyclist"], rem=RURAL,
       cp=[c for c in sorted(b.counterparty.unique()) if c not in CP_SV + CP_MV])
define("M2c", "M2 car occupants, Regional + Remote", road_user=CARS, rem=RURAL)
define("M2c_sv", "  single-vehicle", road_user=CARS, rem=RURAL, cp=CP_SV)
define("M2c_coll", "  collision with another motor vehicle", road_user=CARS, rem=RURAL, cp=CP_MV)
define("M2m", "M2 motorcyclists, Regional + Remote", road_user="Motorcyclist", rem=RURAL)
define("M2m_sv", "  single-vehicle", road_user="Motorcyclist", rem=RURAL, cp=CP_SV)
define("M2m_coll", "  collision with another motor vehicle", road_user="Motorcyclist", rem=RURAL, cp=CP_MV)
define("M3", "M3 reach (upper bound): all motor-vehicle occupants + motorcyclists", road_user=MV_OCC + ["Motorcyclist"])
define("M3c", "  car occupants", road_user=CARS)
define("M3m", "  motorcyclists", road_user="Motorcyclist")
define("M3o", "  pick-up/van, heavy transport and bus occupants", road_user=[r for r in MV_OCC if r not in CARS])
define("M4", "M4 pedal cyclists hit by car/pick-up/van or heavy vehicle/bus, all ages", road_user="Pedal cyclist", cp=[CP_CAR, CP_HEAVY])
define("M4_65", "  aged 65+", road_user="Pedal cyclist", cp=[CP_CAR, CP_HEAVY], age=OLD)
for r in ["Major Cities", "Regional", "Remote"]:
    define(f"M4_{r}", f"  {r} residents", road_user="Pedal cyclist", cp=[CP_CAR, CP_HEAVY], rem=r)
define("M5", "M5 pedal cyclists, path-hazard counterparties (non-collision, fixed object, other cycle, pedestrian/animal), all ages",
       road_user="Pedal cyclist", cp=CP_PATH)
define("M5_65", "  aged 65+", road_user="Pedal cyclist", cp=CP_PATH, age=OLD)
define("M5ref", "  reference: all pedal cyclists, all counterparties", road_user="Pedal cyclist")
define("M5oth", "  context: pedal cyclists, counterparty other and unspecified (not in M5)", road_user="Pedal cyclist", cp="Other and unspecified transport accidents")
define("M6a", "M6a pedestrians hit by car/pick-up/van (pedestrian AEB)", road_user="Pedestrian", cp=CP_CAR)
define("M6b", "M6b car occupants in collision with car/pick-up/van (car-to-car AEB)", road_user=CARS, cp=CP_CAR)
define("M7_65", "M7a pedestrians 65-74 + 75+, any motor-vehicle counterparty", road_user="Pedestrian", cp=CP_MV, age=OLD)
define("M7_6574", "  aged 65-74", road_user="Pedestrian", cp=CP_MV, age="65-74")
define("M7_75", "  aged 75+", road_user="Pedestrian", cp=CP_MV, age="75+")
define("M7_mv", "  reference: pedestrians of all ages, any motor-vehicle counterparty", road_user="Pedestrian", cp=CP_MV)
define("M9_all", "M9 all traffic admissions and in-hospital deaths")
for r in ["Major Cities", "Regional", "Remote", "Missing"]:
    define(f"M9_{r}", f"  {r} residents", rem=r)
define("M10", "M10 pedal cyclists 65+, non-collision (falls)", road_user="Pedal cyclist", cp="Non-collision transport accident", age=OLD)
define("M10_6574", "  aged 65-74", road_user="Pedal cyclist", cp="Non-collision transport accident", age="65-74")
define("M10_75", "  aged 75+", road_user="Pedal cyclist", cp="Non-collision transport accident", age="75+")
define("M11", "M11 car passengers aged 0-7 (national)", road_user="Car passenger", age="0-7")
define("M11ctx", "  context: all car occupants aged 0-7", road_user=CARS, age="0-7")
MASK = {k: mask(v[1]) for k, v in SPEC.items()}


# ------------------------------------------------------------------ 2. profile of a group
def prof(m):
    d = b[m]
    g = d.groupby("year")[["hosp", "cases", "bed_days", "bed_surv", "died"]].sum().reindex(YEARS, fill_value=0)
    t = g.loc[TY]
    adm, bed, bsv, died = t.hosp.mean(), t.bed_days.mean(), t.bed_surv.mean(), t.died.mean()
    dsum, csum = t.died.sum(), t.cases.sum()
    lo, hi = wilson(dsum, csum)
    a13, a21m = g.loc[P1].hosp.mean(), g.loc[P2].hosp.mean()
    return dict(adm=adm, bed=bed, bed_surv=bsv, died=died, stay=bsv / adm if adm else np.nan,
                rate=dsum / csum * 1000 if csum else np.nan, rate_lo=lo * 1000, rate_hi=hi * 1000,
                adm21=g.loc[2021].hosp, adm1113=a13, adm1921=a21m, chg=pct(a21m, a13),
                yearly=g.hosp, bed_y=g.bed_days, bsv_y=g.bed_surv, died_y=g.died, cases_y=g.cases)


P = {k: prof(m) for k, m in MASK.items()}
TOT = P["ALL"]


def missing_dropped(name):
    """typical-year admissions dropped because age or remoteness is Missing, for groups defined on those fields"""
    f = SPEC[name][1]
    out = {}
    for dim, col in (("rem", "remoteness"), ("age", "age_group")):
        if dim in f:
            m = mask(f, skip=(dim,)) & (b[col] == "Missing")
            out[dim] = b[m & b.year.isin(TY)].hosp.sum() / 3
    return out


def fmt_row(label, p, name=None):
    flag_a = "†" if p["adm"] < 30 else ""
    flag_d = "‡" if p["died"] < 10 else ""
    return {"Group": label, "Admissions a year": f0(p["adm"]) + flag_a, "% of national": f1(p["adm"] / TOT["adm"] * 100),
            "Bed days a year (all)": f0(p["bed"]), "Survivors' bed days": f0(p["bed_surv"]),
            "Survivors' stay (days)": f1(p["stay"]),
            "In-hospital deaths a year": f1(p["died"]) + flag_d,
            "Deaths per 1,000 admitted (95% CI)": f"{p['rate']:.1f} ({p['rate_lo']:.1f}–{p['rate_hi']:.1f})" if p["adm"] else "–",
            "2021 admissions": f0(p["adm21"]), "Change 2011–13 to 2019–21 (%)": f1(p["chg"])}


def num_row(name, p):
    d = missing_dropped(name)
    return dict(group=name, label=SPEC[name][0].strip(), adm_2017_19=p["adm"], pct_national_adm=p["adm"] / TOT["adm"] * 100,
                bed_days_all=p["bed"], bed_days_survivors=p["bed_surv"], survivors_stay_days=p["stay"], deaths_per_year=p["died"],
                deaths_per_1000=p["rate"], deaths_per_1000_lo=p["rate_lo"], deaths_per_1000_hi=p["rate_hi"],
                adm_2021=p["adm21"], adm_2011_13=p["adm1113"], adm_2019_21=p["adm1921"], chg_pct=p["chg"],
                flag_adm_lt30=p["adm"] < 30, flag_deaths_lt10=p["died"] < 10,
                missing_rem_dropped=d.get("rem", np.nan), missing_age_dropped=d.get("age", np.nan))


def table(key, title, names, csv, note=""):
    rows = [fmt_row(SPEC[n][0], P[n]) for n in names]
    num = pd.DataFrame([num_row(n, P[n]) for n in names])
    emit(key, title, pd.DataFrame(rows), note=note, csv=csv, numeric=num)
    return num


# ================================================================== 3. overall burden
n_miss_rows = {c: int((b[c] == "Missing").sum()) for c in ("remoteness", "age_group")}
miss_adm_ty = {c: b[(b[c] == "Missing") & b.year.isin(TY)].hosp.sum() / 3 for c in ("remoteness", "age_group")}
miss_adm_all = {c: b[b[c] == "Missing"].hosp.sum() for c in ("remoteness", "age_group")}
mt = pd.DataFrame([dict(field=c, rows_missing=n_miss_rows[c], rows_total=len(b), admissions_missing_all_years=miss_adm_all[c],
                        admissions_a_year_2017_19=miss_adm_ty[c], pct_of_typical_year=miss_adm_ty[c] / TOT["adm"] * 100) for c in n_miss_rows])
emit("missing", "0. Rows with Missing age or remoteness (Traffic, 2011-21)", mt, dp=1, csv="sol_missing.csv")

overall_names = ["ALL"]
for ru, lab in [(["Car driver"], "Car drivers"), (["Car passenger"], "Car passengers"), (["Car unknown position"], "Car unknown position"),
                (["Motorcyclist"], "Motorcyclists"), (["Pedal cyclist"], "Pedal cyclists"), (["Pedestrian"], "Pedestrians"),
                (["Pick-up truck or van occupant"], "Pick-up truck or van occupants"), (HEAVY, "Heavy transport occupants"),
                (["Bus occupant"], "Bus occupants"), (["Other or unknown"], "Other or unknown")]:
    nm = "RU_" + lab
    define(nm, lab, road_user=ru)
    MASK[nm] = mask(SPEC[nm][1]); P[nm] = prof(MASK[nm]); overall_names.append(nm)
ov = table("overall", "1. Overall burden, typical year (average of 2017-19), by road user", overall_names, "sol_overall.csv")
cp_names = []
for cpv in sorted(b.counterparty.unique()):
    nm = "CP_" + cpv
    define(nm, cpv, cp=cpv)
    MASK[nm] = mask(SPEC[nm][1]); P[nm] = prof(MASK[nm]); cp_names.append(nm)
table("overall_cp", "1b. Overall burden by counterparty", cp_names, "sol_overall_counterparty.csv")
ann = pd.DataFrame({"year": YEARS, "admissions": [int(hy[y]) for y in YEARS],
                    "bed_days_all": [int(b[b.year == y].bed_days.sum()) for y in YEARS],
                    "in_hospital_deaths": [int(b[b.year == y].died.sum()) for y in YEARS]})
emit("annual", "1c. National traffic admissions, bed days and in-hospital deaths by year (deaths incomplete 2020-21; bed days comparable 2016-21 only)",
     ann.astype(object).assign(year=ann.year.astype(str)), csv="sol_annual.csv", numeric=ann)

# ================================================================== 4. burden per measure
sizing = {
    "M1": ["M1a", "M1a_Pedestrian", "M1a_Pedal cyclist", "M1a_Motorcyclist", "M1b"],
    "M2": ["M2", "M2_sv", "M2_coll", "M2_oth", "M2c", "M2c_sv", "M2c_coll", "M2m", "M2m_sv", "M2m_coll"],
    "M3": ["M3", "M3c", "M3m", "M3o"],
    "M4": ["M4", "M4_65", "M4_Major Cities", "M4_Regional", "M4_Remote"],
    "M5": ["M5", "M5_65", "M5ref", "M5oth"],
    "M6": ["M6a", "M6b"],
    "M7": ["M7_65", "M7_6574", "M7_75", "M7_mv", "M1b"],
    "M10": ["M10", "M10_6574", "M10_75"],
    "M11": ["M11", "M11ctx"],
}
mnum = {}
for mk_, names in sizing.items():
    mnum[mk_] = table(f"burden_{mk_}", f"2.{mk_} Burden, typical year 2017-19: {mk_}", names, f"sol_burden_{mk_}.csv")
allburden = pd.concat([mnum[k].assign(measure=k) for k in mnum])
allburden.to_csv(os.path.join(OUT, "sol_burden_all_measures.csv"), index=False)

# M9: remoteness, deaths
m9 = table("burden_M9", "2.M9 Burden by remoteness of residence, typical year 2017-19",
           ["M9_all", "M9_Major Cities", "M9_Regional", "M9_Remote", "M9_Missing"], "sol_burden_M9.csv")
m9["share_bed_days_pct"] = m9.bed_days_all / m9.bed_days_all.iloc[0] * 100
m9["share_deaths_pct"] = m9.deaths_per_year / m9.deaths_per_year.iloc[0] * 100
m9["share_adm_pct"] = m9.adm_2017_19 / m9.adm_2017_19.iloc[0] * 100
m9.to_csv(os.path.join(OUT, "sol_burden_M9.csv"), index=False)
emit("m9shares", "2.M9b Shares of national admissions, bed days and deaths by remoteness (2017-19)",
     m9[["label", "share_adm_pct", "share_bed_days_pct", "share_deaths_pct"]].rename(columns={
         "label": "Residence", "share_adm_pct": "% of admissions", "share_bed_days_pct": "% of bed days", "share_deaths_pct": "% of deaths"}))
pm, pr = P["M9_Major Cities"], P["M9_Remote"]
dt = lambda p: (p["died"] * 3, p["died"] * 3 / (p["rate"] / 1000) if p["rate"] else np.nan)
dM, nM = b[MASK["M9_Major Cities"] & b.year.isin(TY)].died.sum(), b[MASK["M9_Major Cities"] & b.year.isin(TY)].cases.sum()
dR, nR = b[MASK["M9_Remote"] & b.year.isin(TY)].died.sum(), b[MASK["M9_Remote"] & b.year.isin(TY)].cases.sum()
rr, rrlo, rrhi = rr_ci(dR, nR, dM, nM)
N.update(rr_remote=rr, rr_remote_lo=rrlo, rr_remote_hi=rrhi)
# deaths by road user (M9: all in-hospital deaths)
dd = []
for nm in overall_names[1:]:
    dd.append(dict(road_user=SPEC[nm][0], deaths_a_year=P[nm]["died"], pct_of_deaths=P[nm]["died"] / TOT["died"] * 100))
ddf = pd.DataFrame(dd)
emit("m9deaths", "2.M9c In-hospital deaths a year by road user (2017-19)", ddf.rename(columns={"road_user": "Road user", "deaths_a_year": "Deaths a year", "pct_of_deaths": "% of deaths"}), csv="sol_m9_deaths_by_road_user.csv", numeric=ddf)

# ------------------------------------------------------------------ First Nations (M8, M11)
fn = pd.read_excel(FNX, sheet_name="raw", header=None, skiprows=2, na_values=["n.p."])


def block(start):
    d = fn.iloc[:, start:start + 7].copy()
    d.columns = ["year", "half", "cause", "status", "category", "hosp", "bed"]
    d = d.dropna(subset=["year"])
    d["year"] = d["year"].astype(int)
    for c in ["hosp", "bed"]:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    return d.reset_index(drop=True)


FNB = {"age": block(0), "road_user": block(8), "cp": block(32)}
FN = "First Nations people"
t1 = pd.read_excel(FNX, sheet_name="T1", header=None, skiprows=3, nrows=11, usecols=[0, 1, 2, 3])
t1.columns = ["year", "fn", "ni", "total"]
t1 = t1.astype(int).set_index("year")
ann_fn = FNB["cp"][FNB["cp"].status == FN].groupby("year").hosp.sum()
assert all(int(ann_fn[y]) == int(t1.fn[y]) for y in YEARS), "FN counterparty block != T1"
assert all(int(t1.total[y]) == int(hy[y]) for y in YEARS)


def fnprof(block_name, cats):
    d = FNB[block_name]
    d = d[(d.status == FN) & d.category.isin(cats)]
    g_h = d.groupby("year").hosp.sum(min_count=1).reindex(YEARS)
    g_b = d.groupby("year").bed.sum(min_count=1).reindex(YEARS)
    np_ty = int(d[d.year.isin(TY)].hosp.isna().sum()); np_21 = int(d[d.year == 2021].hosp.isna().sum())
    np_p = int(d[d.year.isin(P1 + P2)].hosp.isna().sum())
    adm = g_h.loc[TY].mean()
    return dict(adm=adm, bed_surv=g_b.loc[TY].mean(), stay=g_b.loc[TY].mean() / adm, adm21=g_h.loc[2021],
                a1113=g_h.loc[P1].mean(), a1921=g_h.loc[P2].mean(), chg=pct(g_h.loc[P2].mean(), g_h.loc[P1].mean()),
                np_ty=np_ty, np_21=np_21, np_p=np_p, cells_ty=int(len(d[d.year.isin(TY)])), yearly=g_h)


def natsum(**f):
    m = mask(f)
    return b[m & b.year.isin(TY)].hosp.sum() / 3


FNG = {
    "M8a": ("M8a First Nations car occupants (road-user block: car driver, passenger or unknown position)", "road_user",
            ["Car driver, passenger or unknown position"], natsum(road_user=CARS)),
    "M8b": ("M8b First Nations ages 17-64 (age block: 17-25 + 26-39 + 40-64)", "age", ["17-25", "26-39", "40-64"],
            natsum(age=["17-25", "26-39", "40-64"])),
    "M11fn": ("M11b First Nations ages 0-7 (age block)", "age", ["0-7"], natsum(age="0-7")),
    "FNall": ("Context: all First Nations traffic admissions", "cp", sorted(FNB["cp"].category.unique()), hy.loc[TY].mean()),
}
FNP = {k: fnprof(v[1], v[2]) for k, v in FNG.items()}
rows, num = [], []
for k, (lab, _, _, nat) in FNG.items():
    p = FNP[k]
    flag = "†" if p["adm"] < 30 else ""
    rows.append({"Group": lab, "Admissions a year": f0(p["adm"]) + flag, "National same group (admissions a year)": f0(nat),
                 "First Nations share of national (%)": f1(p["adm"] / nat * 100), "Survivors' bed days a year": f0(p["bed_surv"]),
                 "Survivors' stay (days)": f1(p["stay"]), "2021 admissions": f0(p["adm21"]), "Change 2011–13 to 2019–21 (%)": f1(p["chg"]),
                 "n.p. cells in 2017-19 (of)": f"{p['np_ty']} of {p['cells_ty']}"})
    num.append(dict(group=k, label=lab, adm_2017_19=p["adm"], national_adm_2017_19=nat, fn_share_pct=p["adm"] / nat * 100,
                    bed_days_survivors=p["bed_surv"], stay=p["stay"], adm_2021=p["adm21"], chg_pct=p["chg"],
                    np_cells_2017_19=p["np_ty"], cells_2017_19=p["cells_ty"], np_cells_2021=p["np_21"], np_cells_2011_13_2019_21=p["np_p"]))
emit("burden_M8", "2.M8 First Nations burden, typical year 2017-19 (blocks cannot be crossed; no death counts in this workbook)",
     pd.DataFrame(rows), csv="sol_burden_M8_M11fn.csv", numeric=pd.DataFrame(num),
     note="First Nations status is 'not stated' for some records, so First Nations counts are lower bounds. Suppressed (n.p.) cells are skipped, not set to zero.")


# ================================================================== 5. illustrative scenarios
REACH = [0.10, 0.25, 0.50]
SCEN = [
    dict(id="M1a", measure="M1", group="M1a", target="M1a urban road users hit by car or heavy vehicle (Major Cities residents)",
         lo=0.097, hi=0.14, d=0.17,
         src="low: casualty crashes -9.7%, Victorian new 40 km/h limits [21]; high: casualty crashes -14%, Melbourne strip shopping at 40 km/h [22]; deaths: fatal and serious crashes -17% [22]"),
    dict(id="M1b", measure="M1", group="M1b", target="M1b all pedestrians (national)",
         lo=0.097, hi=0.238, d=0.17,
         src="low: casualty crashes -9.7% [21]; high: pedestrian crashes -23.8%, Victorian 40 km/h limits [21]; deaths: fatal and serious -17% [22]"),
    dict(id="M2sv", measure="M2", group="M2_sv", target="M2 single-vehicle crashes, car occupants + motorcyclists, Regional + Remote",
         lo=0.255, hi=0.355, d=0.255,
         src="low: fatal and serious run-off-road crashes -25.5%; high: all run-off-road crashes -35.5%; WA statewide programme, preliminary [63]; deaths: fatal and serious -25.5% [63]"),
    dict(id="M2coll", measure="M2", group="M2_coll", target="M2 collisions with another motor vehicle, car occupants + motorcyclists, Regional + Remote",
         lo=0.40, hi=0.40, d=0.65,
         src="roundabout conversion: injury crashes about -40% (low = high), fatal crashes about -65%; 44 studies, international (Elvik) [29]; applies only to crashes at converted junctions"),
    dict(id="M6a", measure="M6", group="M6a", target="M6a pedestrians hit by car/pick-up/van",
         lo=0.29, hi=0.30, d=None,
         src="pedestrian AEB linked to 29-30% fewer injury crashes, US police data [27] (not Australian; no effect in unlit dark, at 80 km/h or more, or when turning); reach = share of the cars involved that are fitted"),
    dict(id="M7a", measure="M7", group="M7_65", target="M7a pedestrians 65+ hit by a motor vehicle",
         lo=0.15, hi=0.45, d=None,
         src="Austroads crash reduction factors [25]: low = refuge with parking 15%; high = signals 45% (or refuge without parking 45%); not additive; original studies not opened"),
    dict(id="M7b", measure="M7", group="M1b", target="M7b all pedestrians (national; same group as M1b, so not additive with M1)",
         lo=0.15, hi=0.45, d=None, src="as M7a [25]"),
    dict(id="M10", measure="M10", group="M10", target="M10 pedal cyclists 65+, non-collision (HYPOTHETICAL)",
         lo=0.17, hi=0.29, d=None,
         src="exercise programmes cut falls by 23% (rate ratio 0.77, 95% CI 0.71-0.83; 17-29%), 59 studies, community-dwelling older people [39]; effect on cycling falls is unknown, so this is a hypothetical"),
]
srows, lrows = [], []
for sc in SCEN:
    p = P[sc["group"]]
    for r in REACH:
        a_lo, a_hi = p["adm"] * r * sc["lo"], p["adm"] * r * sc["hi"]
        row = dict(scenario=sc["id"], measure=sc["measure"], target=sc["target"], group=sc["group"], typical_adm=p["adm"], typical_bed_days=p["bed"],
                   survivors_stay=p["stay"], typical_deaths=p["died"], reach=r, effect_low=sc["lo"], effect_high=sc["hi"],
                   adm_averted_low=a_lo, adm_averted_high=a_hi, bed_days_averted_low=a_lo * p["stay"], bed_days_averted_high=a_hi * p["stay"],
                   deaths_effect=sc["d"], deaths_averted=(p["died"] * r * sc["d"] if sc["d"] else np.nan),
                   pct_of_national_adm_low=a_lo / TOT["adm"] * 100, pct_of_national_adm_high=a_hi / TOT["adm"] * 100, source=sc["src"])
        srows.append(row)


def rng(lo, hi, fn=f0):
    return fn(lo) if abs(hi - lo) < 1e-9 or fn(lo) == fn(hi) else f"{fn(lo)} to {fn(hi)}"


for row in srows:
    lrows.append({"Scenario": row["scenario"], "Target group": row["target"], "Group admissions a year": f0(row["typical_adm"]),
                  "Reach": f"{row['reach']*100:.0f}%", "Effect": rng(row["effect_low"] * 100, row["effect_high"] * 100, lambda x: f"{x:.1f}%"),
                  "Admissions averted a year": rng(row["adm_averted_low"], row["adm_averted_high"]),
                  "Bed days averted a year": rng(row["bed_days_averted_low"], row["bed_days_averted_high"]),
                  "Deaths averted a year": ("n/a" if pd.isna(row["deaths_averted"]) else f1(row["deaths_averted"])),
                  "% of all national admissions": rng(row["pct_of_national_adm_low"], row["pct_of_national_adm_high"], f1)})
sdf = pd.DataFrame(srows)
emit("scen", "3. Illustrative scenarios: what could be averted in a typical year (2017-19 base)", pd.DataFrame(lrows), csv="sol_scenarios.csv", numeric=sdf)
src_tab = pd.DataFrame([{"Scenario": s["id"], "Effects used and sources": s["src"]} for s in SCEN])
emit("scen_src", "3b. Scenario effects and sources (reference numbers are those in SYNTHESIS.md section 7)", src_tab)

# ================================================================== 6. overlaps
SIZE = {"M1a": "M1a", "M1b": "M1b", "M2": "M2", "M4": "M4", "M5": "M5", "M6a": "M6a", "M6b": "M6b", "M7a": "M7_65", "M10": "M10", "M11": "M11"}
ty = b.year.isin(TY)
w = {c: b[c] * ty / 3 for c in ["hosp", "bed_days", "died"]}   # typical-year weights per row
def tsum(m, col="hosp"):
    return float((w[col] * m).sum())
ids = list(SIZE)
inter = pd.DataFrame({B: [tsum(MASK[SIZE[A]] & MASK[SIZE[B]]) for A in ids] for B in ids}, index=ids)
inter_pct = pd.DataFrame({B: [inter.loc[A, B] / inter.loc[A, A] * 100 for A in ids] for B in ids}, index=ids)
interdf = inter.copy(); interdf.insert(0, "Group (admissions a year)", ids); interdf.to_csv(os.path.join(OUT, "sol_overlap_admissions.csv"), index=False)
show = inter.round(0).astype(int).reset_index().rename(columns={"index": "Row group (diagonal = group size)"})
emit("ov_adm", "4a. Overlap: admissions a year in both the row group and the column group (2017-19)", show, csv=None)
show2 = inter_pct.reset_index().rename(columns={"index": "Row group"})
emit("ov_pct", "4b. Overlap: % of the row group that is also in the column group", show2, dp=0, csv="sol_overlap_pct.csv", numeric=show2)

U = pd.Series(False, index=b.index)
for nm in SIZE.values():
    U |= MASK[nm]
U3 = U | MASK["M3"]
tot_t = {c: tsum(pd.Series(True, index=b.index), c) for c in ["hosp", "bed_days", "died"]}
urows = []
for lab, m in [("Union of sizeable groups (M1, M2, M4, M5, M6, M7, M10, M11)", U), ("Same union plus M3 reach (upper bound: all motor-vehicle occupants and motorcyclists)", U3)]:
    urows.append({"Union": lab, "Admissions a year": f0(tsum(m)), "% of all admissions": f1(tsum(m) / tot_t["hosp"] * 100),
                  "Bed days a year (all)": f0(tsum(m, "bed_days")), "% of all bed days": f1(tsum(m, "bed_days") / tot_t["bed_days"] * 100),
                  "In-hospital deaths a year": f1(tsum(m, "died")), "% of all deaths": f1(tsum(m, "died") / tot_t["died"] * 100)})
    N["u_" + str(len(urows))] = dict(adm=tsum(m), padm=tsum(m) / tot_t["hosp"] * 100, bed=tsum(m, "bed_days"), pbed=tsum(m, "bed_days") / tot_t["bed_days"] * 100,
                                      died=tsum(m, "died"), pdied=tsum(m, "died") / tot_t["died"] * 100)
udf = pd.DataFrame(urows)
emit("union", "4c. Share of all typical-year admissions, bed days and deaths covered by the union of groups", udf, csv="sol_union.csv")
sumsep = sum(inter.loc[a, a] for a in ids)
N["sum_separate"] = sumsep
cnt = sum(MASK[SIZE[a]].astype(int) for a in ids)
mrows = []
for k in range(0, 5):
    m = (cnt == k) if k < 4 else (cnt >= 4)
    mrows.append({"Number of the 10 groups a row falls in": (str(k) if k < 4 else "4 or more"), "Admissions a year": f0(tsum(m)),
                  "% of all admissions": f1(tsum(m) / tot_t["hosp"] * 100), "In-hospital deaths a year": f1(tsum(m, "died"))})
emit("mult", "4d. How many groups each admission falls in (the 10 sizeable groups)", pd.DataFrame(mrows), csv="sol_overlap_multiplicity.csv")
N["sumsep_note"] = f"{sumsep:,.0f}"

# ================================================================== 7. indicators
atsi = pd.read_csv(os.path.join(ROOT, "data/supplementary/raw/ABS_ERP_ATSI_AUS_persons_by_5yr_age_2011-2021.csv"), dtype={"AGE": str})
fnpop = atsi[atsi.AGE == "TOT"].set_index("TIME_PERIOD").OBS_VALUE
fnpop.index = fnpop.index.astype(int)


def i_count(name):
    p = P[name]; return p["adm"], p["adm21"]


def i_rate(name, kind):
    y = P[name]["yearly"]
    return np.mean([y[t] / popy(t, kind) * 1e5 for t in TY]), y[2021] / popy(2021, kind) * 1e5


def i_stay(name):
    p = P[name]; return p["stay"], p["bsv_y"][2021] / p["yearly"][2021]


IND = []


def add(meas, ind, unit, base, v21, lack):
    IND.append(dict(measure=meas, indicator=ind, unit=unit, baseline_2017_19=base, value_2021=v21, data_we_lack=lack))


b_, v_ = i_count("M1a"); add("M1", "Urban pedestrian, cyclist and motorcyclist admissions hit by car or heavy vehicle (Major Cities residents)", "admissions a year", b_, v_, "speed at the crash, street location, walking and riding exposure")
b_, v_ = i_rate("M1b", "all"); add("M1", "Pedestrian admissions (national)", "per 100,000 population", b_, v_, "walking exposure; crash site (residence is not crash site)")
b_, v_ = i_count("M2_sv"); add("M2", "Single-vehicle admissions, car occupants + motorcyclists, Regional + Remote residents", "admissions a year", b_, v_, "crash location and road star rating; traffic volume (residence is not crash site)")
b_, v_ = i_count("M2_coll"); add("M2", "Collisions with another motor vehicle, same group", "admissions a year", b_, v_, "junction type; crash location")
b_, v_ = i_rate("M3", "all"); add("M3", "Car-occupant and motorcyclist admissions (national; reach only, cannot isolate speed)", "per 100,000 population", b_, v_, "speed and compliance data, camera coverage, distance travelled")
b_, v_ = i_rate("M4", "all"); add("M4", "Cyclist admissions hit by car or heavy vehicle (national)", "per 100,000 population", b_, v_, "kilometres cycled, route length and type, crash site")
b_, v_ = i_rate("M4_65", "65+"); add("M4", "Same, cyclists aged 65+", "per 100,000 aged 65+", b_, v_, "kilometres cycled by age")
b_, v_ = i_rate("M5", "all"); add("M5", "Cyclist admissions, path-hazard counterparties (national)", "per 100,000 population", b_, v_, "cycling exposure; hazard type on non-collision falls; e-bike share")
b_, v_ = i_rate("M5_65", "65+"); add("M5", "Same, cyclists aged 65+", "per 100,000 aged 65+", b_, v_, "cycling exposure by age")
b_, v_ = i_rate("M6a", "all"); add("M6", "Pedestrians hit by car/pick-up/van (national)", "per 100,000 population", b_, v_, "share of the fleet with AEB; speed and light at the crash")
b_, v_ = i_rate("M6b", "all"); add("M6", "Car occupants in collision with car/pick-up/van (national)", "per 100,000 population", b_, v_, "share of the fleet with AEB")
b_, v_ = i_rate("M7_65", "65+"); add("M7", "Pedestrians 65+ hit by a motor vehicle", "per 100,000 aged 65+", b_, v_, "walking exposure; crossing type at the crash")
b_ = P["M7_65"]["rate"]; add("M7", "In-hospital deaths per 1,000 admitted, same group", "deaths per 1,000 admitted", b_, np.nan, "deaths for 2020-21 are incomplete")
b_ = FNP["M8a"]["adm"]; v_ = FNP["M8a"]["adm21"]
add("M8", "First Nations car-occupant admissions", "admissions a year", b_, v_, "licence status, vehicle access; Indigenous status in crash data; kilometres driven")
b_ = np.mean([FNP["M8a"]["yearly"][t] / fnpop[t] * 1e5 for t in TY]); v_ = FNP["M8a"]["yearly"][2021] / fnpop[2021] * 1e5
add("M8", "First Nations car-occupant admissions (back-cast ABS population, all ages)", "per 100,000 First Nations people", b_, v_, "licence holding; the First Nations count is a lower bound (status not stated)")
b_ = P["M9_all"]["rate"]; add("M9", "In-hospital deaths per 1,000 admitted (national)", "deaths per 1,000 admitted", b_, np.nan, "30-day linked deaths, disability outcomes, retrieval and transport times")
b_ = P["M9_Remote"]["rate"]; add("M9", "In-hospital deaths per 1,000 admitted, Remote residents", "deaths per 1,000 admitted", b_, np.nan, "time to hospital; crash site; deaths before arrival")
b_, v_ = i_stay("M9_Remote"); add("M9", "Survivors' average stay, Remote residents", "days", b_, v_, "rehabilitation and disability outcomes")
b_, v_ = i_rate("M10", "65+"); add("M10", "Cyclists 65+ admitted after non-collision crashes", "per 100,000 aged 65+", b_, v_, "kilometres cycled by age; e-bike share; falls prevention reach")
b_, v_ = i_rate("M11", "0-7"); add("M11", "Car passengers aged 0-7 admitted", "per 100,000 aged 0-7", b_, v_, "restraint use and fit")
b_ = FNP["M11fn"]["adm"]; v_ = FNP["M11fn"]["adm21"]; add("M11", "First Nations children 0-7 admitted", "admissions a year", b_, v_, "restraint use; First Nations 0-7 population (age bands straddle 5-year groups, so no rate)")
mshare = lambda y: b[(b.year.isin(y if isinstance(y, list) else [y])) & (b.remoteness == "Missing")].hosp.sum() / b[b.year.isin(y if isinstance(y, list) else [y])].hosp.sum() * 100
oshare = lambda y: b[(b.year.isin(y if isinstance(y, list) else [y])) & (b.counterparty == "Other and unspecified transport accidents")].hosp.sum() / b[b.year.isin(y if isinstance(y, list) else [y])].hosp.sum() * 100
add("E1", "Share of admissions with residence 'Missing'", "% of admissions", mshare(TY), mshare(2021), "this is itself the data-quality indicator")
add("E1", "Share of admissions with counterparty 'Other and unspecified'", "% of admissions", oshare(TY), oshare(2021), "linked police-hospital record would replace it")
idf = pd.DataFrame(IND)
idf.to_csv(os.path.join(OUT, "sol_indicators.csv"), index=False)
irows = [{"Measure": r.measure, "Indicator": r.indicator, "Unit": r.unit,
          "Baseline 2017-19": (f"{r.baseline_2017_19:,.1f}" if r.baseline_2017_19 < 1000 else f"{r.baseline_2017_19:,.0f}"),
          "2021": ("not comparable" if pd.isna(r.value_2021) else (f"{r.value_2021:,.1f}" if r.value_2021 < 1000 else f"{r.value_2021:,.0f}")),
          "Data we lack": r.data_we_lack} for r in idf.itertuples()]
emit("ind", "5. Indicator baselines (Q6)", pd.DataFrame(irows), note="Deaths in 2021 are not comparable: the file records in-hospital deaths for 2011-19 only (2020 = 88, 2021 = 0).")

# ------------------------------------------------------------------ 8. one-table summary per measure + Missing rows dropped
SUMM = [("M1", "M1a"), ("M1", "M1b"), ("M2", "M2"), ("M2", "M2_sv"), ("M2", "M2_coll"), ("M3", "M3"), ("M4", "M4"), ("M4", "M4_65"),
        ("M5", "M5"), ("M5", "M5_65"), ("M6", "M6a"), ("M6", "M6b"), ("M7", "M7_65"), ("M7", "M1b"), ("M9", "M9_all"), ("M9", "M9_Remote"),
        ("M10", "M10"), ("M11", "M11")]
LAB = {"M2_sv": "M2 of which single-vehicle (fixed object + non-collision)", "M2_coll": "M2 of which collision with another motor vehicle",
       "M4_65": "M4 of which aged 65+", "M5_65": "M5 of which aged 65+", "M9_Remote": "M9 Remote residents (all traffic admissions)",
       "M1b": "M1b / M7b all pedestrians (national)", "M7_65": "M7a pedestrians aged 65+ hit by a motor vehicle",
       "M9_all": "M9 all traffic admissions (national) and all in-hospital deaths"}
srow, snum = [], []
for m_, nm in SUMM:
    r = fmt_row(LAB.get(nm, SPEC[nm][0].strip()), P[nm]); r = {"Measure": m_, **r}
    srow.append(r)
    snum.append(dict(measure=m_, **num_row(nm, P[nm])))
for m_, k in [("M8", "M8a"), ("M8", "M8b"), ("M11", "M11fn")]:
    p = FNP[k]
    srow.append({"Measure": m_, "Group": FNG[k][0], "Admissions a year": f0(p["adm"]), "% of national": f1(p["adm"] / TOT["adm"] * 100),
                 "Bed days a year (all)": "–", "Survivors' bed days": f0(p["bed_surv"]), "Survivors' stay (days)": f1(p["stay"]),
                 "In-hospital deaths a year": "not in file", "Deaths per 1,000 admitted (95% CI)": "not in file",
                 "2021 admissions": f0(p["adm21"]), "Change 2011–13 to 2019–21 (%)": f1(p["chg"])})
    snum.append(dict(measure=m_, group=k, label=FNG[k][0], adm_2017_19=p["adm"], survivors_stay_days=p["stay"], bed_days_survivors=p["bed_surv"],
                     adm_2021=p["adm21"], chg_pct=p["chg"]))
emit("summary", "2. Burden per measure at a glance (typical year 2017-19)", pd.DataFrame(srow), csv="sol_burden_summary.csv", numeric=pd.DataFrame(snum),
     note="† fewer than 30 admissions a year; ‡ fewer than 10 deaths a year. M3 is an upper-bound reach, not a burden that can be averted. M1b is also M7b.")
miss_rows = []
for nm in ["M1a", "M2", "M4", "M4_Major Cities", "M4_Regional", "M4_Remote", "M4_65", "M5_65", "M7_65", "M10", "M11", "M9_Major Cities", "M9_Regional", "M9_Remote"]:
    d = missing_dropped(nm)
    miss_rows.append({"Group": LAB.get(nm, ("M4 " if nm.startswith("M4_") else "M9 " if nm.startswith("M9_") else "") + SPEC[nm][0].strip()), "Admissions a year dropped (residence Missing)": f1(d["rem"]) if "rem" in d else "n/a (not filtered on residence)",
                      "Admissions a year dropped (age Missing)": f1(d["age"]) if "age" in d else "n/a (not filtered on age)"})
emit("missdrop", "2b. Typical-year admissions dropped from a group because residence or age is Missing", pd.DataFrame(miss_rows), csv="sol_missing_dropped.csv")

# ------------------------------------------------------------------ write markdown of every table
with open(os.path.join(OUT, "sol_tables.md"), "w") as fh:
    fh.write("# T1 tables (generated by solutions_sizing.py)\n\n")
    for t, body in TABLES:
        fh.write("### " + t + "\n\n" + body + "\n")
print("\nDONE tables:", len(TABLES))


# ================================================================== 9. the report (T1_burden.md); numbers come from the results above
def a(n): return f0(P[n]["adm"])
def pc(n): return f1(P[n]["adm"] / TOT["adm"] * 100)
def bd(n): return f0(P[n]["bed"])
def st(n): return f1(P[n]["stay"])
def dh(n): return f1(P[n]["died"])
def rt(n): return f"{P[n]['rate']:.1f} (95% interval {P[n]['rate_lo']:.1f} to {P[n]['rate_hi']:.1f})"
def rt1(n): return f"{P[n]['rate']:.1f}"
def c21(n): return f0(P[n]["adm21"])
def ch(n): return f"{P[n]['chg']:+.1f}%"
def sh(n, d): return f1(P[n]["adm"] / P[d]["adm"] * 100)
def ur(nm): return f"{P[nm]['adm']:,.0f}"
def sc(i, r, col):
    return sdf[(sdf.scenario == i) & (np.isclose(sdf.reach, r))].iloc[0][col]
def scr(i, r, col, fn=f0):
    lo, hi = sc(i, r, col + "_low"), sc(i, r, col + "_high")
    return rng(lo, hi, fn)
u1, u2 = N["u_1"], N["u_2"]
mc = {k: P["M9_" + k] for k in ["Major Cities", "Regional", "Remote", "Missing"]}
fnn = FNP
yrs_total = f"{TOT['adm']:,.0f}"

R = []
R.append(f"""# T1. How much injury does each measure target? Burden, scenarios and indicators

*Project: Beyond the Road Toll (COS30045 A3). Subtask T1 of `SOLUTIONS_PLAN.md`. Generated by `solutions_sizing.py`; every number below is written by that script from the BITRE hospital data, so the text cannot drift from the tables. Tables are also in `out/sol_tables.md`; one CSV per table is in `out/`.*

## 1. Method and definitions

**Data.** BITRE hospitalised road-crash injuries, national file (`hospitalisation_injury_publication_sep2023.xlsx`, sheet `raw`), cause of injury = Traffic, calendar years 2011 to 2021. First Nations counts come from `First-Nations-hospitalised-injuries-2023.xlsx`. Population is the ABS estimated resident population (June quarter) for national rates, and the ABS First Nations estimates for one First Nations rate. Sanity check passed: national admissions were 34,033 in 2011 and 39,505 in 2021.

**Counting rules.**
- *Admissions* = hospitalisations (cases minus in-hospital deaths). *In-hospital deaths* = deaths in hospital within 30 days of the crash (the file's `Died_cases`).
- *Typical year* = the average of 2017, 2018 and 2019. Those years are before COVID, in-hospital deaths are complete, and bed days are comparable (they are only comparable from 2016). The national typical year is {yrs_total} admissions, {bd('ALL')} bed days and {dh('ALL')} in-hospital deaths.
- *Bed days* are shown for all patients and for survivors. *Survivors' stay* = survivors' bed days divided by admissions.
- *Deaths per 1,000 admitted* = in-hospital deaths divided by all cases (admitted plus died), times 1,000, with a Wilson 95% interval on the three-year totals.
- *2021* is shown as a count. The *change* is the yearly average of 2011 to 2013 against the yearly average of 2019 to 2021.
- *Flags.* † = fewer than 30 admissions a year in the cell. ‡ = fewer than 10 deaths a year.
- *Missing values.* {n_miss_rows['remoteness']:,} of {len(b):,} rows ({miss_adm_all['remoteness']:,.0f} admissions over 2011 to 2021; {miss_adm_ty['remoteness']:,.0f} a year, {miss_adm_ty['remoteness']/TOT['adm']*100:.1f}% of the typical year) have residence 'Missing'. {n_miss_rows['age_group']} row has age 'Missing' (with {miss_adm_all['age_group']:,.0f} admission, not in the typical year). Rows are dropped from any group that is defined on that field; table 2b gives the amount dropped per group. Residence is the patient's home, not the crash site, and no all-person population by remoteness exists, so there are no remoteness rates.

**Target groups (every definition used).**

| Measure | Target group as sized | Definition notes |
|---|---|---|
| M1 | M1a: pedestrians, pedal cyclists and motorcyclists, counterparty car/pick-up/van or heavy transport/bus, residence Major Cities. M1b: all pedestrians, national. | As briefed. |
| M2 | Car occupants and motorcyclists, residence Regional or Remote. Single-vehicle = fixed or stationary object + non-collision. Collision = 2- or 3-wheeled motor vehicle, car/pick-up/van, or heavy transport/bus. | Car occupants = car driver + car passenger + car unknown position (as in `data_checks.py`). Pick-up/van and heavy-vehicle occupants are separate road users and are not in M2. Train and other counterparties are shown as a residual so the three parts add to the total. |
| M3 | Upper-bound reach: all car, pick-up/van, heavy transport and bus occupants, plus motorcyclists, national. | Speed is not recorded, so this is reach only, not an addressable burden. |
| M4 | Pedal cyclists, counterparty car/pick-up/van or heavy transport/bus; all ages, 65+, and by residence. | As briefed. |
| M5 | Pedal cyclists with counterparty non-collision, fixed or stationary object, pedal cycle, or pedestrian/animal; all ages and 65+. | Cyclists with counterparty 'other and unspecified' (shown as context: {a('M5oth')} a year) are not in M5, so M5 is probably a low estimate. |
| M6 | M6a: pedestrians hit by car/pick-up/van. M6b: car occupants in collision with car/pick-up/van. | Counterparty 'car, pick-up truck or van' covers all three vehicle types. |
| M7 | M7a: pedestrians 65-74 and 75+ with a motor-vehicle counterparty (2- or 3-wheeler, car/pick-up/van, heavy/bus). M7b: all pedestrians (same group as M1b). | 'Other and unspecified' and train counterparties are left out of M7a. |
| M8 | First Nations car occupants (road-user block) and First Nations ages 17-64 (age block). | The workbook's blocks cannot be crossed, so they are reported separately. It has no death counts. Its car-occupant category is 'car driver, passenger or unknown position'. |
| M9 | All in-hospital deaths; bed days by residence; Remote residents. | Deaths in 2020 and 2021 are incomplete, so only 2017-19 is used. |
| M10 | Pedal cyclists aged 65-74 and 75+, counterparty non-collision. | As briefed. |
| M11 | Car passengers aged 0-7, national; First Nations ages 0-7. | The First Nations group is the age block (all road users). |
| E1 | Not sizeable. It contributes indicators only. | |

**Scenario rule.** Admissions averted a year = typical-year admissions in the group x reach x effect. Reach is 10%, 25% or 50% of the group. The effects are the low and high values quoted in `SYNTHESIS.md` section 3. Bed days averted = admissions averted x the group's survivors' stay. Deaths averted = the group's typical-year deaths x reach x the effect on fatal or serious crashes (only where one is quoted). Section 4 lists the assumptions.

## 2. Overall burden (typical year, 2017 to 2019)

In a typical year, {yrs_total} people were admitted to hospital after a traffic crash. They used {bd('ALL')} bed days, and {dh('ALL')} died in hospital (deaths per 1,000 admitted: {rt('ALL')}). In 2021 there were {c21('ALL')} admissions. The yearly average rose {P['ALL']['chg']:.1f}% from 2011-13 to 2019-21.

{MDT['overall']}
Notes:
- Car occupants (drivers, passengers and unknown position) were {pc('M3c')}% of admissions. Motorcyclists were {pc('RU_Motorcyclists')}%, pedal cyclists {pc('RU_Pedal cyclists')}% and pedestrians {pc('RU_Pedestrians')}%.
- Pedestrians were only {pc('RU_Pedestrians')}% of admissions but {ddf.loc[ddf.road_user=='Pedestrians','pct_of_deaths'].iloc[0]:.1f}% of in-hospital deaths. Their stay was {st('RU_Pedestrians')} days against {st('ALL')} for all patients.
- Pedal cyclists grew fastest: {ch('RU_Pedal cyclists')} from 2011-13 to 2019-21. Pedestrians changed {ch('RU_Pedestrians')}.
- By counterparty, car, pick-up truck or van was the other party in {pc('CP_Car, pick-up truck or van')}% of admissions, non-collision accidents {pc('CP_Non-collision transport accident')}%, and fixed or stationary objects {pc('CP_Fixed or stationary object')}%. Heavy vehicles and buses were few ({pc('CP_Heavy transport vehicle or bus')}%) but deadly: {rt1('CP_Heavy transport vehicle or bus')} deaths per 1,000 admitted.
- Cyclists whose counterparty is 'other and unspecified' were {a('M5oth')} admissions a year, a gap in the coding that matters for M5.

## 3. Burden per measure

All figures are typical-year (2017-19) averages unless stated. The table below gives headline groups per measure; full tables for every group are in the appendix (tables 1b, 1c, 2.M1 to 2.M11 and 2b).

{MDT['summary']}
**Plain-English notes**

**M1 Lower speeds and calming.** In Major Cities, {a('M1a')} pedestrians, cyclists and motorcyclists a year were admitted after being hit by a car or heavy vehicle ({pc('M1a')}% of all admissions), using {bd('M1a')} bed days. Pedestrians in this group were {a('M1a_Pedestrian')} a year but stayed {st('M1a_Pedestrian')} days and had {rt1('M1a_Pedestrian')} deaths per 1,000 admitted. Motorcyclists ({a('M1a_Motorcyclist')}) and cyclists ({a('M1a_Pedal cyclist')}) have shorter stays ({st('M1a_Motorcyclist')} and {st('M1a_Pedal cyclist')} days) and far lower death rates ({rt1('M1a_Motorcyclist')} and {rt1('M1a_Pedal cyclist')} per 1,000 admitted). All pedestrians nationally were {a('M1b')} admissions, {bd('M1b')} bed days and {dh('M1b')} deaths a year ({ddf.loc[ddf.road_user=='Pedestrians','pct_of_deaths'].iloc[0]:.1f}% of all in-hospital deaths). Pedestrian admissions changed {ch('M1b')} from 2011-13 to 2019-21; the urban group changed {ch('M1a')}. {f0(missing_dropped('M1a')['rem'])} admissions a year with residence 'Missing' are left out of the urban group.

**M2 Safe System road upgrades.** Car occupants and motorcyclists living in Regional or Remote areas were {a('M2')} admissions a year ({pc('M2')}% of all), {bd('M2')} bed days and {dh('M2')} deaths. {a('M2_sv')} ({sh('M2_sv','M2')}% of the group) were single-vehicle crashes and {a('M2_coll')} ({sh('M2_coll','M2')}%) were collisions with another motor vehicle; the other {a('M2_oth')} had other counterparties. Collisions were deadlier: {rt1('M2_coll')} deaths per 1,000 admitted against {rt1('M2_sv')} for single-vehicle crashes. Car occupants make up {sh('M2c','M2')}% of the group and motorcyclists {sh('M2m','M2')}%. Many of these people may have crashed in a city, because residence is not the crash site, so the true rural-road burden is smaller than shown. {f0(missing_dropped('M2')['rem'])} admissions a year with residence 'Missing' are left out of M2.

**M3 Cameras.** Speed is not recorded in this data, so the burden camera enforcement targets cannot be sized. The upper-bound reach (everyone in a motor vehicle, plus motorcyclists) is {a('M3')} admissions a year ({pc('M3')}% of all) and {dh('M3')} deaths ({f1(P['M3']['died']/TOT['died']*100)}% of all). No scenario is given.

**M4 Separated cycle routes.** Cyclists hit by a car or heavy vehicle were {a('M4')} admissions a year ({pc('M4')}% of all), with {dh('M4')} deaths. Those aged 65+ were {a('M4_65')} a year, but they stayed {st('M4_65')} days (all ages: {st('M4')}) and rose {ch('M4_65')} from 2011-13 to 2019-21. By residence: Major Cities {a('M4_Major Cities')}, Regional {a('M4_Regional')}, Remote {a('M4_Remote')}† (fewer than 30 a year, so treat it as unreliable). Most of these admissions ({sh('M4_Major Cities','M4')}%) are Major Cities residents. No scenario is given: the only effect in the evidence is a per-route-segment odds ratio from Toronto and Vancouver (0.11), which cannot be turned into a share of all crashes, and the Cochrane review found no robust effect.

**M5 Path hazards.** Cyclists with a non-collision, fixed-object, cycle or pedestrian/animal counterparty were {a('M5')} admissions a year ({sh('M5','M5ref')}% of all {a('M5ref')} cyclist admissions), with a short stay ({st('M5')} days) and few deaths ({dh('M5')}‡ a year). Those aged 65+ were {a('M5_65')} a year (stay {st('M5_65')} days) and grew {ch('M5_65')}. No scenario: no study has measured the effect of hazard audits (grade D).

**M6 Vehicle safety.** Pedestrians hit by a car, pick-up truck or van were {a('M6a')} admissions a year, {bd('M6a')} bed days and {dh('M6a')} deaths ({rt1('M6a')} per 1,000 admitted). Car occupants in collisions with another car, pick-up or van were {a('M6b')} admissions a year ({pc('M6b')}% of all), {bd('M6b')} bed days and {dh('M6b')} deaths. The pedestrian group is the more severe; the car-to-car group is larger but milder (stay {st('M6b')} days).

**M7 Safer crossings.** Pedestrians aged 65-74 and 75+ hit by a motor vehicle were {a('M7_65')} admissions a year ({a('M7_6574')} aged 65-74, {a('M7_75')} aged 75+). They are {sh('M7_65','M1b')}% of pedestrian admissions but {f1(P['M7_65']['died']/P['M1b']['died']*100)}% of pedestrian deaths: {dh('M7_65')} deaths a year, {rt1('M7_65')} per 1,000 admitted, and a stay of {st('M7_65')} days. Those aged 75+ had {rt1('M7_75')} deaths per 1,000 admitted ({dh('M7_75')} deaths a year). All pedestrians are the M1b group above.

**M8 First Nations licensing.** First Nations car occupants were {f0(fnn['M8a']['adm'])} admissions a year ({fnn['M8a']['adm']/natsum(road_user=CARS)*100:.1f}% of the national car-occupant group), with a stay of {f1(fnn['M8a']['stay'])} days; {f0(fnn['M8a']['adm21'])} in 2021, {fnn['M8a']['chg']:+.1f}% since 2011-13. First Nations people aged 17-64 were {f0(fnn['M8b']['adm'])} admissions a year ({fnn['M8b']['chg']:+.1f}%). These two blocks overlap and cannot be added. The workbook has no death counts and no licence status, so no scenario is possible: the studies measure licences gained, not injuries. First Nations counts are lower bounds because status is sometimes 'not stated'. Suppressed (n.p.) cells in the 2017-19 rows used: {fnn['M8a']['np_ty']} of {fnn['M8a']['cells_ty']} for car occupants, {fnn['M8b']['np_ty']} of {fnn['M8b']['cells_ty']} for ages 17-64.

**M9 Post-crash care.** All {dh('ALL')} in-hospital deaths a year are the target. Pedestrians ({ddf.loc[ddf.road_user=='Pedestrians','pct_of_deaths'].iloc[0]:.1f}%) and car drivers ({ddf.loc[ddf.road_user=='Car drivers','pct_of_deaths'].iloc[0]:.1f}%) account for most. Regional residents had {pc('M9_Regional')}% of admissions but {f1(mc['Regional']['bed']/TOT['bed']*100)}% of bed days. Remote residents were {a('M9_Remote')} admissions a year ({pc('M9_Remote')}%), with a stay of {st('M9_Remote')} days and {rt('M9_Remote')} deaths per 1,000 admitted (‡: {dh('M9_Remote')} deaths a year). The Remote death rate is not clearly different from Major Cities ({rt1('M9_Major Cities')}); the rate ratio is {N['rr_remote']:.2f} (95% interval {N['rr_remote_lo']:.2f} to {N['rr_remote_hi']:.2f}). In-hospital deaths cannot show deaths before arrival, which is where remote retrieval matters most. Better care raises admissions (more survivors), so judge M9 by deaths and disability, not admissions. Note that {mc['Missing']['died']:.1f} deaths a year ({f1(mc['Missing']['died']/TOT['died']*100)}%) have residence 'Missing'.

**M10 Falls prevention and older riders.** Cyclists aged 65+ admitted after non-collision crashes were {a('M10')} a year ({a('M10_6574')} aged 65-74, {a('M10_75')} aged 75+), with a stay of {st('M10')} days. The group grew {ch('M10')} from 2011-13 to 2019-21, and was {c21('M10')} in 2021.

**M11 Child restraints.** Car passengers aged 0-7 were {a('M11')} admissions a year, {bd('M11')} bed days and {dh('M11')}‡ deaths, with a short stay ({st('M11')} days). Admissions changed {ch('M11')}. First Nations children aged 0-7 were {f0(fnn['M11fn']['adm'])} admissions a year ({fnn['M11fn']['adm']/natsum(age='0-7')*100:.1f}% of the national 0-7 group; stay {f1(fnn['M11fn']['stay'])} days), {f0(fnn['M11fn']['adm21'])} in 2021, {fnn['M11fn']['chg']:+.1f}% since 2011-13. The group is small. Restraint use is not recorded, so we cannot size the share that restraints would prevent.

**E1 Data enabler.** Not sizeable. It contributes the data-quality indicators in section 5 (for example, {mshare(TY):.1f}% of typical-year admissions have residence 'Missing', and {oshare(TY):.1f}% have counterparty 'other and unspecified').

**By residence (M9).** Shares of national admissions, bed days and deaths:

{MDT['m9shares']}
## 4. Illustrative scenarios

Scenarios are made only where `SYNTHESIS.md` section 3 quotes an injury-crash effect from an Australian study or a meta-analysis. M6a uses a US study and M10 uses a falls effect for older people in general, so both are labelled as such. They are scenarios, not forecasts.

{MDT['scen']}
**Effects used and sources** (reference numbers are those in `SYNTHESIS.md`):

{MDT['scen_src']}
**Reading the table.**
- Example at 25% reach: M1 calming applied to 25% of the urban road-user group could avert {scr('M1a',0.25,'adm_averted')} admissions a year. If M2 treatments reached 25% of single-vehicle crashes in regional and remote areas, they could avert {scr('M2sv',0.25,'adm_averted')} admissions a year, and 25% of collisions {scr('M2coll',0.25,'adm_averted')}.
- At 50% reach the largest single scenario is M2 single-vehicle at {scr('M2sv',0.5,'adm_averted')} admissions a year, equal to {scr('M2sv',0.5,'pct_of_national_adm',f1)}% of all national admissions.
- Deaths averted stay small: at 50% reach M2 collisions would avert {f1(sc('M2coll',0.5,'deaths_averted'))} deaths a year, M2 single-vehicle {f1(sc('M2sv',0.5,'deaths_averted'))}, and M1a {f1(sc('M1a',0.5,'deaths_averted'))}.
- M3, M4, M5, M8, M9 and M11 have no scenario. M3: the effect is on speed-related fatal and serious crashes, speed is not in the data, and the quoted range (11 to 44%) is not a pooled effect. M4: the effect is a per-segment odds ratio, not a crash share. M5: no effect has been measured. M8: the outcome is licences gained. M9: the effect is on deaths among major-trauma patients, and the data hold only in-hospital deaths. M11: the outcome is restraint use. M6b (car-to-car AEB) has no per-crash effect in `SYNTHESIS.md` (only a 35-year modelled total), so it has no scenario.

**Assumptions.**
1. Admissions fall in proportion to injury crashes. A crash that does not happen removes the admission; a less severe crash may still be admitted.
2. Reach means the share of the group's injuries that happen at treated sites or with treated vehicles. It is a scenario input, not a forecast of what will be funded.
3. The effect applies to all admissions in the reached part of the group. Studies measure crashes at treated sites; the real effect on a whole group is smaller if some of its crashes happen elsewhere. For M2 collisions the 40% effect is for roundabout conversions at junctions; not every collision happens at a junction.
4. Effects are not additive across measures. The target groups overlap (section 6), so scenario results must not be summed.
5. Residence is not crash site, so M1a and M2 groups include some crashes outside the intended area.
6. Bed days averted use survivors' stay only; averted deaths are not given bed days.
7. M10 is hypothetical. The 23% effect (rate ratio 0.77) is for falls among community-dwelling older people in general, not cycling falls.
8. The Austroads crash reduction factors (M7) are quoted from a secondary source; the original studies were not opened.
9. All values are for the typical year 2017-19. Volumes after 2021 are not in this data.

## 5. Indicator baselines (Q6)

For each measure, one or two indicators that a BITRE-type series can track, with the 2017-19 baseline and the 2021 value. Rates use the national or age-band population (ABS, June each year) and are calculated for each year, then averaged for 2017-19. Counts are used where no suitable population exists (anything filtered by residence). 2021 is a COVID-affected year, so the comparison to the baseline is a marker, not a trend.

{MDT['ind']}
Deaths in 2021 are not comparable because the file records in-hospital deaths only for 2011-19 (2020 = 88 and 2021 = 0 in the file).

**What needs data we lack.** No measure's real exposure can be tracked from this file. M1, M4 and M5 need walking and cycling kilometres. M3 needs speed and compliance data. M2 needs the crash location and road star rating (residence is not crash site). M6 needs the share of the fleet with AEB. M8 and M11 need licence status and restraint use. M9 needs time to hospital and deaths before arrival. Indigenous status is not in the crash data. M8's rate uses the back-cast ABS First Nations population, so it is approximate. E1 is the fix for most of these.

## 6. Overlaps

Many people appear in more than one group. Pedestrians hit by a car are in M1 (urban), M6a, M7a and M1b at once. The matrix shows admissions a year in both groups (the diagonal is the group's own size).

{MDT['ov_adm']}
And as a share of the row group:

{MDT['ov_pct']}
Key overlaps:
- Pedestrians hit by a car: all {a('M6a')} admissions a year in M6a are also in M1b (all pedestrians), {f0(inter.loc['M6a','M1a'])} are also in M1a (Major Cities) and {f0(inter.loc['M6a','M7a'])} are also in M7a (aged 65+ and hit by a motor vehicle).
- Cyclists: all {a('M4')} admissions in M4 overlap M1a except the {f0(P['M4']['adm'] - inter.loc['M4','M1a'])} a year who live outside Major Cities or have residence 'Missing'. M10 sits wholly inside M5.
- Rural car occupants: {f0(inter.loc['M2','M6b'])} admissions a year ({inter_pct.loc['M2','M6b']:.0f}% of M2) are also in M6b (car-to-car collisions).
- Children: {f0(inter.loc['M11','M6b'])} of the {a('M11')} car passengers aged 0-7 are also in M6b, and {f0(inter.loc['M11','M2'])} also in M2.

**Union.** The ten sizeable groups (M1a, M1b, M2, M4, M5, M6a, M6b, M7a, M10, M11) added separately total {N['sumsep_note']} admissions a year, but many are counted more than once. The union (each admission counted once) is {f0(u1['adm'])} admissions a year, {f1(u1['padm'])}% of the national typical year. M8 cannot be crossed with the national data and M9 targets all deaths, so neither is in the union.

{MDT['union']}
If the M3 upper-bound reach is added, the union covers {f1(u2['padm'])}% of admissions, {f1(u2['pbed'])}% of bed days and {f1(u2['pdied'])}% of deaths, but M3's reach is just everyone in a motor vehicle and is not a burden it can avert.

How many groups each admission falls in:

{MDT['mult']}
{f1(tsum(cnt==0)/tot_t['hosp']*100)}% of admissions fall in none of the ten groups.

## 7. Caveats

- **Series breaks.** Victoria's admission rules changed in 2012 and New South Wales's in 2017, so changes between 2011-13 and 2019-21 partly reflect those breaks as well as real change.
- **Residence is not crash site.** Remoteness is where the patient lives. M1a, M2 and M4 by residence are an approximation of the road environment.
- **Counts, not exposure.** Without kilometres travelled, walked or cycled, a count that rises (for example older cyclists) may reflect more riding, not more risk.
- **Deaths.** In-hospital deaths are complete only to 2019 (2020 = 88, 2021 = 0). They also miss people who die at the scene or before reaching hospital. Cells with fewer than 10 deaths a year (‡) have wide intervals.
- **Small cells.** Cells with fewer than 30 admissions a year (†) are unreliable.
- **Missing values.** {miss_adm_ty['remoteness']:,.0f} admissions a year ({miss_adm_ty['remoteness']/TOT['adm']*100:.1f}%) have residence 'Missing' and drop out of every remoteness-defined group; this includes {mc['Missing']['died']:.1f} deaths a year, so the remoteness death rates are slightly low.
- **First Nations.** First Nations status is 'not stated' for some records, so First Nations counts are lower bounds. The workbook's blocks cannot be crossed, and has no death counts.
- **Scenarios.** They are scenarios, not forecasts. Effects come from studies of different places and designs (flagged in section 4); they are not additive and are not a ranking.
- **Series ends 2021.** Trends since 2021, e-bikes and e-scooters are not covered by this data.

## Appendix. Detailed tables

{chr(10).join('**' + t + '**' + chr(10) + chr(10) + body for t, body in TABLES if t.startswith(('1b.', '1c.', '2.M', '2b.')))}
""")
with open(os.path.join(S_DIR, "T1_burden.md"), "w") as fh:
    fh.write("\n".join(R))
print("WROTE report", os.path.join(S_DIR, "T1_burden.md"))
