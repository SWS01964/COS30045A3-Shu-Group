"""Data checks for the four chapter research files (report/research/DATA_CHECKS.md).

Run:  python -I processing/research_checks/data_checks.py
Writes: processing/research_checks/out/tables.md (every table, markdown) and a few CSVs.
Sections are numbered like the checks in DATA_CHECKS.md; section 0 = set-up and sanity check,
section A = re-derivation of the 'own analysis' numbers quoted in the chapter files.

Conventions (see report/research/RESEARCH_PLAN.md section 3):
 * counts = Hospitalisations (= cases - died), cause "Traffic" unless a check says otherwise
 * deaths in hospital: 2011-19 only; bed days / stay: 2016-21 only (stay = survivors' bed days / survivors)
 * rate per 1,000 admitted = Died_cases / Count of cases * 1000, Wilson 95% intervals
 * periods: 2011-13 vs 2019-21 yearly averages (site convention), 2011 vs 2021 where a file used it
 * dagger = fewer than 30 cases in the cell; double dagger = fewer than 10 deaths
"""
import math, os
import numpy as np, pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "processing", "research_checks", "out")
os.makedirs(OUT, exist_ok=True)
NAT = os.path.join(ROOT, "Datas/hospitalisation_injury_publication_sep2023.xlsx")
STATE = os.path.join(ROOT, "Datas/state-and-territory-hospitalisation-injury-publication-2023.xlsx")
YEARS = list(range(2011, 2022))
AGES = ["0-7", "8-16", "17-25", "26-39", "40-64", "65-74", "75+"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
MAIN = ["Car driver", "Car passenger", "Motorcyclist", "Pedal cyclist", "Pedestrian"]
Z = 1.96
TABLES = []      # (title, markdown) in order
CLAIMS = []      # rows for section A


# ------------------------------------------------------------------ helpers
def wilson(d, n):
    """95% Wilson interval for d/n, as proportions."""
    if n == 0:
        return (np.nan, np.nan)
    p = d / n
    den = 1 + Z * Z / n
    ctr = (p + Z * Z / (2 * n)) / den
    hw = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / den
    return ctr - hw, ctr + hw


def norm_sf2(z):
    """two-sided p for a standard normal z"""
    return math.erfc(abs(z) / math.sqrt(2))


def two_prop_p(d1, n1, d2, n2):
    if min(n1, n2) == 0:
        return np.nan
    p = (d1 + d2) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    return np.nan if se == 0 else norm_sf2((d1 / n1 - d2 / n2) / se)


def chi2_sf(x, k):
    """upper tail of chi-square with k df (regularised incomplete gamma, series / continued fraction)"""
    a, xx = k / 2.0, x / 2.0
    if xx <= 0:
        return 1.0
    if xx < a + 1:
        s, t, n = 1.0 / a, 1.0 / a, 1
        while abs(t) > 1e-12 * abs(s) and n < 1000:
            t *= xx / (a + n); s += t; n += 1
        return 1 - s * math.exp(-xx + a * math.log(xx) - math.lgamma(a))
    b = xx + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 1000):
        an = -i * (i - a); b += 2
        d = an * d + b; d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c; c = 1e-300 if abs(c) < 1e-300 else c
        d = 1 / d; delta = d * c; h *= delta
        if abs(delta - 1) < 1e-12:
            break
    return math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * h


def rr_ci(d1, n1, d2, n2):
    """rate ratio (group 1 / group 2) and 95% CI (log method)"""
    if min(d1, d2) == 0:
        return (np.nan, np.nan, np.nan)
    rr = (d1 / n1) / (d2 / n2)
    se = math.sqrt(1 / d1 - 1 / n1 + 1 / d2 - 1 / n2)
    return rr, rr * math.exp(-Z * se), rr * math.exp(Z * se)


def cell(x, dp=1, plain=False):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    if isinstance(x, (int, np.integer)):
        return str(x) if plain else f"{x:,}"      # years print without a comma
    if isinstance(x, (float, np.floating)):
        return f"{x:,.{dp}f}"
    return str(x)


def md(df, dp=1, dps=None, index=False):
    dps = dps or {}
    d = df.reset_index() if index else df
    head = "| " + " | ".join(str(c) for c in d.columns) + " |\n|" + "|".join("---" for _ in d.columns) + "|\n"
    cols = [[cell(v, dps.get(c, dp), c in ("year", "y")) for v in d[c].tolist()] for c in d.columns]   # column-wise keeps int dtype
    rows = ["| " + " | ".join(col[i] for col in cols) + " |" for i in range(len(d))]
    return head + "\n".join(rows) + "\n"


def emit(title, df=None, note="", dp=1, dps=None, index=False, csv=None):
    body = (md(df, dp, dps, index) if df is not None else "") + (("\n" + note + "\n") if note else "")
    TABLES.append((title, body))
    print("\n### " + title); print(body)
    if csv is not None and df is not None:
        (df.reset_index() if index else df).to_csv(os.path.join(OUT, csv), index=False)


def dag(n, d=None):
    """count with dagger flags: † = n<30, ‡ = deaths<10"""
    s = f"{int(n):,}"
    if n < 30:
        s += "†"
    if d is not None and d < 10:
        s += "‡"
    return s


def pct(a, b):
    return np.nan if (b == 0 or pd.isna(b)) else (a / b - 1) * 100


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
b = raw[raw.cause == "Traffic"].copy()
RU_ALL = sorted(b.road_user.unique())


def S(col="hosp", df=None, years=None, **flt):
    """sum of a column with filters; values may be scalars or lists; years may be int or iterable"""
    d = b if df is None else df
    if years is not None:
        d = d[d.year.isin([years] if isinstance(years, int) else list(years))]
    for k, v in flt.items():
        d = d[d[k].isin(v if isinstance(v, (list, tuple, set)) else [v])]
    return float(d[col].sum())


def avg(col="hosp", df=None, years=None, **flt):
    ys = [years] if isinstance(years, int) else list(years)
    return S(col, df, ys, **flt) / len(ys)


hy = b.groupby("year").hosp.sum()
print("SANITY: national traffic Hospitalisations 2011 =", int(hy[2011]), " 2021 =", int(hy[2021]))
assert int(hy[2011]) == 34033 and int(hy[2021]) == 39505, "sanity check failed"
ch1 = pd.read_csv(os.path.join(ROOT, "data/processed/ch1_trend.csv")).set_index("year")
assert all(int(hy[y]) == int(ch1.hosp[y]) for y in YEARS), "differs from ch1_trend.csv"
print("SANITY OK: matches 34,033 / 39,505 and every year of ch1_trend.csv")

# population by band (June quarter) and ARDD, as in processing/reference/reference_outputs.py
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
    for lo, hi, lab in [(0, 7, "0-7"), (8, 16, "8-16"), (17, 25, "17-25"), (26, 39, "26-39"),
                        (40, 64, "40-64"), (65, 74, "65-74")]:
        if lo <= n <= hi:
            return lab
    return "75+"


erp["band"] = erp["AGE"].map(band)
pop = erp.dropna(subset=["band"]).groupby(["year", "band"])["OBS_VALUE"].sum()
assert abs(sum(pop[(2021, a)] for a in AGES) - pop[(2021, "All ages")]) < 1, "age bands do not sum to total"
ardd_all = pd.read_csv(os.path.join(ROOT, "data/supplementary/raw/ardd_fatalities.csv"), low_memory=False)
ardd_all = ardd_all.loc[:, ~ardd_all.columns.str.startswith("Unnamed")]
ardd = ardd_all[ardd_all.Year.between(2011, 2021)].copy()
ardd_deaths = ardd.groupby("Year").size()
ardd19 = ardd[ardd.Year.between(2011, 2019)].copy()

# ================================================================== 1. age-standardised rate
std_w = {a: pop[(2021, a)] for a in AGES}
W = sum(std_w.values())


def asr_year(df, y):
    """direct age-standardised rate per 100,000 (2021 ERP standard, BITRE bands, Missing age dropped) + 95% CI"""
    h = df[df.year == y].groupby("age_group").hosp.sum()
    r = sum(std_w[a] / W * h.get(a, 0) / pop[(y, a)] for a in AGES) * 1e5
    var = sum((std_w[a] / W) ** 2 * h.get(a, 0) / pop[(y, a)] ** 2 for a in AGES) * 1e10   # Poisson
    return r, Z * math.sqrt(var)


rows = []
for y in YEARS:
    r, hw = asr_year(b, y)
    hk = S(years=y, age_group=AGES)
    hm = S(years=y, age_group="Missing")
    rows.append(dict(year=y, admissions=int(hy[y]), age_missing=int(hm), crude_all=hy[y] / pop[(y, "All ages")] * 1e5,
                     crude_known_age=hk / pop[(y, "All ages")] * 1e5, asr=r, asr_lo=r - hw, asr_hi=r + hw))
asr_tab = pd.DataFrame(rows)
asr_tab["asr_index_2011"] = asr_tab.asr / asr_tab.asr[0] * 100
emit("1. Age-standardised vs crude traffic hospitalisation rate per 100,000 (2021 ERP standard)", asr_tab,
     note="'age_missing' admissions are dropped from the age-standardised rate (and from 'crude_known_age'); 'crude_all' is the site's crude rate "
          "(all admissions / all-ages ERP).", dp=1, dps={"asr_index_2011": 1}, csv="c1_asr.csv")
a11, a21 = asr_tab.asr[0], asr_tab.asr[10]
# by main road user, 2011 / 2021 and 3-year means
rows = []
for ru in MAIN + ["All road users"]:
    d = b if ru == "All road users" else b[b.road_user == ru]
    r11, r21 = asr_year(d, 2011)[0], asr_year(d, 2021)[0]
    p1 = np.mean([asr_year(d, y)[0] for y in (2011, 2012, 2013)])
    p2 = np.mean([asr_year(d, y)[0] for y in (2019, 2020, 2021)])
    c11 = S(years=2011, **({} if ru == "All road users" else {"road_user": ru})) / pop[(2011, "All ages")] * 1e5
    c21 = S(years=2021, **({} if ru == "All road users" else {"road_user": ru})) / pop[(2021, "All ages")] * 1e5
    rows.append(dict(road_user=ru, crude_2011=c11, crude_2021=c21, crude_chg_pct=pct(c21, c11), asr_2011=r11, asr_2021=r21,
                     asr_chg_pct=pct(r21, r11), asr_2011_13=p1, asr_2019_21=p2, asr_chg3_pct=pct(p2, p1)))
asr_ru = pd.DataFrame(rows)
emit("1b. Same, by road user", asr_ru, dp=1, csv="c1_asr_by_road_user.csv")

# ================================================================== 2. shift-share of the 2011 -> 2021 rise
tot_rise = hy[2021] - hy[2011]
parts = []
for dim in ["road_user", "age_group", "remoteness", "sex"]:
    g = b.groupby([dim, "year"]).hosp.sum().unstack("year").fillna(0)
    t = pd.DataFrame({"n_2011": g[2011], "n_2021": g[2021]})
    t["change"] = t.n_2021 - t.n_2011
    t["share_of_rise_pct"] = t.change / tot_rise * 100
    t["pct_change"] = [pct(x, y) for x, y in zip(t.n_2021, t.n_2011)]
    t["share_2011_pct"] = t.n_2011 / hy[2011] * 100
    t = t.sort_values("change", ascending=False)
    t = t.astype({"n_2011": int, "n_2021": int, "change": int}).reset_index().rename(columns={dim: "group"})
    t.insert(0, "dimension", dim)
    parts.append(t)
    emit(f"2. Shift-share of the +{int(tot_rise):,} rise (2011 -> 2021) by {dim}", t.drop(columns="dimension"), dp=1,
         csv=f"c2_shift_{dim}.csv")
# road user x age cells
g = b.groupby(["road_user", "age_group", "year"]).hosp.sum().unstack("year").fillna(0)
t = pd.DataFrame({"n_2011": g[2011], "n_2021": g[2021]})
t["change"] = t.n_2021 - t.n_2011
t["share_of_rise_pct"] = t.change / tot_rise * 100
t = t.sort_values("change", ascending=False).astype(int, errors="ignore").reset_index()
t["share_of_rise_pct"] = t["change"] / tot_rise * 100
emit("2b. Largest road user x age cells in the rise (top 12 and bottom 4)", pd.concat([t.head(12), t.tail(4)]), dp=1,
     csv="c2_shift_cells.csv")
# population / ageing / rate decomposition over the seven known age bands
h11 = {a: S(years=2011, age_group=a) for a in AGES}
h21 = {a: S(years=2021, age_group=a) for a in AGES}
r11 = {a: h11[a] / pop[(2011, a)] for a in AGES}
r21 = {a: h21[a] / pop[(2021, a)] for a in AGES}
H11, H21 = sum(h11.values()), sum(h21.values())
P11 = sum(pop[(2011, a)] for a in AGES); P21 = sum(pop[(2021, a)] for a in AGES)
g_pop = P21 / P11 - 1
pop_growth = H11 * g_pop                                                  # same age structure, more people
age_struct = sum((pop[(2021, a)] - pop[(2011, a)]) * r11[a] for a in AGES) - pop_growth   # ageing
rate_eff = sum(pop[(2021, a)] * (r21[a] - r11[a]) for a in AGES)         # change in age-specific rates
miss = S(years=2021, age_group="Missing") - S(years=2011, age_group="Missing")
dec = pd.DataFrame([
    dict(component="Population growth (2011 age structure held)", admissions=pop_growth, share_of_rise_pct=pop_growth / tot_rise * 100),
    dict(component="Population ageing (shift in age structure)", admissions=age_struct, share_of_rise_pct=age_struct / tot_rise * 100),
    dict(component="Change in age-specific rates", admissions=rate_eff, share_of_rise_pct=rate_eff / tot_rise * 100),
    dict(component="Change in admissions with missing age", admissions=miss, share_of_rise_pct=miss / tot_rise * 100),
    dict(component="Total", admissions=pop_growth + age_struct + rate_eff + miss, share_of_rise_pct=(pop_growth + age_struct + rate_eff + miss) / tot_rise * 100)])
assert abs(dec.admissions.iloc[-1] - tot_rise) < 1e-6
emit("2c. Decomposition of the rise: population growth, ageing, age-specific rates", dec, dp=1,
     note=f"Population (seven bands) grew {g_pop*100:.1f}% 2011 -> 2021; admissions with missing age: {int(S(years=2011, age_group='Missing'))} (2011), {int(S(years=2021, age_group='Missing'))} (2021).",
     csv="c2_decomposition.csv")
# by age band: rates
ab = pd.DataFrame([dict(age=a, adm_2011=int(h11[a]), adm_2021=int(h21[a]), pop_2011=int(pop[(2011, a)]), pop_2021=int(pop[(2021, a)]),
                        rate_2011=r11[a] * 1e5, rate_2021=r21[a] * 1e5, rate_chg_pct=pct(r21[a], r11[a]),
                        pop_chg_pct=pct(pop[(2021, a)], pop[(2011, a)])) for a in AGES])
emit("2d. Admissions per 100,000 by age band, 2011 vs 2021", ab, dp=1, csv="c2_rates_by_age.csv")

# ================================================================== 3. national trend excluding NSW and Vic (state workbook)
st = pd.read_excel(STATE, sheet_name="raw", header=None, skiprows=2, usecols=range(0, 6), na_values=["n.p."])
st.columns = ["year", "half", "cause", "count", "bed", "state"]
st = st.dropna(subset=["year"]).copy()
st["year"] = st.year.astype(int)
n_np = int(st["count"].isna().sum())
sa = st.groupby(["year", "state"])["count"].sum().unstack("state")
STATES = ["NSW", "Vic", "Qld", "WA", "SA", "Tas", "ACT", "NT"]
sa = sa[STATES]
sa["Total (states)"] = sa.sum(axis=1)
sa["National BITRE (raw sheet)"] = hy
sa["gap_state_minus_raw"] = sa["Total (states)"] - sa["National BITRE (raw sheet)"]
sa["Excl NSW+Vic"] = sa["Total (states)"] - sa.NSW - sa.Vic
t3 = sa.reset_index().astype({c: int for c in sa.columns})
emit("3. Annual traffic admissions by state of residence (state workbook, sum of two half-years) and total excluding NSW and Vic", t3, dp=0,
     note=f"State workbook counts exclude people who died in hospital within 30 days and are suppressed ('n.p.') in {n_np} state/half-year cells of this block; "
          "'gap_state_minus_raw' compares the state total with the national Hospitalisations series.", csv="c3_state_annual.csv")
rows = []
for s_ in STATES + ["Total (states)", "Excl NSW+Vic"]:
    v = sa[s_]
    rows.append(dict(group=s_, y2011=int(v[2011]), y2016=int(v[2016]), y2019=int(v[2019]), y2021=int(v[2021]),
                     chg_2011_21_pct=pct(v[2021], v[2011]), chg_2011_16_pct=pct(v[2016], v[2011]), chg_2016_21_pct=pct(v[2021], v[2016]),
                     chg_2019_21_pct=pct(v[2021], v[2019])))
t3b = pd.DataFrame(rows)
emit("3b. Change by state of residence", t3b, dp=1, csv="c3_state_change.csv")
excl = sa["Excl NSW+Vic"]
# average stay (bed days / cases, both excluding deaths within 30 days) by state: a fall would point to more short-stay admissions
bd = st.groupby(["year", "state"])["bed"].sum().unstack("state")[STATES]
cn = st.groupby(["year", "state"])["count"].sum().unstack("state")[STATES]
rows = []
for s_ in STATES:
    r = dict(state=s_)
    for lab, ys in [("2016-17", [2016, 2017]), ("2018-19", [2018, 2019]), ("2020-21", [2020, 2021])]:
        r[f"stay_{lab}"] = bd.loc[ys, s_].sum() / cn.loc[ys, s_].sum()
    rows.append(r)
rows.append(dict(state="All states", **{f"stay_{lab}": bd.loc[ys].sum().sum() / cn.loc[ys].sum().sum() for lab, ys in [("2016-17", [2016, 2017]), ("2018-19", [2018, 2019]), ("2020-21", [2020, 2021])]}))
emit("3c. Average stay (days per admission, state workbook), 2016-21 only", pd.DataFrame(rows), dp=2,
     note="Bed days are comparable only from 2016. A large fall in a state's average stay would suggest more short-stay admissions (admission-practice change).", csv="c3_state_stay.csv")
rest_rate_note = ("Population by state is not in the supplied ERP file (Australia only), so rates for the rest of Australia cannot be computed here.")
print(rest_rate_note)

# ================================================================== 4. car driver vs car passenger
car = b[b.road_user.isin(["Car driver", "Car passenger", "Car unknown position"])]
g = car.groupby(["year", "road_user"]).hosp.sum().unstack("road_user")
t4 = pd.DataFrame({"year": g.index, "driver": g["Car driver"].astype(int).values, "passenger": g["Car passenger"].astype(int).values,
                   "unknown_position": g["Car unknown position"].astype(int).values})
t4["driver_share_of_D+P_pct"] = t4.driver / (t4.driver + t4.passenger) * 100
t4["drivers_per_passenger"] = t4.driver / t4.passenger
t4["driver_share_incl_unknown_pct"] = t4.driver / (t4.driver + t4.passenger + t4.unknown_position) * 100
emit("4. Car drivers vs car passengers admitted, by year", t4, dp=1, dps={"drivers_per_passenger": 2}, csv="c4_driver_passenger.csv")
rows = []
for a in AGES:
    d1 = avg(years=[2011, 2012, 2013], road_user="Car driver", age_group=a); p1 = avg(years=[2011, 2012, 2013], road_user="Car passenger", age_group=a)
    d2 = avg(years=[2019, 2020, 2021], road_user="Car driver", age_group=a); p2 = avg(years=[2019, 2020, 2021], road_user="Car passenger", age_group=a)
    rows.append(dict(age=a, driver_2011_13=d1, passenger_2011_13=p1, driver_2019_21=d2, passenger_2019_21=p2,
                     driver_chg_pct=pct(d2, d1), passenger_chg_pct=pct(p2, p1), drivers_per_pass_2011_13=d1 / p1, drivers_per_pass_2019_21=d2 / p2))
emit("4b. Car drivers vs passengers by age band, 2011-13 vs 2019-21 (yearly averages)", pd.DataFrame(rows), dp=1,
     dps={"drivers_per_pass_2011_13": 2, "drivers_per_pass_2019_21": 2}, csv="c4_driver_passenger_age.csv")

# ================================================================== 5. older cyclists: counterparty mix, sex, remoteness, timing
CP_ORDER = ["Non-collision transport accident", "Car, pick-up truck or van", "Fixed or stationary object", "Pedal cycle",
            "Heavy transport vehicle or bus", "2- or 3- wheeled motor vehicle", "Pedestrian or animal", "Other non-motor vehicle",
            "Train", "Not applicable", "Other and unspecified transport accidents"]
CP_SHORT = {"Non-collision transport accident": "Non-collision (fall etc.)", "Car, pick-up truck or van": "Car/ute/van",
            "Fixed or stationary object": "Fixed object", "Pedal cycle": "Another cyclist",
            "Heavy transport vehicle or bus": "Heavy vehicle/bus", "2- or 3- wheeled motor vehicle": "Motorbike/2-3 wheeler",
            "Pedestrian or animal": "Pedestrian/animal", "Other non-motor vehicle": "Other non-motor",
            "Train": "Train", "Not applicable": "Not applicable", "Other and unspecified transport accidents": "OTHER & UNSPECIFIED"}
P1, P2 = [2011, 2012, 2013], [2019, 2020, 2021]
GROUPS = {"Cyclists 65-74": dict(road_user="Pedal cyclist", age_group="65-74"),
          "Cyclists 75+": dict(road_user="Pedal cyclist", age_group="75+"),
          "Cyclists 65+": dict(road_user="Pedal cyclist", age_group=["65-74", "75+"]),
          "Cyclists 40-64": dict(road_user="Pedal cyclist", age_group="40-64"),
          "Motorcyclists 65+": dict(road_user="Motorcyclist", age_group=["65-74", "75+"]),
          "Motorcyclists 40-64": dict(road_user="Motorcyclist", age_group="40-64")}


def cp_table(flt, label, windows):
    """counterparty counts and shares for the given windows: dict name -> list of years"""
    rows = []
    tot = {w: S(years=ys, **flt) for w, ys in windows.items()}
    for cp in CP_ORDER:
        r = dict(counterparty=CP_SHORT[cp])
        for w, ys in windows.items():
            n = S(years=ys, counterparty=cp, **flt)
            r[f"n_{w}"] = n / len(ys)
            r[f"share_{w}_pct"] = n / tot[w] * 100 if tot[w] else np.nan
        rows.append(r)
    r = dict(counterparty="TOTAL")
    for w, ys in windows.items():
        r[f"n_{w}"] = tot[w] / len(ys); r[f"share_{w}_pct"] = 100.0
    rows.append(r)
    return pd.DataFrame(rows), tot


WIN = {"2011-13": P1, "2019-21": P2, "2011": [2011], "2021": [2021]}
KEY = ["Non-collision (fall etc.)", "Car/ute/van", "Fixed object", "Another cyclist", "Heavy vehicle/bus", "OTHER & UNSPECIFIED"]
summ_rows = []
full = {}
for name, flt in GROUPS.items():
    t, tot = cp_table(flt, name, WIN)
    full[name] = t
    t.to_csv(os.path.join(OUT, f"c5_counterparty_{name.replace(' ', '_').replace('+', 'plus')}.csv"), index=False)
    for k in KEY:
        r = t[t.counterparty == k].iloc[0]
        cpl = [c for c, v in CP_SHORT.items() if v == k][0]
        d1, d2 = S(years=P1, counterparty=cpl, **flt), S(years=P2, counterparty=cpl, **flt)
        e1, e2 = S(years=[2011], counterparty=cpl, **flt), S(years=[2021], counterparty=cpl, **flt)
        summ_rows.append(dict(group=name, counterparty=k, n_2011_13=r["n_2011-13"], n_2019_21=r["n_2019-21"], growth_pct=pct(r["n_2019-21"], r["n_2011-13"]),
                              share_2011_13=r["share_2011-13_pct"], share_2019_21=r["share_2019-21_pct"],
                              dpp=r["share_2019-21_pct"] - r["share_2011-13_pct"],
                              p_3yr=two_prop_p(d2, tot["2019-21"], d1, tot["2011-13"]),
                              share_2011=r["share_2011_pct"], share_2021=r["share_2021_pct"], dpp_2011_21=r["share_2021_pct"] - r["share_2011_pct"],
                              p_1yr=two_prop_p(e2, tot["2021"], e1, tot["2011"]),
                              small=("3yr† " if min(d1, d2) < 30 else "") + ("1yr†" if min(e1, e2) < 30 else "")))
c5 = pd.DataFrame(summ_rows)
emit("5. Counterparty mix of older cyclists (and comparators): 2011-13 vs 2019-21 yearly averages, and 2011 vs 2021", c5, dp=1,
     dps={"p_3yr": 4, "p_1yr": 4},
     note="n = yearly average; shares in % of the group's admissions; dpp = change in share, percentage points; p = two-proportion z-test on the pooled counts "
          "(treats admissions as independent). 'OTHER & UNSPECIFIED' is the coding-shift check.", csv="c5_counterparty_summary.csv")
# totals and small counts for the groups
rows = []
for name, flt in GROUPS.items():
    rows.append(dict(group=name, n_2011=int(S(years=2011, **flt)), n_2021=int(S(years=2021, **flt)), avg_2011_13=avg(years=P1, **flt),
                     avg_2019_21=avg(years=P2, **flt), growth_pct=pct(avg(years=P2, **flt), avg(years=P1, **flt))))
emit("5a. Group sizes", pd.DataFrame(rows), dp=1)

# sex and remoteness for cyclists 65+
rows = []
f65 = GROUPS["Cyclists 65+"]
for dim in ["sex", "remoteness"]:
    cats = sorted(b[dim].unique())
    for c in cats:
        a1, a2 = avg(years=P1, **f65, **{dim: c}), avg(years=P2, **f65, **{dim: c})
        n11, n21 = S(years=2011, **f65, **{dim: c}), S(years=2021, **f65, **{dim: c})
        rows.append(dict(dim=dim, group=c, avg_2011_13=a1, avg_2019_21=a2, growth_pct=pct(a2, a1),
                         share_2011_13=a1 / avg(years=P1, **f65) * 100, share_2019_21=a2 / avg(years=P2, **f65) * 100,
                         n_2011=int(n11), n_2021=int(n21), growth_2011_21_pct=pct(n21, n11)))
emit("5b. Cyclists 65+: sex and remoteness (residence), counts and shares", pd.DataFrame(rows), dp=1, csv="c5_sex_remoteness.csv")
# female share by year, and by age band
rows = []
for y in YEARS:
    f = S(years=y, **f65, sex="Female"); m = S(years=y, **f65, sex="Male")
    rows.append(dict(year=y, female=int(f), male=int(m), female_share_pct=f / (f + m) * 100,
                     major_cities_share_pct=S(years=y, **f65, remoteness="Major Cities") / S(years=y, **f65) * 100))
emit("5c. Cyclists 65+: female share and Major Cities share by year", pd.DataFrame(rows), dp=1)

# timing of the rise: before 2020 vs 2020-21
rows = []
for name in ["Cyclists 65-74", "Cyclists 75+", "Cyclists 65+", "Cyclists 40-64", "Motorcyclists 65+"]:
    flt = GROUPS[name]
    v = {y: S(years=y, **flt) for y in YEARS}
    rise = v[2021] - v[2011]; pre = v[2019] - v[2011]
    # linear trend on 2011-19 projected to 2020 and 2021
    x = np.arange(2011, 2020); coef = np.polyfit(x, [v[y] for y in x], 1)
    proj20, proj21 = np.polyval(coef, 2020), np.polyval(coef, 2021)
    rows.append(dict(group=name, y2011=int(v[2011]), y2019=int(v[2019]), y2020=int(v[2020]), y2021=int(v[2021]), rise_2011_21=int(rise),
                     before_2020=int(pre), share_before_2020_pct=pre / rise * 100, in_2020_21=int(rise - pre), share_2020_21_pct=(rise - pre) / rise * 100,
                     trend_slope_per_yr=coef[0], trend_2020=proj20, trend_2021=proj21, actual_over_trend_2020=v[2020] - proj20, actual_over_trend_2021=v[2021] - proj21,
                     over_trend_2020_pct=(v[2020] / proj20 - 1) * 100, over_trend_2021_pct=(v[2021] / proj21 - 1) * 100))
emit("5d. When did the rise happen? 2011-19 vs 2020-21 (single years) and excess over the 2011-19 linear trend", pd.DataFrame(rows), dp=1,
     note="share_before_2020 = (2019 - 2011) / (2021 - 2011); trend = OLS line through 2011-19 admissions.", csv="c5_timing.csv")

# ================================================================== 6. month profile of older-cyclist admissions
PER = {"2011-13": [2011, 2012, 2013], "2014-16": [2014, 2015, 2016], "2017-19": [2017, 2018, 2019], "2020": [2020], "2021": [2021]}
rows = []
mp = {}
for name in ["Cyclists 65+", "Cyclists 40-64"]:
    flt = GROUPS[name]
    for per, ys in PER.items():
        cnt = np.array([S(years=ys, month=m, **flt) for m in MONTHS])
        mp[(name, per)] = cnt
for name in ["Cyclists 65+", "Cyclists 40-64"]:
    t = pd.DataFrame({"month": MONTHS})
    for per in PER:
        t[per] = mp[(name, per)] / mp[(name, per)].sum() * 100
    emit(f"6. Month profile, {name}: % of each period's admissions in each month", t, dp=1, csv=f"c6_month_{name.replace(' ', '_').replace('+', 'plus')}.csv")
rows = []
for name in ["Cyclists 65+", "Cyclists 40-64"]:
    for a, bq in [("2011-13", "2017-19"), ("2011-13", "2021"), ("2017-19", "2021"), ("2017-19", "2020")]:
        x, y = mp[(name, a)], mp[(name, bq)]
        exp_y = x / x.sum() * y.sum()
        chi = float(((y - exp_y) ** 2 / exp_y).sum())
        warm = lambda v: v[[9, 10, 11, 0, 1, 2]].sum() / v.sum() * 100       # Oct-Mar
        spring = lambda v: v[[8, 9, 10]].sum() / v.sum() * 100               # Sep-Nov
        rows.append(dict(group=name, a=a, b=bq, warm_Oct_Mar_a=warm(x), warm_Oct_Mar_b=warm(y), spring_Sep_Nov_a=spring(x), spring_Sep_Nov_b=spring(y),
                         winter_Jun_Aug_a=x[[5, 6, 7]].sum() / x.sum() * 100, winter_Jun_Aug_b=y[[5, 6, 7]].sum() / y.sum() * 100,
                         chi2_vs_a_shape=chi, df=11, p=chi2_sf(chi, 11)))
emit("6b. Has the seasonal shape changed? chi-square comparing month distribution of period b with period a", pd.DataFrame(rows), dp=1,
     dps={"p": 4, "chi2_vs_a_shape": 1}, note="Chi-square uses period a's month shares as the expected shape. Oct-Mar = southern-hemisphere warm half-year. "
     "Month is month of discharge-year admission as supplied; day of week is not available.", csv="c6_seasonality_tests.csv")
rows = []
for per, ys in PER.items():
    o = np.array([S(years=ys, month=m, **GROUPS["Cyclists 65+"]) for m in MONTHS]); y_ = np.array([S(years=ys, month=m, **GROUPS["Cyclists 40-64"]) for m in MONTHS])
    rows.append(dict(period=per, **{m[:3]: (o[i] / y_[i] * 100) for i, m in enumerate(MONTHS)}))
emit("6c. Cyclists 65+ admissions as % of cyclists 40-64 admissions, by month", pd.DataFrame(rows), dp=1)

# ================================================================== 7. in-hospital deaths per 1,000 admitted, 2011-19
D = b[b.year.between(2011, 2019)]


def dgrp(df, **flt):
    d = df
    for k, v in flt.items():
        d = d[d[k].isin(v if isinstance(v, (list, tuple, set)) else [v])]
    return float(d.cases.sum()), float(d.died.sum())


def rate_row(n, d):
    lo, hi = wilson(d, n)
    return (d / n * 1000 if n else np.nan), lo * 1000, hi * 1000


rows = []
for a in AGES + ["All ages"]:
    af = {} if a == "All ages" else {"age_group": a}
    np_, dp_ = dgrp(D, road_user="Pedestrian", **af)
    na_, da_ = dgrp(D, **af)
    no_, do_ = np_ and (na_ - np_), da_ - dp_
    rp, lp, hp = rate_row(np_, dp_); ro, lo_, ho_ = rate_row(no_, do_); rall = rate_row(na_, da_)
    rr, rrl, rrh = rr_ci(dp_, np_, do_, no_)
    rr_all = (dp_ / np_) / (da_ / na_)
    rows.append(dict(age=a, ped_cases=dag(np_, dp_), ped_died=int(dp_), ped_rate=rp, ped_lo=lp, ped_hi=hp,
                     others_cases=dag(no_, do_), others_died=int(do_), others_rate=ro, others_lo=lo_, others_hi=ho_,
                     ratio_ped_vs_others=rr, ratio_lo=rrl, ratio_hi=rrh, all_users_rate=rall[0], ratio_ped_vs_all_users=rr_all,
                     ci_overlap="no" if (lp > ho_ or lo_ > hp) else "yes"))
t7 = pd.DataFrame(rows)
emit("7. In-hospital deaths per 1,000 admitted, 2011-19: pedestrians vs all other road users, by age band (Wilson 95% CI; ratio CI by log method)", t7, dp=1,
     dps={"ratio_ped_vs_others": 2, "ratio_lo": 2, "ratio_hi": 2, "ratio_ped_vs_all_users": 2}, csv="c7_ped_vs_others_age.csv",
     note="'others' = all non-pedestrian road users in Traffic. 'ratio_ped_vs_all_users' reproduces the ch3 'pedestrian penalty' (vs all road users incl. pedestrians).")
# pedestrians by counterparty x (<65 vs 65+)
rows = []
for cp in CP_ORDER:
    r = dict(counterparty=CP_SHORT[cp])
    n_cp_total = dgrp(D, road_user="Pedestrian", counterparty=cp)[0]
    for lab, ag in [("<65", ["0-7", "8-16", "17-25", "26-39", "40-64"]), ("65+", ["65-74", "75+"])]:
        n, d = dgrp(D, road_user="Pedestrian", counterparty=cp, age_group=ag)
        rt, lo, hi = rate_row(n, d)
        r.update({f"cases_{lab}": dag(n, d), f"died_{lab}": int(d), f"rate_{lab}": rt, f"lo_{lab}": lo, f"hi_{lab}": hi})
    if n_cp_total > 0:
        rows.append(r)
n_all = {lab: dgrp(D, road_user="Pedestrian", age_group=ag) for lab, ag in [("<65", ["0-7", "8-16", "17-25", "26-39", "40-64"]), ("65+", ["65-74", "75+"])]}
r = dict(counterparty="ALL")
for lab in ["<65", "65+"]:
    n, d = n_all[lab]; rt, lo, hi = rate_row(n, d)
    r.update({f"cases_{lab}": dag(n, d), f"died_{lab}": int(d), f"rate_{lab}": rt, f"lo_{lab}": lo, f"hi_{lab}": hi})
rows.append(r)
emit("7b. Pedestrians: in-hospital deaths per 1,000 admitted by counterparty, under 65 vs 65+, 2011-19", pd.DataFrame(rows), dp=1,
     csv="c7_ped_counterparty_age.csv", note="† fewer than 30 cases; ‡ fewer than 10 deaths.")
rows = []
for per, ys in {"2011-13": [2011, 2012, 2013], "2014-16": [2014, 2015, 2016], "2017-19": [2017, 2018, 2019], "2020-21": [2020, 2021]}.items():
    r = dict(period=per)
    for lab, ag in [("ped<65", ["0-7", "8-16", "17-25", "26-39", "40-64"]), ("ped65+", ["65-74", "75+"])]:
        tot_ = S(years=ys, road_user="Pedestrian", age_group=ag)
        r[f"{lab}_other_unspec_pct"] = S(years=ys, road_user="Pedestrian", age_group=ag, counterparty="Other and unspecified transport accidents") / tot_ * 100
        r[f"{lab}_car_pct"] = S(years=ys, road_user="Pedestrian", age_group=ag, counterparty="Car, pick-up truck or van") / tot_ * 100
        r[f"{lab}_heavy_pct"] = S(years=ys, road_user="Pedestrian", age_group=ag, counterparty="Heavy transport vehicle or bus") / tot_ * 100
    rows.append(r)
emit("7c. Pedestrians: counterparty coding over time (share of admissions): Other & unspecified, car, heavy vehicle", pd.DataFrame(rows), dp=1,
     note="Checks that any shift in counterparty-specific death rates is not a coding shift.")
# pedestrian death rate by period
rows = []
for per, ys in {"2011-13": [2011, 2012, 2013], "2014-16": [2014, 2015, 2016], "2017-19": [2017, 2018, 2019]}.items():
    r = dict(period=per)
    for lab, ag in [("all ages", AGES), ("40-64", ["40-64"]), ("75+", ["75+"])]:
        n, d = dgrp(b[b.year.isin(ys)], road_user="Pedestrian", age_group=ag); rt, lo, hi = rate_row(n, d)
        r[f"{lab}_rate"] = rt; r[f"{lab}_deaths"] = int(d); r[f"{lab}_ci"] = f"{lo:.1f}-{hi:.1f}"
    rows.append(r)
emit("7d. Pedestrian in-hospital deaths per 1,000 admitted over time (3-year blocks)", pd.DataFrame(rows), dp=1)

# ================================================================== 8. same, Major Cities only
DM = D[D.remoteness == "Major Cities"]
rows = []
for a in AGES + ["All ages"]:
    af = {} if a == "All ages" else {"age_group": a}
    np_, dp_ = dgrp(DM, road_user="Pedestrian", **af); na_, da_ = dgrp(DM, **af)
    no_, do_ = na_ - np_, da_ - dp_
    rp, lp, hp = rate_row(np_, dp_); ro, lo_, ho_ = rate_row(no_, do_)
    rr, rrl, rrh = rr_ci(dp_, np_, do_, no_)
    rows.append(dict(age=a, ped_cases=dag(np_, dp_), ped_died=int(dp_), ped_rate=rp, ped_lo=lp, ped_hi=hp, others_cases=dag(no_, do_), others_died=int(do_),
                     others_rate=ro, others_lo=lo_, others_hi=ho_, ratio_ped_vs_others=rr, ratio_lo=rrl, ratio_hi=rrh,
                     ci_overlap="no" if (lp > ho_ or lo_ > hp) else "yes"))
t8 = pd.DataFrame(rows)
emit("8. Major Cities only: in-hospital deaths per 1,000 admitted, 2011-19, pedestrians vs all other road users, by age band", t8, dp=1,
     dps={"ratio_ped_vs_others": 2, "ratio_lo": 2, "ratio_hi": 2}, csv="c8_major_cities.csv")
rows = []
for rem in ["Major Cities", "Regional", "Remote", "Missing"]:
    for grp in ["Pedestrian", "All others"]:
        d_ = D[D.remoteness == rem]
        if grp == "Pedestrian":
            n, d = dgrp(d_, road_user="Pedestrian")
        else:
            n, d = dgrp(d_); n2, d2 = dgrp(d_, road_user="Pedestrian"); n, d = n - n2, d - d2
        rt, lo, hi = rate_row(n, d)
        rows.append(dict(remoteness=rem, group=grp, cases=dag(n, d), died=int(d), rate=rt, lo=lo, hi=hi))
emit("8b. Deaths per 1,000 admitted by remoteness of residence (all ages), 2011-19", pd.DataFrame(rows), dp=1,
     note="Residence-based. Remote/Missing cells are small.")

# ================================================================== 9. pedestrian length of stay 2016-21
L = b[b.year.between(2016, 2021)]


def los(df, **flt):
    d = df
    for k, v in flt.items():
        d = d[d[k].isin(v if isinstance(v, (list, tuple, set)) else [v])]
    h = float(d.hosp.sum())
    return (float(d.bed_surv.sum()) / h if h else np.nan), h


rows = []
for a in AGES + ["All ages"]:
    af = {} if a == "All ages" else {"age_group": a}
    lp, hp = los(L, road_user="Pedestrian", **af)
    la, ha = los(L, **af)
    lo_ = (la * ha - lp * hp) / (ha - hp); ho = ha - hp
    rows.append(dict(age=a, ped_survivors=dag(hp), ped_stay_days=lp, others_survivors=dag(ho), others_stay_days=lo_, all_users_stay_days=la,
                     ped_minus_others_days=lp - lo_))
emit("9. Length of stay of survivors (days), 2016-21: pedestrians vs all other road users, by age band", pd.DataFrame(rows), dp=1,
     csv="c9_los_age.csv", note="Stay = (bed days - died bed days) / survivors admitted. Cells are aggregated; no variance or median is available, so no confidence "
     "interval can be given and means are pulled up by a few very long stays.")
rows = []
for cp in CP_ORDER:
    r = dict(counterparty=CP_SHORT[cp])
    for lab, ag in [("<65", ["0-7", "8-16", "17-25", "26-39", "40-64"]), ("65+", ["65-74", "75+"]), ("75+", ["75+"]), ("all", AGES)]:
        s_, h_ = los(L, road_user="Pedestrian", counterparty=cp, age_group=ag)
        r[f"stay_{lab}"] = s_; r[f"n_{lab}"] = dag(h_)
    if r["n_all"] != "0†":
        rows.append(r)
emit("9b. Pedestrian survivors' stay (days) by counterparty, 2016-21, under 65 vs 65+ vs 75+ vs all ages", pd.DataFrame(rows), dp=1, csv="c9_los_counterparty.csv")
rows = []
for cp in ["Car, pick-up truck or van", "Heavy transport vehicle or bus", "Other and unspecified transport accidents", "Non-collision transport accident"]:
    r = dict(counterparty=CP_SHORT[cp])
    for a in AGES:
        s_, h_ = los(L, road_user="Pedestrian", counterparty=cp, age_group=a)
        r[a] = f"{s_:.1f} ({dag(h_)})" if h_ else "–"
    rows.append(r)
emit("9c. Pedestrian survivors' stay (days) and survivors n, by counterparty x age band, 2016-21", pd.DataFrame(rows), dp=1,
     note="† fewer than 30 survivors in the cell.")
rows = []
for per, ys in {"2016-18": [2016, 2017, 2018], "2019-21": [2019, 2020, 2021]}.items():
    r = dict(period=per)
    for lab, ag in [("ped<65", ["0-7", "8-16", "17-25", "26-39", "40-64"]), ("ped65+", ["65-74", "75+"])]:
        tot_ = S(years=ys, road_user="Pedestrian", age_group=ag)
        r[f"{lab}_other_unspec_pct"] = S(years=ys, road_user="Pedestrian", age_group=ag, counterparty="Other and unspecified transport accidents") / tot_ * 100
        r[f"{lab}_stay"] = los(b[b.year.isin(ys)], road_user="Pedestrian", age_group=ag)[0]
    rows.append(r)
emit("9d. Pedestrians: 'Other & unspecified' share and stay, 2016-18 vs 2019-21", pd.DataFrame(rows), dp=1)

# ================================================================== 10. pedestrians' share of ARDD deaths vs in-hospital deaths
ard_ped = int((ardd19["Road User"] == "Pedestrian").sum()); ard_all = len(ardd19)
hp_died = S("died", years=range(2011, 2020), road_user="Pedestrian"); h_died = S("died", years=range(2011, 2020))
rows = [dict(measure="ARDD road deaths (within 30 days, any place), 2011-19", pedestrians=ard_ped, all=ard_all, ped_share_pct=ard_ped / ard_all * 100),
        dict(measure="BITRE in-hospital deaths, 2011-19", pedestrians=int(hp_died), all=int(h_died), ped_share_pct=hp_died / h_died * 100),
        dict(measure="In-hospital deaths as % of ARDD deaths", pedestrians=hp_died / ard_ped * 100, all=h_died / ard_all * 100, ped_share_pct=np.nan)]
emit("10. Pedestrians in ARDD deaths vs in-hospital deaths, 2011-19", pd.DataFrame(rows), dp=1,
     dps={"pedestrians": 1, "all": 1}, note="Rows 1-2 are counts; row 3 is a percentage.")
AG_MAP = {"0-16": (["0-7", "8-16"], ["0_to_16"]), "17-25": (["17-25"], ["17_to_25"]), "26-39": (["26-39"], ["26_to_39"]),
          "40-64": (["40-64"], ["40_to_64"]), "65-74": (["65-74"], ["65_to_74"]), "75+": (["75+"], ["75_or_older"])}
rows = []
for lab, (bag, aag) in AG_MAP.items():
    ap = int(((ardd19["Road User"] == "Pedestrian") & ardd19["Age Group"].isin(aag)).sum()); aa = int(ardd19["Age Group"].isin(aag).sum())
    hp_ = S("died", years=range(2011, 2020), road_user="Pedestrian", age_group=bag); ha_ = S("died", years=range(2011, 2020), age_group=bag)
    rows.append(dict(age=lab, ardd_ped=ap, ardd_all=aa, ardd_ped_share_pct=ap / aa * 100, hosp_ped=int(hp_), hosp_all=int(ha_), hosp_ped_share_pct=hp_ / ha_ * 100,
                     ped_hosp_as_pct_of_ardd=hp_ / ap * 100, all_hosp_as_pct_of_ardd=ha_ / aa * 100))
emit("10b. By age band", pd.DataFrame(rows), dp=1, csv="c10_age.csv")
RU_MAP = {"Pedestrian": (["Pedestrian"], ["Pedestrian"]), "Pedal cyclist": (["Pedal cyclist"], ["Pedal cyclist"]),
          "Motorcyclist": (["Motorcyclist"], ["Motorcycle rider", "Motorcycle pillion passenger"]),
          "Car driver (ARDD 'Driver': incl. trucks)": (["Car driver"], ["Driver"]), "Car passenger (ARDD 'Passenger')": (["Car passenger"], ["Passenger"])}
rows = []
for lab, (bru, aru) in RU_MAP.items():
    ad = int(ardd19["Road User"].isin(aru).sum()); hd = S("died", years=range(2011, 2020), road_user=bru)
    rows.append(dict(road_user=lab, ardd_deaths=ad, hospital_deaths=int(hd), hospital_as_pct_of_ardd=hd / ad * 100,
                     ardd_share_pct=ad / ard_all * 100, hospital_share_pct=hd / h_died * 100))
emit("10c. Same by road user (approximate mapping of ARDD categories)", pd.DataFrame(rows), dp=1,
     note="BITRE car driver excludes truck drivers; ARDD 'Driver' includes them, so that row is only indicative.", csv="c10_road_user.csv")
rows = []
for y in range(2011, 2020):
    ap = int(((ardd19.Year == y) & (ardd19["Road User"] == "Pedestrian")).sum()); aa = int((ardd19.Year == y).sum())
    hp_ = S("died", years=y, road_user="Pedestrian"); ha_ = S("died", years=y)
    rows.append(dict(year=y, ardd_ped=ap, ardd_all=aa, ardd_share_pct=ap / aa * 100, hosp_ped=int(hp_), hosp_all=int(ha_), hosp_share_pct=hp_ / ha_ * 100))
emit("10d. By year", pd.DataFrame(rows), dp=1)
# remoteness: ARDD records it for <2% of deaths only from 2017, so compare 2017-19 (ARDD = crash location, BITRE = residence)
a1719 = ardd19[ardd19.Year.between(2017, 2019)].copy()
a1719["rem"] = a1719["National Remoteness Areas"].fillna("Unknown")
rows = []
for lab, sub, bf in [("All areas", a1719, {}), ("Major Cities", a1719[a1719.rem == "Major Cities of Australia"], {"remoteness": "Major Cities"}),
                     ("Outside Major Cities", a1719[~a1719.rem.isin(["Major Cities of Australia", "Unknown"])], {"remoteness": ["Regional", "Remote"]})]:
    ap = int((sub["Road User"] == "Pedestrian").sum()); aa = len(sub)
    hp_ = S("died", years=range(2017, 2020), road_user="Pedestrian", **bf); ha_ = S("died", years=range(2017, 2020), **bf)
    rows.append(dict(area=lab, ardd_ped=ap, ardd_all=aa, ardd_ped_share_pct=ap / aa * 100, hosp_ped=int(hp_), hosp_all=int(ha_), hosp_ped_share_pct=hp_ / ha_ * 100,
                     ped_hosp_as_pct_of_ardd=hp_ / ap * 100, all_hosp_as_pct_of_ardd=ha_ / aa * 100))
emit("10e. 2017-19 only, by area (ARDD = crash location, BITRE = residence)", pd.DataFrame(rows), dp=1,
     note=f"ARDD remoteness is missing for {int((ardd19.Year<=2016).sum() and ardd19[ardd19.Year<=2016]['National Remoteness Areas'].isna().mean()*100)}% of 2011-16 deaths, so earlier years are not used. "
          f"2017-19 unknown remoteness: {int(a1719.rem.eq('Unknown').sum())} of {len(a1719)} ARDD deaths (excluded from the Major Cities / outside rows).")

# ================================================================== 11. difference-in-differences vs other causes of injury
allc = raw.copy()
CAUSES = ["Traffic", "Medical events", "All other trauma events", "Non-traffic", "Other transport", "Unknown traffic"]
cm = allc.groupby(["cause", "year", "month"]).hosp.sum()
rows = []
for cz in CAUSES:
    r = dict(cause=cz)
    for m in ["March", "April", "May", "June"]:
        a, c = cm[(cz, 2019, m)], cm[(cz, 2020, m)]
        r[f"{m[:3]}_2019"] = int(a); r[f"{m[:3]}_2020"] = int(c); r[f"{m[:3]}_pct"] = pct(c, a)
    a = sum(cm[(cz, 2019, m)] for m in ["March", "April", "May", "June"]); c = sum(cm[(cz, 2020, m)] for m in ["March", "April", "May", "June"])
    a18 = sum(cm[(cz, 2018, m)] for m in ["March", "April", "May", "June"])
    r["MarJun_2019"] = int(a); r["MarJun_2020"] = int(c); r["MarJun_pct"] = pct(c, a); r["placebo_2019_vs_2018_pct"] = pct(a, a18)
    rows.append(r)
t11 = pd.DataFrame(rows)
traf_chg = t11[t11.cause == "Traffic"].MarJun_pct.iloc[0]
t11["DiD_pp_vs_traffic"] = traf_chg - t11.MarJun_pct
t11["Apr_pct_of_traffic_fall"] = t11.Apr_pct / t11.Apr_pct.iloc[0] * 100
emit("11. Monthly admissions 2020 vs 2019 by cause of injury, March-June", t11, dp=1,
     note="Traffic = Cause 'Traffic'; 'Non-traffic' = road-vehicle crashes off public roads (definition as given in ch4, not re-verified); 'Other transport' = other transport accidents; "
          "'Medical events' = non-injury admissions; 'All other trauma events'. DiD_pp_vs_traffic = traffic % change minus the cause's % change (negative = traffic fell by less). "
          "placebo = Mar-Jun 2019 vs 2018.", csv="c11_did_cause.csv")
combo = ["Medical events", "All other trauma events"]
a = sum(cm[(c, 2019, m)] for c in combo for m in ["March", "April", "May", "June"]); c_ = sum(cm[(c, 2020, m)] for c in combo for m in ["March", "April", "May", "June"])
ta = sum(cm[("Traffic", 2019, m)] for m in ["March", "April", "May", "June"]); tc = sum(cm[("Traffic", 2020, m)] for m in ["March", "April", "May", "June"])
rows = []
for m in ["March", "April", "May", "June"]:
    ca = sum(cm[(c, 2019, m)] for c in combo); cc = sum(cm[(c, 2020, m)] for c in combo)
    rows.append(dict(month=m, traffic_pct=pct(cm[("Traffic", 2020, m)], cm[("Traffic", 2019, m)]), medical_plus_other_trauma_pct=pct(cc, ca),
                     DiD_pp=pct(cm[("Traffic", 2020, m)], cm[("Traffic", 2019, m)]) - pct(cc, ca),
                     ratio_of_ratios=(cm[("Traffic", 2020, m)] / cm[("Traffic", 2019, m)]) / (cc / ca)))
rows.append(dict(month="Mar-Jun", traffic_pct=pct(tc, ta), medical_plus_other_trauma_pct=pct(c_, a), DiD_pp=pct(tc, ta) - pct(c_, a),
                 ratio_of_ratios=(tc / ta) / (c_ / a)))
emit("11b. Traffic vs the two non-transport comparators combined (medical events + all other trauma)", pd.DataFrame(rows), dp=1,
     dps={"ratio_of_ratios": 3}, csv="c11_did_combined.csv")
# by road user vs combined comparator, April and March-June
rows = []
for ru in MAIN + ["All road users"]:
    f = {} if ru == "All road users" else {"road_user": ru}
    r = dict(road_user=ru)
    for lab, ms in [("Apr", ["April"]), ("Mar-Jun", ["March", "April", "May", "June"])]:
        t19 = S(years=2019, month=ms, **f); t20 = S(years=2020, month=ms, **f)
        ca = sum(cm[(c, 2019, m)] for c in combo for m in ms); cc = sum(cm[(c, 2020, m)] for c in combo for m in ms)
        r[f"{lab}_pct"] = pct(t20, t19); r[f"{lab}_DiD_pp_vs_comparators"] = pct(t20, t19) - pct(cc, ca)
        r[f"{lab}_comparators_pct"] = pct(cc, ca)
    rows.append(r)
emit("11c. By road user: % change 2020 vs 2019 and difference from the combined non-transport comparators", pd.DataFrame(rows), dp=1, csv="c11_did_road_user.csv")

# ================================================================== 12. cyclists 2020 vs 2019 by cut
CY = b[b.road_user == "Pedal cyclist"].copy()
WINDOWS = {"AprDec": MONTHS[3:], "JanMar": MONTHS[:3]}


def cyc_cut(dim, df=CY, title=None, order=None):
    cats = order or sorted(df[dim].unique() if isinstance(dim, str) else df[list(dim)].drop_duplicates().apply(tuple, axis=1))
    rows = []
    tot_rise = S(df=df, years=2020, month=WINDOWS["AprDec"]) - S(df=df, years=2019, month=WINDOWS["AprDec"])
    for c in cats:
        flt = {dim: c} if isinstance(dim, str) else dict(zip(dim, c))
        def v(y, w, ys=None):
            return S(df=df, years=y, month=WINDOWS[w], **flt) if ys is None else avg(df=df, years=ys, month=WINDOWS[w], **flt)
        a19, a20 = v(2019, "AprDec"), v(2020, "AprDec"); b1519 = v(None, "AprDec", range(2015, 2020)) if False else avg(df=df, years=range(2015, 2020), month=WINDOWS["AprDec"], **flt)
        r = dict(group=c if isinstance(dim, str) else " / ".join(c), n_2019=dag(a19), avg_2015_19=b1519, n_2020=dag(a20), chg=int(a20 - a19), pct_vs_2019=pct(a20, a19),
                 pct_vs_2015_19=pct(a20, b1519), share_of_total_rise_pct=(a20 - a19) / tot_rise * 100,
                 JanMar20_pct=pct(v(2020, "JanMar"), v(2019, "JanMar")), AprDec21_pct=pct(v(2021, "AprDec"), a19), JanMar21_pct=pct(v(2021, "JanMar"), v(2019, "JanMar")),
                 n_JanMar19=dag(v(2019, "JanMar")))
        rows.append(r)
    return pd.DataFrame(rows)


t12 = {}
t12["counterparty"] = cyc_cut("counterparty", order=CP_ORDER)
t12["counterparty"]["group"] = t12["counterparty"]["group"].map(CP_SHORT)
t12["sex"] = cyc_cut("sex")
t12["age_group"] = cyc_cut("age_group", order=AGES + ["Missing"])
t12["remoteness"] = cyc_cut("remoteness")
CYFM = CY[CY.sex.isin(["Female", "Male"]) & CY.age_group.isin(AGES)]
t12["sex_x_age"] = cyc_cut(["sex", "age_group"], df=CYFM, order=[(s_, a) for s_ in ["Female", "Male"] for a in AGES])
tot_row = dict(group="ALL CYCLISTS", n_2019=dag(S(df=CY, years=2019, month=WINDOWS["AprDec"])), avg_2015_19=avg(df=CY, years=range(2015, 2020), month=WINDOWS["AprDec"]),
               n_2020=dag(S(df=CY, years=2020, month=WINDOWS["AprDec"])), chg=int(S(df=CY, years=2020, month=WINDOWS["AprDec"]) - S(df=CY, years=2019, month=WINDOWS["AprDec"])),
               pct_vs_2019=pct(S(df=CY, years=2020, month=WINDOWS["AprDec"]), S(df=CY, years=2019, month=WINDOWS["AprDec"])),
               pct_vs_2015_19=pct(S(df=CY, years=2020, month=WINDOWS["AprDec"]), avg(df=CY, years=range(2015, 2020), month=WINDOWS["AprDec"])), share_of_total_rise_pct=100.0,
               JanMar20_pct=pct(S(df=CY, years=2020, month=WINDOWS["JanMar"]), S(df=CY, years=2019, month=WINDOWS["JanMar"])),
               AprDec21_pct=pct(S(df=CY, years=2021, month=WINDOWS["AprDec"]), S(df=CY, years=2019, month=WINDOWS["AprDec"])),
               JanMar21_pct=pct(S(df=CY, years=2021, month=WINDOWS["JanMar"]), S(df=CY, years=2019, month=WINDOWS["JanMar"])),
               n_JanMar19=dag(S(df=CY, years=2019, month=WINDOWS["JanMar"])))
NOTE12 = ("Cyclists, Traffic, Hospitalisations, patient residence. pct_vs_2019 and pct_vs_2015_19 are for Apr-Dec 2020; JanMar20 / AprDec21 / JanMar21 are the control windows "
          "(% change vs the same months of 2019). share_of_total_rise = this row's Apr-Dec 2020 change / total cyclist change. † = under 30 cases in 2019 cell.")
for k, t in t12.items():
    t = pd.concat([pd.DataFrame([tot_row]), t], ignore_index=True)
    emit(f"12. Cyclists Apr-Dec 2020 vs 2019 and vs 2015-19 average, by {k.replace('_', ' ')}", t, dp=1, note=NOTE12 if k == "counterparty" else "",
         csv=f"c12_cyclists_{k}.csv")
# other-and-unspecified over time for cyclists
rows = []
for y in YEARS:
    rows.append(dict(year=y, other_unspec_share_AprDec_pct=S(df=CY, years=y, month=MONTHS[3:], counterparty="Other and unspecified transport accidents") / S(df=CY, years=y, month=MONTHS[3:]) * 100,
                     other_unspec_share_year_pct=S(df=CY, years=y, counterparty="Other and unspecified transport accidents") / S(df=CY, years=y) * 100,
                     noncollision_share_AprDec_pct=S(df=CY, years=y, month=MONTHS[3:], counterparty="Non-collision transport accident") / S(df=CY, years=y, month=MONTHS[3:]) * 100,
                     car_share_AprDec_pct=S(df=CY, years=y, month=MONTHS[3:], counterparty="Car, pick-up truck or van") / S(df=CY, years=y, month=MONTHS[3:]) * 100))
emit("12b. Cyclists: counterparty shares of Apr-Dec admissions by year (coding-shift check)", pd.DataFrame(rows), dp=1)
# monthly cyclists 2019 / 2020 / 2021 by key counterparty
rows = []
for m in MONTHS:
    r = dict(month=m[:3])
    for lab, cp in [("noncoll", "Non-collision transport accident"), ("car", "Car, pick-up truck or van")]:
        for y in (2019, 2020, 2021):
            r[f"{lab}_{y}"] = int(S(df=CY, years=y, month=m, counterparty=cp))
    rows.append(r)
emit("12c. Cyclists by month: non-collision and car-collision admissions, 2019-21", pd.DataFrame(rows), dp=0)

# ================================================================== 13. cyclist length of stay by counterparty, 2019 vs 2020
def los_cut(df, years, months=None, **flt):
    d = df[df.year.isin(years)]
    if months:
        d = d[d.month.isin(months)]
    for k, v in flt.items():
        d = d[d[k].isin(v if isinstance(v, (list, tuple, set)) else [v])]
    h = float(d.hosp.sum())
    return (float(d.bed_surv.sum()) / h if h else np.nan), h


for lab, ms in [("whole year", None), ("Apr-Dec", MONTHS[3:])]:
    rows = []
    for cp in CP_ORDER + ["ALL"]:
        f = {} if cp == "ALL" else {"counterparty": cp}
        s19, h19 = los_cut(CY, [2019], ms, **f); s20, h20 = los_cut(CY, [2020], ms, **f)
        rows.append(dict(counterparty=CP_SHORT.get(cp, cp), n_2019=dag(h19), stay_2019=s19, n_2020=dag(h20), stay_2020=s20, diff_days=s20 - s19, pct_diff=pct(s20, s19)))
    emit(f"13. Cyclist survivors' stay (days) by counterparty, 2019 vs 2020, {lab}", pd.DataFrame(rows), dp=1, csv=f"c13_los_{lab.replace(' ', '_').replace('-', '')}.csv")
    # mix vs within decomposition
    mix = within = 0.0
    sT19, hT19 = los_cut(CY, [2019], ms); sT20, hT20 = los_cut(CY, [2020], ms)
    for cp in CP_ORDER:
        s19, h19 = los_cut(CY, [2019], ms, counterparty=cp); s20, h20 = los_cut(CY, [2020], ms, counterparty=cp)
        if h19 == 0 or h20 == 0:
            continue
        w19, w20 = h19 / hT19, h20 / hT20
        mix += (w20 - w19) * s19; within += w20 * (s20 - s19)
    emit(f"13b. Decomposition of the change in mean stay, {lab}", pd.DataFrame([dict(stay_2019=sT19, stay_2020=sT20, total_change=sT20 - sT19, from_counterparty_mix=mix,
         from_within_counterparty_stay=within)]), dp=2)
rows = []
for a in AGES:
    s19, h19 = los_cut(CY, [2019], MONTHS[3:], age_group=a); s20, h20 = los_cut(CY, [2020], MONTHS[3:], age_group=a)
    rows.append(dict(age=a, n_2019=dag(h19), stay_2019=s19, n_2020=dag(h20), stay_2020=s20, diff_days=s20 - s19))
emit("13c. Cyclist survivors' stay (days) by age band, Apr-Dec 2019 vs 2020", pd.DataFrame(rows), dp=1)

# ================================================================== 14. single-vehicle share, car drivers and motorcyclists
SV = ["Non-collision transport accident", "Fixed or stationary object"]
rows = []
for ru in ["Car driver", "Motorcyclist", "Pedal cyclist"]:
    for lab, ms in [("Apr-Dec", MONTHS[3:]), ("April", ["April"])]:
        for y in [2017, 2018, 2019, 2020, 2021]:
            tot_ = S(years=y, month=ms, road_user=ru); sv = S(years=y, month=ms, road_user=ru, counterparty=SV)
            ou = S(years=y, month=ms, road_user=ru, counterparty="Other and unspecified transport accidents")
            lo, hi = wilson(sv, tot_)
            rows.append(dict(road_user=ru, window=lab, year=y, total=dag(tot_), single_vehicle=dag(sv), sv_share_pct=sv / tot_ * 100, ci_lo=lo * 100, ci_hi=hi * 100,
                             multi_vehicle=int(tot_ - sv - ou - S(years=y, month=ms, road_user=ru, counterparty="Not applicable")),
                             other_unspec_share_pct=ou / tot_ * 100, sv_share_excl_other_pct=sv / (tot_ - ou) * 100))
t14 = pd.DataFrame(rows)
emit("14. Single-vehicle (non-collision + fixed object) share of admissions, by year", t14, dp=1, csv="c14_single_vehicle.csv",
     note="multi_vehicle = collision with a car, heavy vehicle, motorbike, cyclist, pedestrian, other vehicle or train (excludes 'Other & unspecified' and 'Not applicable').")
rows = []
for ru in ["Car driver", "Motorcyclist", "Pedal cyclist"]:
    for lab, ms in [("Apr-Dec", MONTHS[3:]), ("April", ["April"])]:
        t19, t20 = S(years=2019, month=ms, road_user=ru), S(years=2020, month=ms, road_user=ru)
        s19, s20 = S(years=2019, month=ms, road_user=ru, counterparty=SV), S(years=2020, month=ms, road_user=ru, counterparty=SV)
        o19, o20 = [S(years=y, month=ms, road_user=ru, counterparty=["Other and unspecified transport accidents", "Not applicable"]) for y in (2019, 2020)]
        m19, m20 = t19 - s19 - o19, t20 - s20 - o20
        rows.append(dict(road_user=ru, window=lab, total_2019=int(t19), total_2020=int(t20), total_chg_pct=pct(t20, t19), sv_2019=int(s19), sv_2020=int(s20), sv_chg_pct=pct(s20, s19),
                         multi_2019=int(m19), multi_2020=int(m20), multi_chg_pct=pct(m20, m19), sv_share_2019=s19 / t19 * 100, sv_share_2020=s20 / t20 * 100,
                         dpp=(s20 / t20 - s19 / t19) * 100, p=two_prop_p(s20, t20, s19, t19)))
emit("14b. Apr-Dec (and April) 2019 vs 2020: single-vehicle and multi-vehicle counts and shares", pd.DataFrame(rows), dp=1, dps={"p": 4}, csv="c14_sv_2019_2020.csv")

# ================================================================== A. re-derivation of 'own analysis' numbers in the chapter files
def claim(file, text, theirs, ours, dp=1, tol=None, unit="", note=""):
    """status: confirmed = matches at the file's rounding; rounding = off by under one last-digit unit; CORRECTED = further off"""
    tol = (0.5 * 10 ** (-dp) + 1e-9) if tol is None else tol
    d = abs(theirs - ours)
    status = "confirmed" if d <= tol else ("confirmed (rounds differently)" if d <= 2 * tol else "CORRECTED")
    CLAIMS.append(dict(file=file, claim=text, theirs=f"{theirs:,.{dp}f}{unit}", ours=f"{ours:,.{dp}f}{unit}", status=status, note=note))
    if status != "confirmed":
        print("  ** DIFF:", status, file, text, theirs, ours)


C1, C2, C3, C4 = "ch1", "ch2", "ch3", "ch4"
# ---- ch1
claim(C1, "Admissions 2011", 34033, hy[2011], 0); claim(C1, "Admissions 2021", 39505, hy[2021], 0)
claim(C1, "Admissions change 2011->21 (%)", 16.1, pct(hy[2021], hy[2011]), 1)
claim(C1, "Population 2011", 22340024, pop[(2011, "All ages")], 0); claim(C1, "Population 2021", 25685412, pop[(2021, "All ages")], 0)
claim(C1, "Population change (%)", 15.0, pct(pop[(2021, "All ages")], pop[(2011, "All ages")]), 1)
claim(C1, "Crude rate 2011 per 100k", 152.3, hy[2011] / pop[(2011, "All ages")] * 1e5, 1); claim(C1, "Crude rate 2021 per 100k", 153.8, hy[2021] / pop[(2021, "All ages")] * 1e5, 1)
claim(C1, "Rate change (%)", 1.0, pct(hy[2021] / pop[(2021, "All ages")], hy[2011] / pop[(2011, "All ages")]), 1)
claim(C1, "Road deaths 2011 / 2021 (ARDD)", 1277, ardd_deaths[2011], 0); claim(C1, "Road deaths 2021 (ARDD)", 1130, ardd_deaths[2021], 0)
claim(C1, "Deaths change (%)", -11.5, pct(ardd_deaths[2021], ardd_deaths[2011]), 1)
claim(C1, "Deaths per 100k 2011", 5.72, ardd_deaths[2011] / pop[(2011, "All ages")] * 1e5, 2); claim(C1, "Deaths per 100k 2021", 4.40, ardd_deaths[2021] / pop[(2021, "All ages")] * 1e5, 2)
claim(C1, "Deaths per 100k change (%)", -23, pct(ardd_deaths[2021] / pop[(2021, "All ages")], ardd_deaths[2011] / pop[(2011, "All ages")]), 0)
claim(C1, "Admissions per death 2011", 26.7, hy[2011] / ardd_deaths[2011], 1); claim(C1, "Admissions per death 2021", 35.0, hy[2021] / ardd_deaths[2021], 1)
claim(C1, "Admissions per death change (%)", 31, pct(hy[2021] / ardd_deaths[2021], hy[2011] / ardd_deaths[2011]), 0)
claim(C1, "ln(1.161) / ln(1.150) share of log-rise from population (%)", 93, math.log(pop[(2021, 'All ages')] / pop[(2011, 'All ages')]) / math.log(hy[2021] / hy[2011]) * 100, 0,
      note="their ln figures 0.149 and 0.139")
claim(C1, "Rate 2016", 161.1, hy[2016] / pop[(2016, "All ages")] * 1e5, 1)
rt = {y: hy[y] / pop[(y, "All ages")] * 1e5 for y in YEARS}
claim(C1, "Rate 2017-19 range, low (157)", 157, min(rt[2017], rt[2018], rt[2019]), 0, note=f"2017-19 rates {rt[2017]:.1f}, {rt[2018]:.1f}, {rt[2019]:.1f}")
claim(C1, "Rate 2017-19 range, high (160)", 160, max(rt[2017], rt[2018], rt[2019]), 0)
claim(C1, "Rate 2020", 148.0, rt[2020], 1)
for ru, th in [("Pedal cyclist", 51), ("Car driver", 22), ("Motorcyclist", 17), ("Car passenger", -7), ("Pedestrian", -15)]:
    claim(C1, f"{ru} admissions change 2011->21 (%)", th, pct(S(years=2021, road_user=ru), S(years=2011, road_user=ru)), 0)
for s_, th in [("Qld", 65), ("Tas", 63), ("NT", 56), ("NSW", -15)]:
    claim(C1, f"{s_} admissions change 2011->21 (%), state workbook", th, pct(sa[s_][2021], sa[s_][2011]), 0)
claim(C1, "All in-hospital deaths 2011", 261, S("died", years=2011), 0); claim(C1, "All in-hospital deaths 2019", 194, S("died", years=2019), 0)
exp_ = 5.72e-5 * pop[(2021, "All ages")]
claim(C1, "Expected deaths 2021 at 2011 rate", 1469, exp_, 0); claim(C1, "Deaths avoided vs expected", 339, exp_ - ardd_deaths[2021], 0)
claim(C1, "339 as % of 2021 admissions", 1, (exp_ - ardd_deaths[2021]) / hy[2021] * 100, 0)
claim(C1, "Share of population aged 65+, 2011 (ERP; file quotes Census 14%)", 14, (pop[(2011, '65-74')] + pop[(2011, '75+')]) / pop[(2011, 'All ages')] * 100, 0, note="file cites Census, not our data")
claim(C1, "Share of population aged 65+, 2021 (ERP; file quotes Census 17%)", 17, (pop[(2021, '65-74')] + pop[(2021, '75+')]) / pop[(2021, 'All ages')] * 100, 0, note="file cites Census, not our data")
# ---- ch2
cyc = lambda a, ys: avg(years=ys, road_user="Pedal cyclist", age_group=a)
for a, x1, x2, pc, pp in [("65-74", 281.0, 669.0, 138, 78), ("75+", 98.7, 238.7, 142, 92)]:
    p1 = np.mean([pop[(y, a)] for y in P1]); p2 = np.mean([pop[(y, a)] for y in P2])
    claim(C2, f"Cyclists {a} avg 2011-13", x1, cyc(a, P1), 1); claim(C2, f"Cyclists {a} avg 2019-21", x2, cyc(a, P2), 1)
    claim(C2, f"Cyclists {a} count change (%)", pc, pct(cyc(a, P2), cyc(a, P1)), 0)
    claim(C2, f"Cyclists {a} per-person change (%)", pp, pct(cyc(a, P2) / p2, cyc(a, P1) / p1), 0)
c65_1, c65_2 = cyc(["65-74", "75+"], P1), cyc(["65-74", "75+"], P2)
pp1 = np.mean([pop[(y, '65-74')] + pop[(y, '75+')] for y in P1]); pp2 = np.mean([pop[(y, '65-74')] + pop[(y, '75+')] for y in P2])
claim(C2, "Cyclists 65+ avg 2011-13", 379.7, c65_1, 1); claim(C2, "Cyclists 65+ avg 2019-21", 907.7, c65_2, 1)
claim(C2, "Cyclists 65+ count change (%)", 139, pct(c65_2, c65_1), 0); claim(C2, "Cyclists 65+ multiple (x)", 2.39, c65_2 / c65_1, 2)
claim(C2, "Cyclists 65+ per-person change (%)", 84, pct(c65_2 / pp2, c65_1 / pp1), 0)
claim(C2, "65+ population 2011-13 (m)", 3.21, pp1 / 1e6, 2); claim(C2, "65+ population 2019-21 (m)", 4.18, pp2 / 1e6, 2)
claim(C2, "65+ population change (%)", 30, pct(pp2, pp1), 0)
claim(C2, "Population's share of the rise in cyclist 65+ count (%)", 30, math.log(pp2 / pp1) / math.log(c65_2 / c65_1) * 100, 0, note="log-share; their 'about 30%'")
for ru, a_, x1, x2, pc, pp in [("Pedal cyclist", "40-64", 2230, 3240, 45, 34.5)]:
    p1 = np.mean([pop[(y, a_)] for y in P1]); p2 = np.mean([pop[(y, a_)] for y in P2])
    claim(C2, "Cyclists 40-64 avg 2011-13", x1, avg(years=P1, road_user=ru, age_group=a_), 0, tol=5); claim(C2, "Cyclists 40-64 avg 2019-21", x2, avg(years=P2, road_user=ru, age_group=a_), 0, tol=5)
    claim(C2, "Cyclists 40-64 count change (%)", pc, pct(avg(years=P2, road_user=ru, age_group=a_), avg(years=P1, road_user=ru, age_group=a_)), 0)
    claim(C2, "Cyclists 40-64 per-person change (%)", pp, pct(avg(years=P2, road_user=ru, age_group=a_) / p2, avg(years=P1, road_user=ru, age_group=a_) / p1), 1)
for a_, th in [("17-25", -1), ("26-39", 1)]:
    p1 = np.mean([pop[(y, a_)] for y in P1]); p2 = np.mean([pop[(y, a_)] for y in P2])
    claim(C2, f"Cyclists {a_} per-person change (%)", th, pct(avg(years=P2, road_user="Pedal cyclist", age_group=a_) / p2, avg(years=P1, road_user="Pedal cyclist", age_group=a_) / p1), 0)
for ru, a_, x1, x2 in [("Motorcyclist", "65-74", 177, 388), ("Motorcyclist", "75+", 52, 106), ("Car driver", "65-74", 849, 1110), ("Car driver", "75+", 923, 1242),
                       ("Pedestrian", "65-74", 228, 253), ("Pedestrian", "75+", 352, 288)]:
    claim(C2, f"{ru} {a_} avg 2011-13", x1, avg(years=P1, road_user=ru, age_group=a_), 0, tol=1); claim(C2, f"{ru} {a_} avg 2019-21", x2, avg(years=P2, road_user=ru, age_group=a_), 0, tol=1)
for ru, a_, pc, pp in [("Motorcyclist", "65-74", 119, 64), ("Motorcyclist", "75+", 105, 62), ("Car driver", "65-74", None, -2), ("Car driver", "75+", None, 7),
                       ("Pedestrian", "65-74", None, -17), ("Pedestrian", "75+", None, -35)]:
    p1 = np.mean([pop[(y, a_)] for y in P1]); p2 = np.mean([pop[(y, a_)] for y in P2])
    v1, v2 = avg(years=P1, road_user=ru, age_group=a_), avg(years=P2, road_user=ru, age_group=a_)
    if pc is not None:
        claim(C2, f"{ru} {a_} count change (%)", pc, pct(v2, v1), 0)
    claim(C2, f"{ru} {a_} per-person change (%)", pp, pct(v2 / p2, v1 / p1), 0)
cy = {y: S(years=y, road_user="Pedal cyclist") for y in YEARS}
claim(C2, "Cyclists 65-74 2011", 240, S(years=2011, road_user="Pedal cyclist", age_group="65-74"), 0)
claim(C2, "Cyclists 65-74 2019", 565, S(years=2019, road_user="Pedal cyclist", age_group="65-74"), 0)
claim(C2, "Cyclists 65-74 2021", 749, S(years=2021, road_user="Pedal cyclist", age_group="65-74"), 0)
claim(C2, "Cyclists 75+ 2011", 87, S(years=2011, road_user="Pedal cyclist", age_group="75+"), 0)
claim(C2, "Cyclists 75+ 2019", 178, S(years=2019, road_user="Pedal cyclist", age_group="75+"), 0)
claim(C2, "Cyclists 75+ 2021", 285, S(years=2021, road_user="Pedal cyclist", age_group="75+"), 0)
claim(C2, "All-age cyclist admissions change 2011->21 (%)", 51, pct(cy[2021], cy[2011]), 0)
c65 = lambda y: S(years=y, road_user="Pedal cyclist", age_group=["65-74", "75+"])
claim(C2, "Cyclists 65+ share of cyclist admissions 2011 (%)", 6.1, c65(2011) / cy[2011] * 100, 1); claim(C2, "Cyclists 65+ share 2021 (%)", 12.7, c65(2021) / cy[2021] * 100, 1)
claim(C2, "Cyclists 65+ count 2011", 327, c65(2011), 0); claim(C2, "Cyclists 65+ count 2021", 1034, c65(2021), 0)
v74 = lambda y: S(years=y, road_user="Pedal cyclist", age_group="65-74"); v75 = lambda y: S(years=y, road_user="Pedal cyclist", age_group="75+")
claim(C2, "65-74 rise 2011->2019 (count)", 325, v74(2019) - v74(2011), 0); claim(C2, "65-74 rise 2011->2021 (count)", 509, v74(2021) - v74(2011), 0)
claim(C2, "65-74: share of rise before 2020 (%)", 64, (v74(2019) - v74(2011)) / (v74(2021) - v74(2011)) * 100, 0)
claim(C2, "75+ rise 2019->2021 (count)", 107, v75(2021) - v75(2019), 0); claim(C2, "75+ rise 2011->2021 (count)", 198, v75(2021) - v75(2011), 0)
claim(C2, "75+: share of rise in 2020-21 (%)", 54, (v75(2021) - v75(2019)) / (v75(2021) - v75(2011)) * 100, 0)
st_ = [S("bed_surv", years=y, road_user="Pedal cyclist", age_group=["65-74", "75+"]) / c65(y) for y in range(2016, 2022)]
claim(C2, "Older-cyclist stay, lowest year 2016-21 (days)", 5.5, min(st_), 1, note="all years: " + ", ".join(f"{x:.1f}" for x in st_)); claim(C2, "Older-cyclist stay, highest year 2016-21 (days)", 6.5, max(st_), 1)
f65 = GROUPS["Cyclists 65+"]
nc = lambda ys, cp, flt=f65: S(years=ys, counterparty=cp, **flt)
claim(C2, "Cyclists 65+ no-collision 2011 (count)", 147, nc(2011, "Non-collision transport accident"), 0); claim(C2, "Cyclists 65+ no-collision 2021 (count)", 452, nc(2021, "Non-collision transport accident"), 0)
claim(C2, "Cyclists 65+ no-collision share 2011 (%)", 45, nc(2011, "Non-collision transport accident") / c65(2011) * 100, 0)
claim(C2, "Cyclists 65+ no-collision share 2021 (%)", 44, nc(2021, "Non-collision transport accident") / c65(2021) * 100, 0)
claim(C2, "Cyclists 65+ car counterparty 2011 (count)", 74, nc(2011, "Car, pick-up truck or van"), 0); claim(C2, "Cyclists 65+ car counterparty 2021 (count)", 216, nc(2021, "Car, pick-up truck or van"), 0)
claim(C2, "Cyclists 65+ car share 2011 (%)", 23, nc(2011, "Car, pick-up truck or van") / c65(2011) * 100, 0); claim(C2, "Cyclists 65+ car share 2021 (%)", 21, nc(2021, "Car, pick-up truck or van") / c65(2021) * 100, 0)
fx1, fx2 = avg(years=P1, counterparty="Fixed or stationary object", **f65), avg(years=P2, counterparty="Fixed or stationary object", **f65)
cc1, cc2 = avg(years=P1, counterparty="Pedal cycle", **f65), avg(years=P2, counterparty="Pedal cycle", **f65)
claim(C2, "Cyclists 65+ fixed-object per year 2011-13", 20, fx1, 0); claim(C2, "Cyclists 65+ fixed-object per year 2019-21", 65, fx2, 0); claim(C2, "Fixed-object change (%)", 225, pct(fx2, fx1), 0)
claim(C2, "Cyclists 65+ cyclist-cyclist per year 2011-13", 21, cc1, 0); claim(C2, "Cyclists 65+ cyclist-cyclist per year 2019-21", 66, cc2, 0); claim(C2, "Cyclist-cyclist change (%)", 216, pct(cc2, cc1), 0)
hv2 = avg(years=P2, counterparty="Heavy transport vehicle or bus", **f65); hv1 = avg(years=P1, counterparty="Heavy transport vehicle or bus", **f65)
claim(C2, "Cyclists 65+ heavy vehicle per year (2019-21)", 8.7, hv2, 1, note=f"2011-13: {hv1:.1f}")
tot1, tot2 = avg(years=P1, **f65), avg(years=P2, **f65)
for lab, cp, a_, b_ in [("no-collision", "Non-collision transport accident", 45, 44), ("car", "Car, pick-up truck or van", 23, 21), ("fixed object", "Fixed or stationary object", 6, 7), ("cyclist-cyclist", "Pedal cycle", 5, 8)]:
    claim(C2, f"Cyclists 65+ {lab} share, first period (%) (ch2 s6 item 1)", a_, avg(years=P1, counterparty=cp, **f65) / tot1 * 100, 0, note="3-yr average basis")
    claim(C2, f"Cyclists 65+ {lab} share, later period (%) (ch2 s6 item 1)", b_, avg(years=P2, counterparty=cp, **f65) / tot2 * 100, 0, note="3-yr average basis")
for lab, cp, a_, b_ in [("no-collision", "Non-collision transport accident", 45, 44), ("car", "Car, pick-up truck or van", 23, 21), ("fixed object", "Fixed or stationary object", 6, 7), ("cyclist-cyclist", "Pedal cycle", 5, 8)]:
    claim(C2, f"Cyclists 65+ {lab} share 2011 (%) (single-year basis)", a_, nc(2011, cp) / c65(2011) * 100, 0, note="2011 vs 2021")
    claim(C2, f"Cyclists 65+ {lab} share 2021 (%) (single-year basis)", b_, nc(2021, cp) / c65(2021) * 100, 0, note="2011 vs 2021")
for lab, ag in [("Regional", "Regional"), ("Major Cities", "Major Cities")]:
    th = 106 if lab == "Regional" else 155
    claim(C2, f"Cyclists 65+ {lab} count change (%)", th, pct(avg(years=P2, remoteness=ag, **f65), avg(years=P1, remoteness=ag, **f65)), 0)
for lab, th in [("Female", 156), ("Male", 135)]:
    claim(C2, f"Cyclists 65+ {lab} count change (%)", th, pct(avg(years=P2, sex=lab, **f65), avg(years=P1, sex=lab, **f65)), 0)
fm = GROUPS["Motorcyclists 65+"]
mt1, mt2 = avg(years=P1, **fm), avg(years=P2, **fm)
claim(C2, "Motorcyclists 65+ no-collision share, 2011-13 (%)", 40, avg(years=P1, counterparty="Non-collision transport accident", **fm) / mt1 * 100, 0)
claim(C2, "Motorcyclists 65+ no-collision share, 2019-21 (%)", 44, avg(years=P2, counterparty="Non-collision transport accident", **fm) / mt2 * 100, 0)
claim(C2, "Motorcyclists 65+ car-involved share, 2011-13 (%)", 29, avg(years=P1, counterparty="Car, pick-up truck or van", **fm) / mt1 * 100, 0)
claim(C2, "Motorcyclists 65+ car-involved share, 2019-21 (%)", 29, avg(years=P2, counterparty="Car, pick-up truck or van", **fm) / mt2 * 100, 0)
for lab, th in [("Regional", 123), ("Major Cities", 118)]:
    claim(C2, f"Motorcyclists 65+ {lab} count change (%)", th, pct(avg(years=P2, remoteness=lab, **fm), avg(years=P1, remoteness=lab, **fm)), 0)
claim(C2, "Cyclists 40-64 added admissions per year (about 1,000)", 1000, avg(years=P2, road_user="Pedal cyclist", age_group="40-64") - avg(years=P1, road_user="Pedal cyclist", age_group="40-64"), 0, tol=50)
claim(C2, "Cyclists 65+ added admissions per year (about 530)", 530, tot2 - tot1, 0, tol=15)
# ---- ch3
D3 = b[b.year.between(2011, 2019)]
ped_c, ped_d = dgrp(D3, road_user="Pedestrian"); all_c, all_d = dgrp(D3)
claim(C3, "Pedestrian cases 2011-19", 24633, ped_c, 0); claim(C3, "All road users cases 2011-19", 335454, all_c, 0)
claim(C3, "Pedestrian in-hospital deaths 2011-19", 538, ped_d, 0); claim(C3, "All in-hospital deaths 2011-19", 2041, all_d, 0)
claim(C3, "Pedestrian share of admissions (cases, %)", 7.3, ped_c / all_c * 100, 1); claim(C3, "Pedestrian share of in-hospital deaths (%)", 26.4, ped_d / all_d * 100, 1)
claim(C3, "Pedestrian share of bed days 2016-21 (%)", 13.1, S("bed_surv", df=L, road_user="Pedestrian") / S("bed_surv", df=L) * 100, 1)
claim(C3, "Pedestrian share of admissions 2016-21 (%)", 6.5, S("hosp", df=L, road_user="Pedestrian") / S("hosp", df=L) * 100, 1)
claim(C3, "Pedestrian deaths per 1,000 admitted", 21.8, ped_d / ped_c * 1000, 1); claim(C3, "All road users deaths per 1,000 admitted", 6.1, all_d / all_c * 1000, 1)
p75c, p75d = dgrp(D3, road_user="Pedestrian", age_group="75+"); a75c, a75d = dgrp(D3, age_group="75+")
claim(C3, "Pedestrians 75+ deaths", 205, p75d, 0); claim(C3, "Pedestrians 75+ cases", 3344, p75c, 0)
claim(C3, "Pedestrians 75+ deaths per 1,000", 61.3, p75d / p75c * 1000, 1); claim(C3, "All road users 75+ deaths per 1,000", 28.1, a75d / a75c * 1000, 1)
claim(C3, "Pedestrians 75+ stay (days)", 19.2, los(L, road_user="Pedestrian", age_group="75+")[0], 1); claim(C3, "All road users 75+ stay (days)", 11.1, los(L, age_group="75+")[0], 1)
p65c, p65d = dgrp(D3, road_user="Pedestrian", age_group=["65-74", "75+"])
claim(C3, "Pedestrians 65+ share of pedestrian admissions (%)", 23.2, p65c / ped_c * 100, 1); claim(C3, "Pedestrians 65+ share of pedestrian deaths (%)", 51.7, p65d / ped_d * 100, 1)
for a_, th in [("0-7", 2.4), ("8-16", 2.0), ("17-25", 3.4), ("26-39", 3.1), ("40-64", 3.8), ("65-74", 3.1), ("75+", 2.2)]:
    pc_, pd_ = dgrp(D3, road_user="Pedestrian", age_group=a_); ac_, ad_ = dgrp(D3, age_group=a_)
    claim(C3, f"Pedestrian penalty (ped rate / all-user rate) {a_}", th, (pd_ / pc_) / (ad_ / ac_), 1)
for a_, th in [("40-64", 17.7), ("65-74", 30.8)]:
    pc_, pd_ = dgrp(D3, road_user="Pedestrian", age_group=a_)
    claim(C3, f"Pedestrians {a_} deaths per 1,000", th, pd_ / pc_ * 1000, 1)
pv = {y: S(years=y, road_user="Pedestrian") for y in YEARS}
for y, th in [(2011, 2754), (2016, 2743), (2017, 2714), (2019, 2713), (2020, 2103), (2021, 2334)]:
    claim(C3, f"Pedestrian admissions {y}", th, pv[y], 0)
claim(C3, "Pedestrian admissions 2011->2019 (%)", -1.5, pct(pv[2019], pv[2011]), 1); claim(C3, "Pedestrian admissions 2011->2021 (%)", -15, pct(pv[2021], pv[2011]), 0)
claim(C3, "All road users 2021 vs 2019 (%)", -0.9, pct(hy[2021], hy[2019]), 1)
for y, th in [(2011, 355), (2019, 346), (2021, 278)]:
    claim(C3, f"Pedestrians 75+ admissions {y}", th, S(years=y, road_user="Pedestrian", age_group="75+"), 0)
claim(C3, "75+ population 2011-13 (m)", 1.44, np.mean([pop[(y, '75+')] for y in P1]) / 1e6, 2); claim(C3, "75+ population 2019-21 (m)", 1.81, np.mean([pop[(y, '75+')] for y in P2]) / 1e6, 2)
claim(C3, "75+ population growth (%)", 26, pct(np.mean([pop[(y, '75+')] for y in P2]), np.mean([pop[(y, '75+')] for y in P1])), 0)
for lab, ys, th75, th4064 in [("2011-13", [2011, 2012, 2013], 70.4, 17.3), ("2014-16", [2014, 2015, 2016], 55.0, 22.9), ("2017-19", [2017, 2018, 2019], 58.4, 13.1)]:
    n, d = dgrp(b[b.year.isin(ys)], road_user="Pedestrian", age_group="75+"); claim(C3, f"Pedestrians 75+ deaths per 1,000, {lab}", th75, d / n * 1000, 1)
    n, d = dgrp(b[b.year.isin(ys)], road_user="Pedestrian", age_group="40-64"); claim(C3, f"Pedestrians 40-64 deaths per 1,000, {lab}", th4064, d / n * 1000, 1)
for y, th in [(2011, 24.1), (2019, 18.1)]:
    n, d = dgrp(b[b.year == y], road_user="Pedestrian"); claim(C3, f"Pedestrians all-age deaths per 1,000, {y}", th, d / n * 1000, 1)
for y in (2011, 2019):
    print("  pedestrian deaths in hospital", y, S("died", years=y, road_user="Pedestrian"))
for sx, th, tn, td in [("Male", 83.1, 1624, 135), ("Female", 40.7, 1720, 70)]:
    n, d = dgrp(D3, road_user="Pedestrian", age_group="75+", sex=sx)
    claim(C3, f"Pedestrians 75+ {sx} cases", tn, n, 0); claim(C3, f"Pedestrians 75+ {sx} deaths", td, d, 0); claim(C3, f"Pedestrians 75+ {sx} deaths per 1,000", th, d / n * 1000, 1)
claim(C3, "Pedestrian 75+ / 40-64 death-rate ratio", 3.5, (p75d / p75c) / (dgrp(D3, road_user="Pedestrian", age_group="40-64")[1] / dgrp(D3, road_user="Pedestrian", age_group="40-64")[0]), 1)
claim(C3, "All road users 75+ / 40-64 death-rate ratio", 6.1, (a75d / a75c) / (dgrp(D3, age_group="40-64")[1] / dgrp(D3, age_group="40-64")[0]), 1)
for rem, th in [("Major Cities", 21.8), ("Regional", 19.6), ("Remote", 11.2)]:
    n, d = dgrp(D3, road_user="Pedestrian", remoteness=rem); claim(C3, f"Pedestrian deaths per 1,000, {rem}", th, d / n * 1000, 1)
for a_, th in [("0-7", 4.2), ("40-64", 11.9), ("65-74", 15.6), ("75+", 19.2)]:
    claim(C3, f"Pedestrian survivors' stay {a_} (days)", th, los(L, road_user="Pedestrian", age_group=a_)[0], 1)
n, d = dgrp(D3, road_user="Pedestrian", counterparty="Heavy transport vehicle or bus"); claim(C3, "Pedestrian x heavy vehicle/bus cases", 1081, n, 0); claim(C3, "... deaths", 57, d, 0); claim(C3, "... per 1,000", 52.7, d / n * 1000, 1)
n, d = dgrp(D3, road_user="Pedestrian", counterparty="Car, pick-up truck or van"); claim(C3, "Pedestrian x car cases", 21583, n, 0); claim(C3, "... deaths", 442, d, 0); claim(C3, "... per 1,000", 20.5, d / n * 1000, 1)
n, d = dgrp(D3, road_user="Pedestrian", counterparty="Train"); claim(C3, "Pedestrian x train deaths", 14, d, 0); claim(C3, "Pedestrian x train per 1,000", 125, d / n * 1000, 0, note=f"cases {int(n)}")
n, d = dgrp(D3, road_user="Pedestrian", counterparty="Heavy transport vehicle or bus", age_group="75+"); claim(C3, "Ped 75+ x heavy vehicle cases", 122, n, 0); claim(C3, "... deaths", 18, d, 0); claim(C3, "... per 1,000", 147.5, d / n * 1000, 1)
n, d = dgrp(D3, road_user="Pedestrian", counterparty="Car, pick-up truck or van", age_group="75+"); claim(C3, "Ped 75+ x car cases", 2972, n, 0); claim(C3, "... deaths", 176, d, 0); claim(C3, "... per 1,000", 59.2, d / n * 1000, 1)
claim(C3, "Ped 75+ car share of admissions (%)", 89, n / p75c * 100, 0); claim(C3, "Ped 75+ car share of in-hospital deaths (%)", 86, d / p75d * 100, 0)
s_, h_ = los(L, road_user="Pedestrian", age_group="75+", counterparty="Heavy transport vehicle or bus"); claim(C3, "Ped 75+ x heavy vehicle stay (days)", 26.9, s_, 1); claim(C3, "... survivors", 60, h_, 0)
s_, h_ = los(L, road_user="Pedestrian", age_group="75+", counterparty="Car, pick-up truck or van"); claim(C3, "Ped 75+ x car stay (days)", 19.3, s_, 1); claim(C3, "... survivors", 1660, h_, 0)
hvt_c, hvt_d = dgrp(D3, road_user="Pedestrian", counterparty=["Heavy transport vehicle or bus", "Train"])
claim(C3, "Pedestrian deaths after heavy vehicle/bus or train", 71, hvt_d, 0); claim(C3, "... as % of pedestrian deaths", 13, hvt_d / ped_d * 100, 0); claim(C3, "... as % of pedestrian admissions", 4.8, hvt_c / ped_c * 100, 1)
# ARDD-based claims in ch3
pa = ardd19[ardd19["Road User"] == "Pedestrian"].copy()
claim(C3, "ARDD pedestrian deaths 2011-19", 1505, len(pa), 0); claim(C3, "ARDD all road deaths 2011-19", 10957, len(ardd19), 0)
claim(C3, "Pedestrians % of ARDD deaths", 13.7, len(pa) / len(ardd19) * 100, 1)
claim(C3, "In-hospital deaths as % of ARDD, pedestrians", 36, ped_d / len(pa) * 100, 0); claim(C3, "... all road users", 19, all_d / len(ardd19) * 100, 0)
for lab, bag, aag, ths in [("75+", ["75+"], ["75_or_older"], (54, 43, 377, 1379)), ("40-64", ["40-64"], ["40_to_64"], (26, 15, 423, None))]:
    ap = int(((ardd19["Road User"] == "Pedestrian") & ardd19["Age Group"].isin(aag)).sum()); aa = int(ardd19["Age Group"].isin(aag).sum())
    claim(C3, f"ARDD pedestrian deaths {lab}", ths[2], ap, 0)
    if ths[3]:
        claim(C3, f"ARDD all deaths {lab}", ths[3], aa, 0)
    claim(C3, f"In-hospital as % of ARDD, pedestrians {lab}", ths[0], S("died", years=range(2011, 2020), road_user="Pedestrian", age_group=bag) / ap * 100, 0)
    claim(C3, f"In-hospital as % of ARDD, all users {lab}", ths[1], S("died", years=range(2011, 2020), age_group=bag) / aa * 100, 0)
sl = pd.to_numeric(pa["Speed Limit"], errors="coerce")
known = sl[sl > 0]
claim(C3, "ARDD pedestrian deaths with a recorded speed limit", 1488, len(known), 0, note=f"rows non-numeric or -9: {len(pa) - len(known)}; '<40' text counts: {(pa['Speed Limit'].astype(str) == '<40').sum()}")
claim(C3, "... limit 60 or less (count)", 1013, int((known <= 60).sum()), 0); claim(C3, "... limit 60 or less (%)", 68, (known <= 60).mean() * 100, 0)
claim(C3, "... limit 50 or less (%)", 33, (known <= 50).mean() * 100, 0); claim(C3, "... limit 40 or less (%)", 5, (known <= 40).mean() * 100, 0)
pa75 = pa[pa["Age Group"] == "75_or_older"]; k75 = pd.to_numeric(pa75["Speed Limit"], errors="coerce"); k75 = k75[k75 > 0]
claim(C3, "ARDD pedestrian deaths 75+ with limit", 369, len(k75), 0); claim(C3, "75+: limit 60 or less (%)", 90, (k75 <= 60).mean() * 100, 0)
claim(C3, "75+: limit 50 or less (%)", 44, (k75 <= 50).mean() * 100, 0); claim(C3, "75+: limit 40 or less (%)", 6, (k75 <= 40).mean() * 100, 0)
rtp = pa["National Road Type"].str.title()
rtc = rtp.value_counts()
claim(C3, "Pedestrian deaths with a road type", 762, int(rtp.notna().sum()), 0, note="includes 'Undetermined' etc.: " + "; ".join(f"{k} {v}" for k, v in rtc.items()))
for k, th in [("Local Road", 207), ("Arterial Road", 210), ("National Or State Highway", 147), ("Collector Road", 97), ("Sub-Arterial Road", 92)]:
    claim(C3, f"Pedestrian deaths on {k}", th, int(rtc.get(k, 0)), 0)
rt75 = pa75["National Road Type"].str.title().value_counts()
claim(C3, "Pedestrian deaths 75+ with road type", 197, int(pa75["National Road Type"].notna().sum()), 0, note="; ".join(f"{k} {v}" for k, v in rt75.items()))
for k, th in [("Local Road", 70), ("Arterial Road", 57), ("Collector Road", 27), ("National Or State Highway", 24), ("Sub-Arterial Road", 17)]:
    claim(C3, f"Pedestrian deaths 75+ on {k}", th, int(rt75.get(k, 0)), 0)
claim(C3, "Pedestrian deaths at night (%)", 47, (pa["Time of day"] == "Night").mean() * 100, 0)
night75 = ((pa75["Time of day"] == "Night").sum()); claim(C3, "Pedestrian 75+ at night (count)", 69, night75, 0); claim(C3, "... of 377", 377, len(pa75), 0); claim(C3, "... %", 18, night75 / len(pa75) * 100, 0)
pa4064 = pa[pa["Age Group"] == "40_to_64"]; n4064 = (pa4064["Time of day"] == "Night").sum()
claim(C3, "Pedestrian 40-64 at night (count)", 254, n4064, 0); claim(C3, "... of 423", 423, len(pa4064), 0); claim(C3, "... %", 60, n4064 / len(pa4064) * 100, 0)
hv_flag = (pa["Bus Involvement"] == "Yes") | (pa["Heavy Rigid Truck Involvement"] == "Yes") | (pa["Articulated Truck Involvement"] == "Yes")
claim(C3, "ARDD pedestrian deaths involving bus/rigid/articulated truck", 244, int(hv_flag.sum()), 0); claim(C3, "... %", 16, hv_flag.mean() * 100, 0)
hv75 = ((pa75["Bus Involvement"] == "Yes") | (pa75["Heavy Rigid Truck Involvement"] == "Yes") | (pa75["Articulated Truck Involvement"] == "Yes"))
claim(C3, "... aged 75+ (count)", 50, int(hv75.sum()), 0); claim(C3, "... aged 75+ (%)", 13, hv75.mean() * 100, 0)
# ---- ch4
MON = lambda y, m, ru=None, df=None: S(df=df, years=y, month=m, **({} if ru is None else {"road_user": ru}))
claim(C4, "April 2019 admissions", 3488, MON(2019, "April"), 0); claim(C4, "April 2020 admissions", 2357, MON(2020, "April"), 0)
claim(C4, "April 2020 vs 2019 (%)", -32.4, pct(MON(2020, "April"), MON(2019, "April")), 1)
allmon = b.groupby(["year", "month"]).hosp.sum()
claim(C4, "April 2020 is the lowest of 132 months (rank)", 1, int((allmon <= allmon[(2020, "April")]).sum()), 0)
for ru, th in [("Pedestrian", -59.8), ("Car passenger", -52.7), ("Car driver", -42.9), ("Motorcyclist", -37.5), ("Pedal cyclist", 15.9)]:
    claim(C4, f"April 2020 vs 2019, {ru} (%)", th, pct(MON(2020, "April", ru), MON(2019, "April", ru)), 1)
claim(C4, "Cyclists April 2019", 667, MON(2019, "April", "Pedal cyclist"), 0); claim(C4, "Cyclists April 2020", 773, MON(2020, "April", "Pedal cyclist"), 0)
claim(C4, "Cyclists June 2020", 682, MON(2020, "June", "Pedal cyclist"), 0)
mx = max(S(years=range(2015, 2020), month="June", road_user="Pedal cyclist", df=None) for _ in [0])
jm = [MON(y, "June", "Pedal cyclist") for y in range(2015, 2020)]; claim(C4, "Cyclists June max 2015-19", 510, max(jm), 0)
allex = all(MON(2020, m, "Pedal cyclist") > max(MON(y, m, "Pedal cyclist") for y in range(2015, 2020)) for m in MONTHS[3:])
claim(C4, "Cyclists exceed 2015-19 max every month Apr-Dec 2020 (1=yes)", 1, int(allex), 0)
claim(C4, "Cyclists 2019 year", 7302, cy[2019], 0); claim(C4, "Cyclists 2020 year", 8332, cy[2020], 0); claim(C4, "Cyclists 2020 vs 2019 (%)", 14.1, pct(cy[2020], cy[2019]), 1)
claim(C4, "Cyclist trend projection for 2020 (2019 x (2019/2011)^(1/8))", 7584, cy[2019] * (cy[2019] / cy[2011]) ** (1 / 8), 0, tol=1,
      note="'(2019 x 3.9% a year)': 2011->2019 CAGR = " + f"{((cy[2019]/cy[2011])**(1/8)-1)*100:.2f}%")
# state half-years for cyclists
stc = pd.read_excel(STATE, sheet_name="raw", header=None, skiprows=2, usecols=range(7, 14), na_values=["n.p."])
stc.columns = ["year", "half", "cause", "road_user", "count", "bed", "state"]
stc = stc.dropna(subset=["year"]); stc = stc[(stc.road_user == "Pedal cyclist") & stc.year.isin([2019, 2020])]
sp = stc.groupby(["state", "half", "year"])["count"].sum(min_count=1).unstack("year")
for s_, th, a_, c_ in [("Vic", 40.5, 1010, 1419), ("Tas", 40.7, 54, 76), ("NSW", 24.6, None, None), ("Qld", 7.6, None, None), ("WA", 4.9, None, None)]:
    v = sp.loc[(s_, "Jul-Dec")]
    claim(C4, f"{s_} cyclists Jul-Dec 2020 vs 2019 (%)", th, pct(v[2020], v[2019]), 1, note=f"{int(v[2019])} -> {int(v[2020])}")
# Apr-Dec table
CYA = lambda y, cp=None, **f: S(df=CY, years=y, month=MONTHS[3:], **({} if cp is None else {"counterparty": cp}), **f)
claim(C4, "Cyclists Apr-Dec 2019", 5187, CYA(2019), 0); claim(C4, "Cyclists Apr-Dec 2020", 6425, CYA(2020), 0); claim(C4, "... change", 1238, CYA(2020) - CYA(2019), 0)
claim(C4, "... change (%)", 23.9, pct(CYA(2020), CYA(2019)), 1)
for lab, cp, a19, a20, ch, pc in [("non-collision", "Non-collision transport accident", 2164, 3025, 861, 39.8), ("other & unspecified", "Other and unspecified transport accidents", 1213, 1489, 276, 22.8),
                                   ("car", "Car, pick-up truck or van", 1131, 1198, 67, 5.9), ("another cyclist", "Pedal cycle", 274, 234, -40, -14.6)]:
    claim(C4, f"Cyclists Apr-Dec 2019, {lab}", a19, CYA(2019, cp), 0); claim(C4, f"Cyclists Apr-Dec 2020, {lab}", a20, CYA(2020, cp), 0)
    claim(C4, f"... change, {lab}", ch, CYA(2020, cp) - CYA(2019, cp), 0); claim(C4, f"... change (%), {lab}", pc, pct(CYA(2020, cp), CYA(2019, cp)), 1)
claim(C4, "Non-collision share of the rise (%)", 70, (CYA(2020, "Non-collision transport accident") - CYA(2019, "Non-collision transport accident")) / (CYA(2020) - CYA(2019)) * 100, 0)
ca = lambda y, cp: S(df=CY, years=y, month="April", counterparty=cp)
claim(C4, "Cyclists April car collisions 2019", 145, ca(2019, "Car, pick-up truck or van"), 0); claim(C4, "... 2020", 97, ca(2020, "Car, pick-up truck or van"), 0)
claim(C4, "... change (%)", -33, pct(ca(2020, "Car, pick-up truck or van"), ca(2019, "Car, pick-up truck or van")), 0)
claim(C4, "Cyclists April non-collision 2019", 269, ca(2019, "Non-collision transport accident"), 0); claim(C4, "... 2020", 390, ca(2020, "Non-collision transport accident"), 0)
claim(C4, "... change (%)", 45, pct(ca(2020, "Non-collision transport accident"), ca(2019, "Non-collision transport accident")), 0)
for sx, a19, a20, pc in [("Female", 1065, 1499, 40.8), ("Male", None, None, 19.5)]:
    if a19: claim(C4, f"Cyclists Apr-Dec 2019, {sx}", a19, CYA(2019, sex=sx), 0); claim(C4, f"Cyclists Apr-Dec 2020, {sx}", a20, CYA(2020, sex=sx), 0)
    claim(C4, f"Cyclists Apr-Dec change (%), {sx}", pc, pct(CYA(2020, sex=sx), CYA(2019, sex=sx)), 1)
for a_, a19, a20, pc in [("8-16", 776, 1095, 41), ("0-7", 142, 196, 38), ("17-25", 521, 597, 15), ("26-39", 1125, 1252, 11), ("40-64", 2092, 2528, 21), ("65-74", 397, 549, 38), ("75+", 134, 208, 55)]:
    claim(C4, f"Cyclists Apr-Dec 2019, age {a_}", a19, CYA(2019, age_group=a_), 0); claim(C4, f"Cyclists Apr-Dec 2020, age {a_}", a20, CYA(2020, age_group=a_), 0)
    claim(C4, f"Cyclists Apr-Dec change (%), age {a_}", pc, pct(CYA(2020, age_group=a_), CYA(2019, age_group=a_)), 0)
for rm, a19, a20, pc in [("Major Cities", 3939, 4980, 26), ("Regional", 1000, 1244, 24), ("Remote", 83, 74, -11)]:
    claim(C4, f"Cyclists Apr-Dec 2019, {rm}", a19, CYA(2019, remoteness=rm), 0); claim(C4, f"Cyclists Apr-Dec 2020, {rm}", a20, CYA(2020, remoteness=rm), 0)
    claim(C4, f"Cyclists Apr-Dec change (%), {rm}", pc, pct(CYA(2020, remoteness=rm), CYA(2019, remoteness=rm)), 0)
claim(C4, "Mean stay per admitted cyclist Apr-Dec 2019 (days)", 3.20, los_cut(CY, [2019], MONTHS[3:])[0], 2); claim(C4, "... 2020", 2.87, los_cut(CY, [2020], MONTHS[3:])[0], 2)
claim(C4, "Cyclists 65-74 stay Apr-Dec 2019 (days)", 6.3, los_cut(CY, [2019], MONTHS[3:], age_group="65-74")[0], 1); claim(C4, "... 2020", 4.9, los_cut(CY, [2020], MONTHS[3:], age_group="65-74")[0], 1)
for cz, th in [("Medical events", -29.7), ("All other trauma events", -22.7), ("Non-traffic", -9.0), ("Traffic", -32.4)]:
    claim(C4, f"April 2020 vs 2019, {cz} (%)", th, pct(cm[(cz, 2020, "April")], cm[(cz, 2019, "April")]), 1)
claim(C4, "June 2020 vs 2019, medical events (%)", -0.6, pct(cm[("Medical events", 2020, "June")], cm[("Medical events", 2019, "June")]), 1)
claim(C4, "June 2020 vs 2019, other trauma (%)", 0.0, pct(cm[("All other trauma events", 2020, "June")], cm[("All other trauma events", 2019, "June")]), 1)
claim(C4, "Non-traffic May 2020 vs 2019 (%)", 36, pct(cm[("Non-traffic", 2020, "May")], cm[("Non-traffic", 2019, "May")]), 0)
claim(C4, "Non-traffic June 2020 vs 2019 (%)", 60, pct(cm[("Non-traffic", 2020, "June")], cm[("Non-traffic", 2019, "June")]), 0)
nty = lambda y: sum(cm[("Non-traffic", y, m)] for m in MONTHS)
claim(C4, "Non-traffic 2019 year", 16264, nty(2019), 0); claim(C4, "Non-traffic 2020 year", 19665, nty(2020), 0); claim(C4, "Non-traffic 2020 vs 2019 (%)", 21, pct(nty(2020), nty(2019)), 0)
for m, th in [("January", -14), ("February", -6), ("March", -9)]:
    claim(C4, f"Cyclists {m} 2020 vs 2019 (%)", th, pct(MON(2020, m, "Pedal cyclist"), MON(2019, m, "Pedal cyclist")), 0)
claim(C4, "Cyclists 2021 year", 8163, cy[2021], 0); claim(C4, "Cyclists 2021 vs 2019 (%)", 11.8, pct(cy[2021], cy[2019]), 1)
claim(C4, "Cyclists January 2021 vs 2019 (%)", 12, pct(MON(2021, "January", "Pedal cyclist"), MON(2019, "January", "Pedal cyclist")), 0)
claim(C4, "Cyclists March 2021 vs 2019 (%)", 10, pct(MON(2021, "March", "Pedal cyclist"), MON(2019, "March", "Pedal cyclist")), 0)
# interpretation claims: share of April traffic fall that other hospital activity also shows
tr_a = pct(cm[("Traffic", 2020, "April")], cm[("Traffic", 2019, "April")])
ot_a = pct(cm[("All other trauma events", 2020, "April")], cm[("All other trauma events", 2019, "April")])
me_a = pct(cm[("Medical events", 2020, "April")], cm[("Medical events", 2019, "April")])
claim(C4, "'Roughly a third of the April fall could be system-wide': other trauma fall as % of traffic fall", 33, ot_a / tr_a * 100, 0,
      note="their sentence reads the gap, not the match; the comparator fall is about 70% of the traffic fall")
claim(C4, "Same with medical events as comparator (% of traffic fall)", 33, me_a / tr_a * 100, 0, note="no figure in the file; compared with 'a third'")
# single-vehicle claims
def svshare(ru, y, ms):
    t_ = S(years=y, month=ms, road_user=ru); s_ = S(years=y, month=ms, road_user=ru, counterparty=SV); return s_, t_
s19, t19 = svshare("Car driver", 2019, MONTHS[3:]); s20, t20 = svshare("Car driver", 2020, MONTHS[3:])
claim(C4, "Car drivers single-vehicle Apr-Dec 2019", 3714, s19, 0); claim(C4, "... 2020", 3662, s20, 0); claim(C4, "... change (%)", -1.4, pct(s20, s19), 1)
claim(C4, "Car drivers all Apr-Dec 2019", 10211, t19, 0); claim(C4, "... 2020", 9111, t20, 0); claim(C4, "... change (%)", -10.8, pct(t20, t19), 1)
claim(C4, "Car drivers SV share Apr-Dec 2019 (%)", 36.4, s19 / t19 * 100, 1); claim(C4, "... 2020 (%)", 40.2, s20 / t20 * 100, 1)
s19, t19 = svshare("Car driver", 2019, "April"); s20, t20 = svshare("Car driver", 2020, "April")
claim(C4, "Car drivers SV share April 2019 (%)", 36.8, s19 / t19 * 100, 1); claim(C4, "... April 2020 (%)", 45.0, s20 / t20 * 100, 1)
s19, t19 = svshare("Motorcyclist", 2019, MONTHS[3:]); s20, t20 = svshare("Motorcyclist", 2020, MONTHS[3:])
claim(C4, "Motorcyclists single-vehicle Apr-Dec change (%)", 11.7, pct(s20, s19), 1); claim(C4, "Motorcyclists total Apr-Dec change (%)", -2, pct(t20, t19), 0)

cl = pd.DataFrame(CLAIMS)
n_bad = int((cl.status == "CORRECTED").sum())
print(f"\nCLAIMS: {len(cl)} checked, {n_bad} corrected")
cl.to_csv(os.path.join(OUT, "claims.csv"), index=False)
emit("A. Own-analysis numbers in the chapter files: confirmed / corrected", cl, dp=1)

with open(os.path.join(OUT, "tables.md"), "w") as f:
    for title, body in TABLES:
        f.write(f"\n### {title}\n\n{body}\n")
print("done; tables written to", os.path.join(OUT, "tables.md"))
