"""Data checks for Chapter 5 (First Nations) -> report/research/DATA_CHECKS.md, Part 2.

Run:  python -I processing/research_checks/data_checks_ch5.py
Writes: processing/research_checks/out/c5x_*.csv and c5x_tables.md (every table as markdown).

Sections (numbered like the checks in DATA_CHECKS.md Part 2):
  0  set-up, parsing, sanity checks, suppressed (n.p.) cells per cut
  A  re-derivation of every "own analysis" / "own arithmetic" number in ch5_first_nations.md
  1  age-specific and age-standardised rates (direct method, standard = total Australian ERP 2021)
  2  rise 2011->2021 by remoteness (counts, shares, per-person rates)
  3  rise by road user and age band
  4  rise by counterparty
  5  "not stated" Indigenous status per year + identification bound
  6  rise split 2011-16 vs 2016-21
  7  length of stay by remoteness, 2016-21
  8  bound arithmetic ("roughly 60% of the +1,053 rise")

Conventions (RESEARCH_PLAN.md section 3, DATA_CHECKS.md): counts = Hospitalisations, cause Traffic, calendar year;
bed days comparable 2016-21 only; remoteness = patient residence; n.p. = suppressed -> missing, never zero.
Rates use ABS ERP at 30 June (calendar-year counts / June population = site convention).
"""
import math, os
import numpy as np, pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "processing", "research_checks", "out")
os.makedirs(OUT, exist_ok=True)
RAW = os.path.join(ROOT, "data/supplementary/raw")
FNX = os.path.join(ROOT, "Datas/First-Nations-hospitalised-injuries-2023.xlsx")
NAT = os.path.join(ROOT, "Datas/hospitalisation_injury_publication_sep2023.xlsx")
YEARS = list(range(2011, 2022))
FN, NI = "First Nations people", "Non-Indigenous"
AGES6 = ["0-7", "8-16", "17-25", "26-39", "40-64", "65+"]
BANDS = {"0-7": (0, 7), "8-16": (8, 16), "17-25": (17, 25), "26-39": (26, 39), "40-64": (40, 64), "65+": (65, 200)}
Z = 1.96
TABLES, CLAIMS = [], []


# ------------------------------------------------------------------ helpers
def cell(x, dp=1, plain=False):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    if isinstance(x, (int, np.integer)):
        return str(x) if plain else f"{x:,}"
    if isinstance(x, (float, np.floating)):
        return f"{x:,.{dp}f}"
    return str(x)


def md(df, dp=1, dps=None):
    dps = dps or {}
    head = "| " + " | ".join(str(c) for c in df.columns) + " |\n|" + "|".join("---" for _ in df.columns) + "|\n"
    cols = [[cell(v, dps.get(c, dp), c in ("year", "y")) for v in df[c].tolist()] for c in df.columns]
    return head + "\n".join("| " + " | ".join(col[i] for col in cols) + " |" for i in range(len(df))) + "\n"


def emit(title, df, note="", dp=1, dps=None, csv=None):
    body = md(df, dp, dps) + (("\n" + note + "\n") if note else "")
    TABLES.append((title, body))
    print("\n### " + title); print(body)
    if csv:
        df.to_csv(os.path.join(OUT, csv), index=False)


def pct(a, b):
    return np.nan if (b == 0 or pd.isna(b) or pd.isna(a)) else (a / b - 1) * 100


def claim(text, theirs, ours, dp=1, unit="", note=""):
    """confirmed = matches at the file's rounding; rounds differently = off by <1 last-digit unit; CORRECTED = further off"""
    tol = 0.5 * 10 ** (-dp) + 1e-9
    d = abs(theirs - ours)
    status = "confirmed" if d <= tol else ("confirmed (rounds differently)" if d <= 2 * tol else "CORRECTED")
    CLAIMS.append(dict(claim=text, theirs=f"{theirs:,.{dp}f}{unit}", ours=f"{ours:,.{dp}f}{unit}", status=status, note=note))
    if status != "confirmed":
        print("  ** DIFF:", status, "|", text, "| theirs", theirs, "ours", round(ours, dp + 2))


# ------------------------------------------------------------------ 0. load + parse
fn = pd.read_excel(FNX, sheet_name="raw", header=None, skiprows=2, na_values=["n.p."])


def block(start):
    d = fn.iloc[:, start:start + 7].copy()
    d.columns = ["year", "half", "cause", "status", "category", "hosp", "bed"]
    d = d.dropna(subset=["year"])
    d["year"] = d["year"].astype(int)
    for c in ["hosp", "bed"]:
        d[c] = pd.to_numeric(d[c], errors="coerce")       # n.p. -> NaN
    return d.reset_index(drop=True)


BL = {"age": block(0), "road_user": block(8), "age_2nd": block(16), "remoteness": block(24), "counterparty": block(32)}
assert BL["age"].drop(columns=[]).fillna(-1).equals(BL["age_2nd"].fillna(-1)), "the two age blocks differ"
CP = BL["counterparty"]                                   # complete block (no n.p.): used as the total per status/year
assert CP.hosp.isna().sum() == 0

# T1 of the First Nations workbook and the national workbook (total incl. not stated)
t1 = pd.read_excel(FNX, sheet_name="T1", header=None, skiprows=3, nrows=11, usecols=[0, 1, 2, 3])
t1.columns = ["year", "fn", "ni", "total"]
t1 = t1.astype(int).set_index("year")
nat = pd.read_excel(NAT, sheet_name="raw")
nat_tot = nat[nat["Cause of injury"] == "Traffic"].groupby("Calendar year")["Hospitalisations"].sum()
assert all(int(nat_tot[y]) == int(t1.total[y]) for y in YEARS), "national total differs from T1 total"
ann = {s: CP[CP.status == s].groupby("year").hosp.sum().astype(int) for s in (FN, NI)}
assert all(ann[FN][y] == t1.fn[y] and ann[NI][y] == t1.ni[y] for y in YEARS), "counterparty block differs from T1"
print("SANITY OK: counterparty-block totals = T1 First Nations / non-Indigenous for every year; T1 total = national traffic Hospitalisations 2011-21")
trend = pd.read_csv(os.path.join(ROOT, "data/processed/ch5_first_nations_trend.csv"))
assert all(int(trend[(trend.year == y) & (trend.status == s)].hosp.iloc[0]) == ann[s][y] for y in YEARS for s in (FN, NI))
print("SANITY OK: matches data/processed/ch5_first_nations_trend.csv")


def cnt(d, status, cat=None, years=None, col="hosp"):
    """sum with n.p. skipped; years may be int or list"""
    x = d[d.status == status]
    if cat is not None:
        x = x[x.category.isin([cat] if isinstance(cat, str) else list(cat))]
    if years is not None:
        x = x[x.year.isin([years] if isinstance(years, int) else list(years))]
    return float(x[col].sum())


def n_np(d, status=None, cat=None, years=None):
    x = d if status is None else d[d.status == status]
    if cat is not None:
        x = x[x.category.isin([cat] if isinstance(cat, str) else list(cat))]
    if years is not None:
        x = x[x.year.isin([years] if isinstance(years, int) else list(years))]
    return int(x.hosp.isna().sum()), len(x)


# suppressed cells per block, for the years each check uses
sup_rows = []
for name, d in BL.items():
    if name == "age_2nd":
        continue
    for lab, yrs in [("2011, 2016, 2021 (checks 1-4, 6)", [2011, 2016, 2021]), ("2016-21 (check 7, pooled profiles)", list(range(2016, 2022))), ("all years 2011-21", YEARS)]:
        k, n = n_np(d, years=yrs)
        sup_rows.append(dict(block=name, years=lab, cells=n, np_cells=k))
sup = pd.DataFrame(sup_rows)
emit("0. Suppressed (n.p.) cells in each block, by years used", sup, csv="c5x_suppressed_cells.csv", dp=0)
age_np = BL["age"][BL["age"].hosp.isna()][["year", "half", "status", "category"]]
print(age_np.to_string())
ru_np = BL["road_user"][BL["road_user"].hosp.isna()].groupby(["status", "category"]).size()
print(ru_np.to_string())

# ABS population: total ERP by single age (June quarter), First Nations ERP by 5-year age and by remoteness
erp = pd.read_csv(os.path.join(RAW, "ABS_ERP_Q_AUS_persons_2011Q2-2021Q2.csv"), dtype={"AGE": str})
erp = erp[erp["TIME_PERIOD"].str.endswith("-Q2")].copy()
erp["year"] = erp["TIME_PERIOD"].str[:4].astype(int)
tot_all = erp[erp.AGE == "TOT"].set_index("year").OBS_VALUE
single = erp[erp.AGE.str.isdigit() & (erp.AGE.str.len() <= 3)].copy()
single["age"] = single.AGE.astype(int)
single = single[single.age <= 100].pivot(index="age", columns="year", values="OBS_VALUE")        # total pop by single age
assert all(abs(single[y].sum() - tot_all[y]) < 1 for y in YEARS)
fnp_tot = pd.read_csv(os.path.join(ROOT, "data/processed/abs_first_nations_population.csv")).set_index("year").fn_population
atsi = pd.read_csv(os.path.join(RAW, "ABS_ERP_ATSI_AUS_persons_by_5yr_age_2011-2021.csv"), dtype={"AGE": str})
atsi = atsi.pivot(index="AGE", columns="TIME_PERIOD", values="OBS_VALUE")
CODE_RANGE = {"A04": (0, 4), "A59": (5, 9), "A10": (10, 14), "A15": (15, 19), "A20": (20, 24), "A25": (25, 29), "A30": (30, 34),
              "A35": (35, 39), "A40": (40, 44), "A45": (45, 49), "A50": (50, 54), "A55": (55, 59), "A60": (60, 64), "A65": (65, 69),
              "A70": (70, 74), "A75": (75, 79), "A80": (80, 84), "8599": (85, 100)}
for y in (2011, 2016, 2021):
    assert atsi.loc[list(CODE_RANGE), y].sum() == atsi.loc["TOT", y] == fnp_tot[y], "ERP_ATSI age groups do not sum to the back-cast total"
atsi_rem = pd.read_csv(os.path.join(RAW, "ABS_ERP_ATSI_REMOTE_persons_total_2011-2021.csv"), dtype={"REGION": str})
rem_pop = atsi_rem.pivot(index="REGION", columns="TIME_PERIOD", values="OBS_VALUE")
REM_CODE = {"Major Cities": "1", "Regional": "2", "Remote": "3"}
for y in (2011, 2016, 2021):
    assert sum(rem_pop.loc[c, y] for c in "123") == rem_pop.loc["AUS", y] == fnp_tot[y]


def fn_band_pop(y, method="national", scale=1.0):
    """First Nations ERP in the BITRE age bands. ERP_ATSI is in 5-year groups; groups straddling a BITRE boundary
    (5-9, 15-19, 25-29) are split with the single-year shape of the TOTAL population in that year ('national')
    or equally across single years ('uniform'). This split is an approximation."""
    out = {}
    for b, (lo, hi) in BANDS.items():
        s = 0.0
        for code, (clo, chi) in CODE_RANGE.items():
            a, z = max(lo, clo), min(hi, chi)
            if a > z:
                continue
            if method == "uniform":
                f = (z - a + 1) / (chi - clo + 1)
            else:
                f = single.loc[a:z, y].sum() / single.loc[clo:chi, y].sum()
            s += atsi.loc[code, y] * f
        out[b] = s * scale
    return pd.Series(out)


def tot_band_pop(y):
    return pd.Series({b: single.loc[lo:min(hi, 100), y].sum() for b, (lo, hi) in BANDS.items()})


def ni_band_pop(y, **kw):
    return tot_band_pop(y) - fn_band_pop(y, **kw)


# ================================================================== A. own-analysis numbers
print("\n=== A. claims")
fnv = lambda y: ann[FN][y]
niv = lambda y: ann[NI][y]
rate = lambda h, p: h / p * 1e5
ni_pop = {y: tot_all[y] - fnp_tot[y] for y in (2011, 2016, 2021)}
# section 1
claim("FN admissions 2011", 1167, fnv(2011), 0); claim("FN admissions 2016", 1669, fnv(2016), 0); claim("FN admissions 2021", 2220, fnv(2021), 0)
claim("FN admissions change 2011->21 (%)", 90, pct(fnv(2021), fnv(2011)), 0)
claim("Non-Indigenous admissions 2011", 31997, niv(2011), 0); claim("Non-Indigenous admissions 2021", 36755, niv(2021), 0)
claim("Non-Indigenous change (%)", 15, pct(niv(2021), niv(2011)), 0)
claim("FN population change, back-cast 2011->21 (%)", 22, pct(fnp_tot[2021], fnp_tot[2011]), 0)
for y, v in [(2011, 144.8), (2016, 185.8), (2021, 225.7)]:
    claim(f"FN crude rate {y} per 100k", v, rate(fnv(y), fnp_tot[y]), 1)
for y, v in [(2011, 148.6), (2016, 157.5), (2021, 148.8)]:
    claim(f"Non-Indigenous crude rate {y} per 100k", v, rate(niv(y), ni_pop[y]), 1)
for y, v in [(2011, 0.97), (2016, 1.18), (2021, 1.52)]:
    claim(f"Crude ratio {y}", v, rate(fnv(y), fnp_tot[y]) / rate(niv(y), ni_pop[y]), 2)
# pooled 2016-21 profile
RU, RM = BL["road_user"], BL["remoteness"]
P1621 = list(range(2016, 2022))
ru_sum = lambda s: RU[(RU.status == s) & RU.year.isin(P1621)].hosp.sum()
claim("Pedestrian share of FN admissions 2016-21 (%), share of road-user block sum", 11.0, cnt(RU, FN, "Pedestrian", P1621) / ru_sum(FN) * 100, 1)
claim("Pedestrian share of non-Indigenous admissions 2016-21 (%)", 6.3, cnt(RU, NI, "Pedestrian", P1621) / ru_sum(NI) * 100, 1)
claim("FN in Remote 2016-21: count (numerator of 24.0%)", 2767, cnt(RM, FN, "Remote", P1621), 0)
claim("FN remoteness-block total 2016-21 (denominator of 24.0%)", 11539, RM[(RM.status == FN) & RM.year.isin(P1621)].hosp.sum(), 0)
claim("FN share living Remote 2016-21 (%)", 24.0, cnt(RM, FN, "Remote", P1621) / RM[(RM.status == FN) & RM.year.isin(P1621)].hosp.sum() * 100, 1)
claim("Non-Indigenous in Remote 2016-21: count", 3949, cnt(RM, NI, "Remote", P1621), 0)
claim("Non-Indigenous remoteness-block total 2016-21", 215229, RM[(RM.status == NI) & RM.year.isin(P1621)].hosp.sum(), 0)
claim("Non-Indigenous share living Remote 2016-21 (%)", 1.8, cnt(RM, NI, "Remote", P1621) / RM[(RM.status == NI) & RM.year.isin(P1621)].hosp.sum() * 100, 1)
stay = lambda d, s, c, ys=P1621: cnt(d, s, c, ys, "bed") / cnt(d, s, c, ys)
claim("Remote FN average stay 2016-21 (days)", 6.1, stay(RM, FN, "Remote"), 1)
claim("Remote non-Indigenous average stay 2016-21 (days)", 4.9, stay(RM, NI, "Remote"), 1)
claim("Major Cities FN average stay 2016-21 (days)", 5.1, stay(RM, FN, "Major Cities"), 1)
# not stated
ns = pd.DataFrame({"total": t1.total, "fn": t1.fn, "ni": t1.ni})
ns["not_stated"] = ns.total - ns.fn - ns.ni
ns["share_pct"] = ns.not_stated / ns.total * 100
for y, v in zip(YEARS, [869, 830, 748, 698, 709, 610, 576, 462, 528, 490, 530]):
    claim(f"Not stated {y}", v, ns.not_stated[y], 0)
claim("Not stated share 2011 (%)", 2.6, ns.share_pct[2011], 1); claim("Not stated share 2021 (%)", 1.3, ns.share_pct[2021], 1)
claim("Not-stated pool shrank by (2011->21)", 339, ns.not_stated[2011] - ns.not_stated[2021], 0)
claim("FN count grew by (2011->21)", 1053, fnv(2021) - fnv(2011), 0)
# C1 remoteness
for c, a, b_ in [("Major Cities", 368, 795), ("Remote", 330, 503)]:
    claim(f"FN {c} 2011", a, cnt(RM, FN, c, 2011), 0); claim(f"FN {c} 2021", b_, cnt(RM, FN, c, 2021), 0)
claim("FN Major Cities change (%)", 116, pct(cnt(RM, FN, "Major Cities", 2021), cnt(RM, FN, "Major Cities", 2011)), 0)
claim("FN Regional change (%)", 95, pct(cnt(RM, FN, "Regional", 2021), cnt(RM, FN, "Regional", 2011)), 0)
claim("FN Remote change (%)", 52, pct(cnt(RM, FN, "Remote", 2021), cnt(RM, FN, "Remote", 2011)), 0)
claim("Non-Indigenous Remote change (%)", -24, pct(cnt(RM, NI, "Remote", 2021), cnt(RM, NI, "Remote", 2011)), 0)
hh = CP[CP.status == FN].groupby(["year", "half"]).hosp.sum()
for (y, h), v in zip([(2011, "Jan-Jun"), (2011, "Jul-Dec"), (2012, "Jan-Jun"), (2012, "Jul-Dec")], [559, 608, 648, 756]):
    claim(f"FN admissions half-year {y} {h}", v, hh[(y, h)], 0)
AG = BL["age"]
a1764 = lambda y: sum(cnt(AG, FN, c, y) for c in ["17-25", "26-39", "40-64"])
claim("FN ages 17-64 change 2011->21 (%)", 112, pct(a1764(2021), a1764(2011)), 0)
claim("FN ages 17-64 share of the rise (%)", 90, (a1764(2021) - a1764(2011)) / (fnv(2021) - fnv(2011)) * 100, 0)
claim("FN ages 0-7 2011", 92, cnt(AG, FN, "0-7", 2011), 0); claim("FN ages 0-7 2021", 86, cnt(AG, FN, "0-7", 2021), 0)
claim("Identification bound: 1/0.88 - 1 (%)", 13.6, (1 / 0.88 - 1) * 100, 1)
claim("... as admissions on the 2011 count ('about +160')", 160, fnv(2011) * (1 / 0.88 - 1), 0)
# C2
claim("FN rate 2011 with 669,900 denominator", 174.2, rate(fnv(2011), 669900), 1)
claim("... change 2011->21 with 669,900 (%)", 30, pct(rate(fnv(2021), fnp_tot[2021]), rate(fnv(2011), 669900)), 0)
claim("... change with back-cast denominator (%) ('+56%')", 56, pct(rate(fnv(2021), fnp_tot[2021]), rate(fnv(2011), fnp_tot[2011])), 0)
claim("FN count change 2011->16 (%)", 43, pct(fnv(2016), fnv(2011)), 0); claim("FN count change 2016->21 (%)", 33, pct(fnv(2021), fnv(2016)), 0)
# C3 expected 2021 count (see check 1 for the age-pop construction)
exp21 = sum(cnt(AG, FN, a, 2011) * fn_band_pop(2021)[a] / fn_band_pop(2011)[a] for a in AGES6)
claim("C3: expected 2021 FN count holding 2011 age-specific counts fixed, back-cast growth by age band", 1436, exp21, 0)
claim("... as % rise", 23, pct(exp21, fnv(2011)), 0)
# C4
claim("FN fixed-object + non-collision 2021 (count)", 1111, cnt(CP, FN, ["Fixed or stationary object", "Non-collision transport accident"], 2021), 0)
claim("... share of FN 2021 (%)", 50, cnt(CP, FN, ["Fixed or stationary object", "Non-collision transport accident"], 2021) / fnv(2021) * 100, 0)
claim("Non-Indigenous fixed-object + non-collision 2021 (count)", 15016, cnt(CP, NI, ["Fixed or stationary object", "Non-collision transport accident"], 2021), 0)
claim("... share of non-Indigenous 2021 (%)", 41, cnt(CP, NI, ["Fixed or stationary object", "Non-collision transport accident"], 2021) / niv(2021) * 100, 0)
sh = lambda y, c: cnt(RM, FN, c, y) / (cnt(RM, FN, c, y) + cnt(RM, NI, c, y)) * 100
claim("FN share of all admissions in Remote 2011 (%)", 29.5, sh(2011, "Remote"), 1); claim("... 2021 (%)", 45.6, sh(2021, "Remote"), 1)
claim("FN share of all admissions in Major Cities 2011 (%)", 1.7, sh(2011, "Major Cities"), 1); claim("... 2021 (%)", 3.1, sh(2021, "Major Cities"), 1)
# C6
CAR = "Car driver, passenger or unknown position"
claim("FN car occupants share of FN admissions 2016-21 (%), road-user block sum", 54.5, cnt(RU, FN, CAR, P1621) / ru_sum(FN) * 100, 1)
claim("FN car occupants change 2011->21 (%)", 88, pct(cnt(RU, FN, CAR, 2021), cnt(RU, FN, CAR, 2011)), 0)
claim("FN non-collision change 2011->21 (%)", 105, pct(cnt(CP, FN, "Non-collision transport accident", 2021), cnt(CP, FN, "Non-collision transport accident", 2011)), 0)
# C7
claim("FN pedestrians 2011", 180, cnt(RU, FN, "Pedestrian", 2011), 0); claim("FN pedestrians 2021", 235, cnt(RU, FN, "Pedestrian", 2021), 0)
claim("FN pedestrians change (%)", 31, pct(cnt(RU, FN, "Pedestrian", 2021), cnt(RU, FN, "Pedestrian", 2011)), 0)
claim("FN pedestrians share of the total rise (%)", 5, (cnt(RU, FN, "Pedestrian", 2021) - cnt(RU, FN, "Pedestrian", 2011)) / (fnv(2021) - fnv(2011)) * 100, 0)
claim("Non-Indigenous pedestrians change (%)", -18, pct(cnt(RU, NI, "Pedestrian", 2021), cnt(RU, NI, "Pedestrian", 2011)), 0)
claim("FN pedestrian average stay 2016-21 (days)", 8.3, stay(RU, FN, "Pedestrian"), 1)
claim("Non-Indigenous pedestrian average stay 2016-21 (days)", 10.6, stay(RU, NI, "Pedestrian"), 1)
# C8
M = "Motorcyclist"
claim("FN motorcyclists 2011", 187, cnt(RU, FN, M, 2011), 0); claim("FN motorcyclists 2021", 520, cnt(RU, FN, M, 2021), 0)
claim("FN motorcyclists change (%)", 178, pct(cnt(RU, FN, M, 2021), cnt(RU, FN, M, 2011)), 0)
claim("FN motorcyclists rise", 333, cnt(RU, FN, M, 2021) - cnt(RU, FN, M, 2011), 0)
claim("... share of the total rise (%)", 32, (cnt(RU, FN, M, 2021) - cnt(RU, FN, M, 2011)) / (fnv(2021) - fnv(2011)) * 100, 0)
claim("Non-Indigenous motorcyclists change (%)", 15, pct(cnt(RU, NI, M, 2021), cnt(RU, NI, M, 2011)), 0)
claim("FN admissions 2019", 1856, fnv(2019), 0); claim("FN admissions 2020", 2290, fnv(2020), 0)
claim("FN change 2019->20 (%)", 23, pct(fnv(2020), fnv(2019)), 0); claim("Non-Indigenous change 2019->20 (%)", -6, pct(niv(2020), niv(2019)), 0)
claim("FN motorcyclists 2019", 353, cnt(RU, FN, M, 2019), 0); claim("FN motorcyclists 2020", 545, cnt(RU, FN, M, 2020), 0)
claim("FN motorcyclists change 2019->20 (%)", 54, pct(cnt(RU, FN, M, 2020), cnt(RU, FN, M, 2019)), 0)
mh = RU[(RU.status == FN) & (RU.category == M)].groupby(["year", "half"]).hosp.sum()
claim("FN motorcyclists 2019 Jul-Dec", 186, mh[(2019, "Jul-Dec")], 0); claim("FN motorcyclists 2020 Jul-Dec", 297, mh[(2020, "Jul-Dec")], 0)
# C10
for y, f_, n_ in [(2016, 5.4, 5.6), (2021, 6.0, 4.9)]:
    claim(f"FN bed days per admission {y}", f_, CP[(CP.status == FN) & (CP.year == y)].bed.sum() / fnv(y), 1)
    claim(f"Non-Indigenous bed days per admission {y}", n_, CP[(CP.status == NI) & (CP.year == y)].bed.sum() / niv(y), 1)
# section 3 arithmetic
rise = fnv(2021) - fnv(2011)
claim("Population growth part of the rise (22% of 1,167)", 257, fnv(2011) * (fnp_tot[2021] / fnp_tot[2011] - 1), 0)
claim("Remainder, additive reading: rise - 257 - 160", 600, rise - 257.0 - 160.0, 0, note="1,053 - 257 - 160 = 636; their '600' is the multiplicative remainder (check 5.8)")
claim("... as % of the rise, additive reading", 57, (rise - 257.0 - 160.0) / rise * 100, 0, note="additive gives 60.4%; 57% is the multiplicative result (602)")
claim("Summary: '+22 points' from population growth", 22, pct(fnp_tot[2021], fnp_tot[2011]), 0)
claim("Summary: 'about +14 points' from identification", 14, (1 / 0.88 - 1) * 100, 0)
# fact-check table
claim("Fact-check: 2011 FN rate with 669,900 denominator", 174, rate(fnv(2011), 669900), 0)
claim("Fact-check: crude ratio 2021 (225.7/148.8)", 1.52, rate(fnv(2021), fnp_tot[2021]) / rate(niv(2021), ni_pop[2021]), 2)
claim("Summary: per-person rise headline (+56%)", 56, pct(rate(fnv(2021), fnp_tot[2021]), rate(fnv(2011), fnp_tot[2011])), 0)

cl = pd.DataFrame(CLAIMS)
cl.to_csv(os.path.join(OUT, "c5x_claims.csv"), index=False)
print(f"\nCLAIMS: {len(cl)} checked; confirmed {int((cl.status == 'confirmed').sum())}, rounds differently {int(cl.status.str.contains('rounds').sum())}, corrected {int((cl.status == 'CORRECTED').sum())}")

# ================================================================== 1. age-specific and age-standardised rates
print("\n=== 1. age-standardised rates")
STD = tot_band_pop(2021)
W = STD / STD.sum()


def asr(counts, pops):
    r_ = counts / pops
    a = float((W * r_).sum() * 1e5)
    var = float((W ** 2 * counts / pops ** 2).sum()) * 1e10
    return a, math.sqrt(var)


rows, asr_rows = [], []
POP = {}
for y in (2011, 2016, 2021):
    fcount = pd.Series({a: cnt(AG, FN, a, y) for a in AGES6}); ncount = pd.Series({a: cnt(AG, NI, a, y) for a in AGES6})
    fpop, npop = fn_band_pop(y), ni_band_pop(y)
    POP[y] = (fpop, npop)
    for a in AGES6:
        rows.append(dict(year=y, age=a, fn_count=int(fcount[a]), fn_pop=round(fpop[a]), fn_rate=fcount[a] / fpop[a] * 1e5,
                         ni_count=int(ncount[a]), ni_pop=round(npop[a]), ni_rate=ncount[a] / npop[a] * 1e5,
                         ratio=(fcount[a] / fpop[a]) / (ncount[a] / npop[a]),
                         ratio_lo=(fcount[a] / fpop[a]) / (ncount[a] / npop[a]) * math.exp(-Z * math.sqrt(1 / fcount[a] + 1 / ncount[a])),
                         ratio_hi=(fcount[a] / fpop[a]) / (ncount[a] / npop[a]) * math.exp(Z * math.sqrt(1 / fcount[a] + 1 / ncount[a]))))
    # variants: national-shape split (main), uniform split, and 2011 with the 669,900 Census-based total
    variants = [("main (national-shape split)", fpop, npop)]
    fu, nu = fn_band_pop(y, "uniform"), ni_band_pop(y, method="uniform")
    variants.append(("uniform split", fu, nu))
    if y == 2011:
        fs = fn_band_pop(y, scale=669900 / fnp_tot[2011]); variants.append(("2011 denominator 669,900 (age shape as back-cast)", fs, tot_band_pop(y) - fs))
    for lab, fp_, np_ in variants:
        fa, fse = asr(fcount, fp_); na, nse = asr(ncount, np_)
        crude_f, crude_n = fcount.sum() / fp_.sum() * 1e5, ncount.sum() / np_.sum() * 1e5
        ratio = fa / na; se = math.sqrt((fse / fa) ** 2 + (nse / na) ** 2)
        asr_rows.append(dict(year=y, denominator=lab, fn_crude=crude_f, ni_crude=crude_n, crude_ratio=crude_f / crude_n,
                             fn_asr=fa, ni_asr=na, asr_ratio=ratio, ratio_lo=ratio * math.exp(-Z * se), ratio_hi=ratio * math.exp(Z * se)))
agetab = pd.DataFrame(rows)
asrtab = pd.DataFrame(asr_rows)
emit("1a. Age-specific hospitalisation rates per 100,000, First Nations vs non-Indigenous", agetab,
     dp=1, dps={"year": 0, "ratio": 2, "ratio_lo": 2, "ratio_hi": 2}, csv="c5x_age_rates.csv",
     note="Ratio = First Nations rate / non-Indigenous rate; 95% interval from the two counts (log method), populations treated as exact.")
emit("1b. Crude and age-standardised rates per 100,000 (standard = total Australian ERP 2021, BITRE bands) and the ratios", asrtab,
     dp=1, dps={"year": 0, "crude_ratio": 2, "asr_ratio": 2, "ratio_lo": 2, "ratio_hi": 2}, csv="c5x_asr.csv")
bandpop = pd.DataFrame([dict(year=y, age=a, fn_pop_national_split=POP[y][0][a], fn_pop_uniform_split=fn_band_pop(y, "uniform")[a],
                             total_pop=tot_band_pop(y)[a]) for y in (2011, 2016, 2021) for a in AGES6]).round(0)
bandpop.to_csv(os.path.join(OUT, "c5x_pop_bands.csv"), index=False)
age_share = pd.DataFrame({"age": AGES6, "fn_pop_share_2021_pct": POP[2021][0].values / POP[2021][0].sum() * 100,
                          "ni_pop_share_2021_pct": POP[2021][1].values / POP[2021][1].sum() * 100,
                          "standard_weight_pct": W.values * 100})
emit("1c. Population shares by band, 2021 (First Nations, non-Indigenous, standard)", age_share, csv="c5x_pop_shares_2021.csv")
# fixed-age-rate expectation (C3)
c3 = pd.DataFrame([dict(method=m, expected_2021=sum(cnt(AG, FN, a, 2011) * fn_band_pop(2021, m)[a] / fn_band_pop(2011, m)[a] for a in AGES6))
                   for m in ("national", "uniform")])
c3["pct_rise_vs_2011"] = [pct(v, fnv(2011)) for v in c3.expected_2021]
c3["actual_2021"] = fnv(2021); c3["pop_growth_pct"] = pct(fnp_tot[2021], fnp_tot[2011])
emit("1d. Expected 2021 First Nations count if each age band's 2011 admissions grew only with its population (C3)", c3, dp=1, csv="c5x_age_expected.csv")

# ================================================================== 2. remoteness
print("\n=== 2. remoteness")
R3 = ["Major Cities", "Regional", "Remote"]


def rise_table(d, cats, label, y0=2011, y1=2021, total_from=CP, other_label="not classified / other"):
    rows = []
    tot = {s: (cnt(total_from, s, None, y0), cnt(total_from, s, None, y1)) for s in (FN, NI)}
    for s, sl in [(FN, "First Nations"), (NI, "Non-Indigenous")]:
        r_tot = tot[s][1] - tot[s][0]
        parts = []
        for c in cats:
            a, b_ = cnt(d, s, c, y0), cnt(d, s, c, y1)
            rows.append(dict(group=sl, category=c, y0=int(a), y1=int(b_), change=int(b_ - a), pct_change=pct(b_, a),
                             share_of_group_rise=(b_ - a) / r_tot * 100 if r_tot else np.nan, share_y0=a / tot[s][0] * 100, share_y1=b_ / tot[s][1] * 100))
            parts.append((a, b_))
        oa, ob = tot[s][0] - sum(p[0] for p in parts), tot[s][1] - sum(p[1] for p in parts)
        rows.append(dict(group=sl, category=other_label, y0=int(oa), y1=int(ob), change=int(ob - oa), pct_change=pct(ob, oa),
                         share_of_group_rise=(ob - oa) / r_tot * 100, share_y0=oa / tot[s][0] * 100, share_y1=ob / tot[s][1] * 100))
        rows.append(dict(group=sl, category="TOTAL", y0=int(tot[s][0]), y1=int(tot[s][1]), change=int(r_tot), pct_change=pct(tot[s][1], tot[s][0]),
                         share_of_group_rise=100.0, share_y0=100.0, share_y1=100.0))
    t = pd.DataFrame(rows)
    t.columns = ["group", label, str(y0), str(y1), "change", "pct_change", "share_of_group_rise_pct", f"share_{y0}_pct", f"share_{y1}_pct"]
    return t


rem_t = rise_table(RM, R3, "remoteness", other_label="not classified (total - 3 bands)")
emit("2a. Admissions by remoteness of residence, 2011 vs 2021", rem_t, dp=1, dps={"2011": 0, "2021": 0, "change": 0}, csv="c5x_remoteness.csv")
# three-year-average robustness
rem_avg = []
for s, sl in [(FN, "First Nations"), (NI, "Non-Indigenous")]:
    for c in R3:
        a, b_ = cnt(RM, s, c, [2011, 2012, 2013]) / 3, cnt(RM, s, c, [2019, 2020, 2021]) / 3
        rem_avg.append(dict(group=sl, remoteness=c, avg_2011_13=a, avg_2019_21=b_, pct_change=pct(b_, a)))
emit("2b. Same, 3-year averages (2011-13 vs 2019-21)", pd.DataFrame(rem_avg), dp=1, csv="c5x_remoteness_3yr.csv")
# per-person rates by remoteness (First Nations only; ABS ERP_ATSI_REMOTE)
rr = []
for c in R3:
    for y in (2011, 2016, 2021):
        rr.append(dict(remoteness=c, year=y, fn_admissions=int(cnt(RM, FN, c, y)), fn_pop=int(rem_pop.loc[REM_CODE[c], y]),
                       fn_rate=cnt(RM, FN, c, y) / rem_pop.loc[REM_CODE[c], y] * 1e5))
rrt = pd.DataFrame(rr)
rrw = rrt.pivot(index="remoteness", columns="year", values=["fn_admissions", "fn_pop", "fn_rate"]).reindex(R3)
rrow = []
for c in R3:
    p11, p21 = rem_pop.loc[REM_CODE[c], 2011], rem_pop.loc[REM_CODE[c], 2021]
    a11, a21 = cnt(RM, FN, c, 2011), cnt(RM, FN, c, 2021)
    rrow.append(dict(remoteness=c, adm_2011=int(a11), adm_2021=int(a21), count_pct=pct(a21, a11), pop_2011=int(p11), pop_2021=int(p21),
                     pop_pct=pct(p21, p11), rate_2011=a11 / p11 * 1e5, rate_2016=cnt(RM, FN, c, 2016) / rem_pop.loc[REM_CODE[c], 2016] * 1e5,
                     rate_2021=a21 / p21 * 1e5, rate_pct=pct(a21 / p21, a11 / p11),
                     rise_beyond_pop_growth=a21 - a11 * p21 / p11))
rrow = pd.DataFrame(rrow)
emit("2c. First Nations per-person rate by remoteness (ABS back-cast ERP by remoteness, Remote = Remote + Very Remote)", rrow, dp=1,
     dps={"count_pct": 0, "pop_pct": 0, "rate_pct": 0}, csv="c5x_remoteness_rates.csv")
share_beyond = rrow.rise_beyond_pop_growth / rrow.rise_beyond_pop_growth.sum() * 100
print("share of 'rise beyond population growth' by band:", dict(zip(R3, share_beyond.round(1))))

# ================================================================== 3. road user and age band
print("\n=== 3. road user and age")
RUCATS = [CAR, "Motorcyclist", "Pedal cyclist", "Pedestrian"]
ru_t = rise_table(RU, RUCATS, "road_user", other_label="all other road users (total - 4 listed; includes suppressed cells)")
emit("3a. Admissions by road user, 2011 vs 2021", ru_t, dp=1, dps={"2011": 0, "2021": 0, "change": 0}, csv="c5x_road_user.csv")
def _rep(s, c, y):
    """reported (non-suppressed) count; NaN when every half-year cell is n.p. (never zero)"""
    x = RU[(RU.status == s) & (RU.category == c) & (RU.year == y)].hosp
    return float(x.sum()) if x.notna().any() else np.nan


ru_np_tab = []
for c in ["Heavy transport driver, passenger or unknown position", "Pick-up truck or van occupant", "Bus occupant", "Other or unknown"]:
    for s in (FN, NI):
        k, n = n_np(RU, s, c)
        k1, _ = n_np(RU, s, c, [2011, 2021])
        ru_np_tab.append(dict(category=c, group=s, np_cells_all_years=k, cells=n, np_cells_2011_2021=k1,
                              reported_2011=_rep(s, c, 2011), reported_2021=_rep(s, c, 2021)))
emit("3b. The four small road-user categories: suppressed cells (their reported counts are lower bounds, so they are lumped as 'all other' above)",
     pd.DataFrame(ru_np_tab), dp=0, csv="c5x_road_user_suppressed.csv")
age_t = rise_table(AG, AGES6, "age", other_label="age not stated / suppressed (total - bands)")
emit("3c. Admissions by age band, 2011 vs 2021", age_t, dp=1, dps={"2011": 0, "2021": 0, "change": 0}, csv="c5x_age_rise.csv")
# per-person change by age band, First Nations vs non-Indigenous
pa = []
for a in AGES6:
    f0, f1 = cnt(AG, FN, a, 2011), cnt(AG, FN, a, 2021); n0, n1 = cnt(AG, NI, a, 2011), cnt(AG, NI, a, 2021)
    fr0, fr1 = f0 / POP[2011][0][a], f1 / POP[2021][0][a]; nr0, nr1 = n0 / POP[2011][1][a], n1 / POP[2021][1][a]
    pa.append(dict(age=a, fn_count_pct=pct(f1, f0), fn_rate_pct=pct(fr1, fr0), ni_count_pct=pct(n1, n0), ni_rate_pct=pct(nr1, nr0)))
emit("3d. Change 2011 to 2021 by age band: counts and per-person rates (First Nations vs non-Indigenous)", pd.DataFrame(pa), dp=1, csv="c5x_age_rate_change.csv")
# motorcyclists: what the blocks allow
mt = []
for y in YEARS:
    mt.append(dict(year=y, fn_motorcyclists=int(cnt(RU, FN, M, y)), fn_total=int(fnv(y)), fn_share_pct=cnt(RU, FN, M, y) / fnv(y) * 100,
                   ni_motorcyclists=int(cnt(RU, NI, M, y)), ni_share_pct=cnt(RU, NI, M, y) / niv(y) * 100))
mt = pd.DataFrame(mt)
emit("3e. Motorcyclists by year (the one cut the blocks allow: road user x year; no age, remoteness or state split exists for motorcyclists)", mt, dp=1,
     dps={"year": 0}, csv="c5x_motorcyclists.csv")
jump = dict(fn_total_2019_20=fnv(2020) - fnv(2019), fn_motorcyclists_2019_20=cnt(RU, FN, M, 2020) - cnt(RU, FN, M, 2019),
            fn_motorcyclists_2016_21=cnt(RU, FN, M, 2021) - cnt(RU, FN, M, 2016), fn_total_2016_21=fnv(2021) - fnv(2016))
print(jump)
mhh = RU[(RU.category == M)].groupby(["status", "year", "half"]).hosp.sum().unstack("status").loc[2018:2021]
print(mhh)

# ================================================================== 4. counterparty
print("\n=== 4. counterparty")
CPC = ["Car, pick-up truck or van", "Fixed or stationary object", "Non-collision transport accident", "Other"]
cp_t = rise_table(CP, CPC, "counterparty")
cp_t = cp_t[cp_t.counterparty != "not classified / other"].reset_index(drop=True)
emit("4a. Admissions by counterparty (what the person's vehicle hit or whether it was single-vehicle), 2011 vs 2021", cp_t, dp=1,
     dps={"2011": 0, "2021": 0, "change": 0}, csv="c5x_counterparty.csv")
sv = pd.DataFrame([dict(year=y, fn_single_vehicle_pct=cnt(CP, FN, CPC[1:3], y) / fnv(y) * 100, ni_single_vehicle_pct=cnt(CP, NI, CPC[1:3], y) / niv(y) * 100)
                   for y in YEARS])
emit("4b. Single-vehicle share (fixed object + non-collision) of each group's admissions", sv, dp=1, dps={"year": 0}, csv="c5x_single_vehicle.csv")

# ================================================================== 5. not stated
print("\n=== 5. not stated")
ns2 = ns.copy()
ns2["fn_share_of_identified_pct"] = ns2.fn / (ns2.fn + ns2.ni) * 100
ns2["not_stated_change_vs_2011"] = ns2.not_stated - ns2.not_stated[2011]
nst = ns2.reset_index().rename(columns={"index": "year"})
emit("5a. Not-stated Indigenous status per year (total - First Nations - non-Indigenous; T1)", nst, dp=1,
     dps={"year": 0, "total": 0, "fn": 0, "ni": 0, "not_stated": 0, "not_stated_change_vs_2011": 0}, csv="c5x_not_stated.csv")
red = int(ns.not_stated[2011] - ns.not_stated[2021])
const_share = ns.share_pct[2011] / 100 * ns.total[2021]
fn_share_id = lambda y: ns2.fn_share_of_identified_pct[y] / 100
bound = pd.DataFrame([
    dict(scenario="A. every one of the 339 fewer not-stated records is a newly identified First Nations admission (hard cap)",
         admissions=red, pct_of_fn_rise=red / rise * 100),
    dict(scenario="B. not-stated share had stayed at its 2011 share (%.2f%%): the shortfall in 2021 is all First Nations" % ns.share_pct[2011],
         admissions=round(const_share - ns.not_stated[2021]), pct_of_fn_rise=(const_share - ns.not_stated[2021]) / rise * 100),
    dict(scenario="C. the 339 reduction split between groups in proportion to First Nations share of identified records (2021 share %.1f%%)" % (fn_share_id(2021) * 100),
         admissions=round(red * fn_share_id(2021)), pct_of_fn_rise=red * fn_share_id(2021) / rise * 100),
])
emit("5b. How much of the +1,053 First Nations rise could the shrinking not-stated pool explain?", bound, dp=1, dps={"admissions": 0}, csv="c5x_not_stated_bound.csv")
pb = []
for a_, z_ in [(2011, 2016), (2016, 2021), (2011, 2018), (2018, 2021), (2011, 2021)]:
    r_ = ann[FN][z_] - ann[FN][a_]; d_ = ns.not_stated[a_] - ns.not_stated[z_]
    pb.append(dict(period=f"{a_}-{z_}", fn_rise=int(r_), not_stated_fall=int(d_), cap_pct_of_rise=d_ / r_ * 100))
emit("5c. The same cap (scenario A) by period; a negative fall means the not-stated pool grew", pd.DataFrame(pb), dp=1, dps={"fn_rise": 0, "not_stated_fall": 0}, csv="c5x_not_stated_bound_by_period.csv")
print("not stated 2011 share", ns.share_pct[2011], "2021", ns.share_pct[2021], "monotone? ", all(np.diff(ns.not_stated.values) <= 0))

# ================================================================== 6. 2011-16 vs 2016-21
print("\n=== 6. periods")
per = []
for s, sl in [(FN, "First Nations"), (NI, "Non-Indigenous")]:
    a, b_, c = ann[s][2011], ann[s][2016], ann[s][2021]
    per.append(dict(group=sl, y2011=int(a), y2016=int(b_), y2021=int(c), change_11_16=int(b_ - a), pct_11_16=pct(b_, a), change_16_21=int(c - b_),
                    pct_16_21=pct(c, b_), share_of_rise_in_11_16=(b_ - a) / (c - a) * 100, share_of_rise_in_16_21=(c - b_) / (c - a) * 100))
perf = pd.DataFrame(per)
emit("6a. Counts: the two halves of the decade", perf, dp=1, dps={k: 0 for k in ["y2011", "y2016", "y2021", "change_11_16", "change_16_21"]}, csv="c5x_periods.csv")
pr = []
for lab, d, cats in [("remoteness", RM, R3), ("road user", RU, RUCATS)]:
    for c in cats:
        a, b_, c3_ = cnt(d, FN, c, 2011), cnt(d, FN, c, 2016), cnt(d, FN, c, 2021)
        pr.append(dict(cut=lab, category=c, y2011=int(a), y2016=int(b_), y2021=int(c3_), pct_11_16=pct(b_, a), pct_16_21=pct(c3_, b_),
                       share_of_fn_rise_11_16=(b_ - a) / (ann[FN][2016] - ann[FN][2011]) * 100, share_of_fn_rise_16_21=(c3_ - b_) / (ann[FN][2021] - ann[FN][2016]) * 100))
emit("6b. First Nations rise by remoteness and road user in each half", pd.DataFrame(pr), dp=1,
     dps={"y2011": 0, "y2016": 0, "y2021": 0}, csv="c5x_periods_by_cut.csv")
pop_ch = pd.DataFrame([dict(period="2011-16", fn_pop_pct=pct(fnp_tot[2016], fnp_tot[2011]), fn_count_pct=pct(fnv(2016), fnv(2011)),
                            fn_rate_pct=pct(rate(fnv(2016), fnp_tot[2016]), rate(fnv(2011), fnp_tot[2011]))),
                       dict(period="2016-21", fn_pop_pct=pct(fnp_tot[2021], fnp_tot[2016]), fn_count_pct=pct(fnv(2021), fnv(2016)),
                            fn_rate_pct=pct(rate(fnv(2021), fnp_tot[2021]), rate(fnv(2016), fnp_tot[2016])))])
emit("6c. Per-person view of the two halves (back-cast denominators)", pop_ch, dp=1, csv="c5x_periods_rate.csv")
yr = pd.DataFrame({"year": YEARS, "fn": [int(fnv(y)) for y in YEARS], "fn_yoy_pct": [np.nan] + [pct(fnv(y), fnv(y - 1)) for y in YEARS[1:]],
                   "ni": [int(niv(y)) for y in YEARS], "ni_yoy_pct": [np.nan] + [pct(niv(y), niv(y - 1)) for y in YEARS[1:]]})
emit("6d. Year-by-year counts", yr, dp=1, dps={"year": 0}, csv="c5x_yearly.csv")

hy_ = CP.groupby(["year", "half", "status"]).hosp.sum().unstack("status").reset_index()
hyw = hy_.pivot(index="year", columns="half", values=[FN, NI])
hyt = pd.DataFrame({"year": hyw.index, "FN Jan-Jun": hyw[(FN, "Jan-Jun")].values, "FN Jul-Dec": hyw[(FN, "Jul-Dec")].values,
                    "NI Jan-Jun": hyw[(NI, "Jan-Jun")].values, "NI Jul-Dec": hyw[(NI, "Jul-Dec")].values}).astype({"FN Jan-Jun": int, "FN Jul-Dec": int, "NI Jan-Jun": int, "NI Jul-Dec": int})
emit("6e. Six-monthly admissions (no single step is visible before 2020)", hyt, dp=0, dps={"year": 0}, csv="c5x_halfyear.csv")
fs = hy_.sort_values(["year", "half"])[FN].values
print("largest half-on-half FN changes:", sorted([(round(pct(fs[i], fs[i - 1]), 1), i) for i in range(1, len(fs))])[-3:])

# ================================================================== 7. remote length of stay
print("\n=== 7. remote length of stay")
ls = []
for c in R3:
    for s, sl in [(FN, "First Nations"), (NI, "Non-Indigenous")]:
        h, bd = cnt(RM, s, c, P1621), cnt(RM, s, c, P1621, "bed")
        row = dict(remoteness=c, group=sl, admissions_2016_21=int(h), bed_days=int(bd), avg_stay_pooled=bd / h)
        for y in (2016, 2019, 2021):
            row[f"stay_{y}"] = cnt(RM, s, c, y, "bed") / cnt(RM, s, c, y)
        ls.append(row)
lst = pd.DataFrame(ls)
emit("7a. Average stay (bed days per admission) by remoteness, 2016-21 pooled and selected years", lst, dp=1, dps={"admissions_2016_21": 0, "bed_days": 0}, csv="c5x_remote_los.csv")
ly = pd.DataFrame([dict(year=y, **{f"{sl[:2]} {c}": cnt(RM, s, c, y, "bed") / cnt(RM, s, c, y) for c in R3 for s, sl in [(FN, "FN"), (NI, "NI")]}) for y in P1621])
emit("7b. Average stay by year, remoteness and group", ly, dp=1, dps={"year": 0}, csv="c5x_remote_los_yearly.csv")
rmix = pd.DataFrame([dict(group=s, major_cities_pct=cnt(RM, s, "Major Cities", P1621) / RM[(RM.status == s) & RM.year.isin(P1621)].hosp.sum() * 100,
                          regional_pct=cnt(RM, s, "Regional", P1621) / RM[(RM.status == s) & RM.year.isin(P1621)].hosp.sum() * 100,
                          remote_pct=cnt(RM, s, "Remote", P1621) / RM[(RM.status == s) & RM.year.isin(P1621)].hosp.sum() * 100) for s in (FN, NI)])
# stay if First Nations had the non-Indigenous remoteness mix (direct standardisation of stay over remoteness)
nmix = np.array([cnt(RM, NI, c, P1621) for c in R3]); nmix = nmix / nmix.sum()
fst = np.array([stay(RM, FN, c) for c in R3]); nst_ = np.array([stay(RM, NI, c) for c in R3])
fn_crude_stay = cnt(RM, FN, R3, P1621, "bed") / cnt(RM, FN, R3, P1621)
ni_crude_stay = cnt(RM, NI, R3, P1621, "bed") / cnt(RM, NI, R3, P1621)
mixt = pd.DataFrame([
    dict(measure="First Nations average stay, own remoteness mix (classified admissions only)", days=fn_crude_stay),
    dict(measure="First Nations average stay if they had the non-Indigenous remoteness mix", days=float((fst * nmix).sum())),
    dict(measure="Non-Indigenous average stay", days=ni_crude_stay),
    dict(measure="First Nations minus non-Indigenous, as observed", days=fn_crude_stay - ni_crude_stay),
    dict(measure="... of which remoteness mix", days=fn_crude_stay - float((fst * nmix).sum())),
    dict(measure="... of which differences within bands", days=float((fst * nmix).sum()) - ni_crude_stay),
])
emit("7c. How much of the overall First Nations vs non-Indigenous stay difference (2016-21) is the remoteness mix?", mixt, dp=2, csv="c5x_remote_los_mix.csv")
# remote FN pooled stay minus survivors check: share of FN remote stays that exceed...
# ================================================================== 8. bound arithmetic
print("\n=== 8. bound arithmetic")
f0, f1 = fnv(2011), fnv(2021)
g_pop = fnp_tot[2021] / fnp_tot[2011]
g_id = 1 / 0.88
exp_pop = f0 * g_pop
exp_both = f0 * g_pop * g_id
steps = pd.DataFrame([
    dict(step="1. Rise in First Nations admissions 2011->2021", value=rise, pct_of_rise=100.0),
    dict(step="2. Population growth +%.2f%% applied to 2011 count: expected rise" % ((g_pop - 1) * 100), value=exp_pop - f0, pct_of_rise=(exp_pop - f0) / rise * 100),
    dict(step="3. Identification 88%% -> 100%% (x1/0.88 = +%.2f%%) applied to the 2011 count alone" % ((g_id - 1) * 100), value=f0 * (g_id - 1), pct_of_rise=f0 * (g_id - 1) / rise * 100),
    dict(step="4a. Remainder, additive (1 - 2 - 3), as the file's section 3 does", value=rise - (exp_pop - f0) - f0 * (g_id - 1),
         pct_of_rise=(rise - (exp_pop - f0) - f0 * (g_id - 1)) / rise * 100),
    dict(step="4b. Remainder, multiplicative: 2021 count - 2011 x pop growth x 1/0.88", value=f1 - exp_both, pct_of_rise=(f1 - exp_both) / rise * 100),
    dict(step="5. Remainder after population growth only (2021 count - 2011 x pop growth)", value=f1 - exp_pop, pct_of_rise=(f1 - exp_pop) / rise * 100),
])
emit("8a. The file's bound, step by step", steps, dp=1, dps={"value": 0}, csv="c5x_bound_steps.csv")
pp = pd.DataFrame([
    dict(measure="headline per-person rise (back-cast denominators)", pct=pct(rate(f1, fnp_tot[2021]), rate(f0, fnp_tot[2011]))),
    dict(measure="after the 88%->100% identification correction (headline / 1.136)", pct=(rate(f1, fnp_tot[2021]) / (rate(f0, fnp_tot[2011]) * g_id) - 1) * 100),
    dict(measure="with the Census-based 2011 denominator 669,900 (no numerator correction)", pct=pct(rate(f1, fnp_tot[2021]), rate(f0, 669900))),
    dict(measure="Census-based 2011 denominator AND identification correction", pct=(rate(f1, fnp_tot[2021]) / (rate(f0, 669900) * g_id) - 1) * 100),
])
emit("8b. Per-person rise under each assumption", pp, dp=1, csv="c5x_bound_perperson.csv")
# 8c: completeness by remoteness (AIHW 2011-12: Major Cities 77%, Very Remote 99%; Regional not available -> national 88% ASSUMED; Remote ~99% assumed)
comp = {"Major Cities": 0.77, "Regional": 0.88, "Remote": 0.99}
bb = []
for c in R3:
    a, b_ = cnt(RM, FN, c, 2011), cnt(RM, FN, c, 2021)
    corr = a * (1 / comp[c] - 1)
    popg = rem_pop.loc[REM_CODE[c], 2021] / rem_pop.loc[REM_CODE[c], 2011]
    both = b_ - a * popg / comp[c]
    bb.append(dict(remoteness=c, assumed_completeness_2011=comp[c] * 100, rise=int(b_ - a), pop_growth_part=a * (popg - 1), identification_part=corr,
                   remainder_multiplicative=both, remainder_pct_of_band_rise=both / (b_ - a) * 100))
bbt = pd.DataFrame(bb)
bbt.loc[len(bbt)] = dict(remoteness="Sum of bands", assumed_completeness_2011=np.nan, **{k: bbt[k].sum() for k in ["rise", "pop_growth_part", "identification_part", "remainder_multiplicative"]},
                         remainder_pct_of_band_rise=bbt.remainder_multiplicative.sum() / bbt.rise.sum() * 100)
emit("8c. The same bound by remoteness band (assumed completeness: Major Cities 77% and Very Remote 99% from AIHW 2011-12; Regional 88% is an assumption)", bbt,
     dp=1, dps={"rise": 0, "pop_growth_part": 0, "identification_part": 0, "remainder_multiplicative": 0}, csv="c5x_bound_remoteness.csv")
stack = pd.DataFrame([
    dict(layer="Rise 2011->21", admissions=rise),
    dict(layer="less population growth (back-cast)", admissions=-(exp_pop - f0)),
    dict(layer="less identification 88%->100% (multiplicative cross-term included)", admissions=-(exp_both - exp_pop)),
    dict(layer="= remainder (rate rise not explained by either)", admissions=f1 - exp_both),
    dict(layer="less not-stated reduction, scenario A (all 339 are First Nations)", admissions=-red),
    dict(layer="= remainder under the most generous stacking", admissions=f1 - exp_both - red),
])
stack["pct_of_rise"] = stack.admissions / rise * 100
emit("8d. Stacking the bounds (identification and not-stated overlap only partly; this is the extreme case)", stack, dp=1, dps={"admissions": 0}, csv="c5x_bound_stack.csv")

# 8e: how much would identification have to explain if the Major Cities and Regional rates had risen only as much as the Remote rate
g_rem = rrow.set_index("remoteness").rate_2021["Remote"] / rrow.set_index("remoteness").rate_2011["Remote"]
ex = []
for c in R3:
    r_ = rrow.set_index("remoteness").loc[c]
    exp_ = r_.rate_2011 * g_rem * r_.pop_2021 / 1e5
    ex.append(dict(remoteness=c, adm_2021=int(r_.adm_2021), expected_if_rate_rose_like_Remote=exp_, excess=r_.adm_2021 - exp_, rate_pct=r_.rate_pct))
ext = pd.DataFrame(ex)
ext.loc[len(ext)] = dict(remoteness="Sum", adm_2021=int(ext.adm_2021.sum()), expected_if_rate_rose_like_Remote=ext.expected_if_rate_rose_like_Remote.sum(),
                         excess=ext.excess.sum(), rate_pct=np.nan)
ext["excess_pct_of_fn_rise"] = ext.excess / rise * 100
emit("8e. Excess over the Remote band's per-person rise (Remote completeness about 99%% in 2011-12; Remote rate rise = +%.0f%%)" % ((g_rem - 1) * 100), ext, dp=1,
     dps={"adm_2021": 0, "expected_if_rate_rose_like_Remote": 0, "excess": 0, "rate_pct": 0}, csv="c5x_bound_excess_over_remote.csv")

# ------------------------------------------------------------------ write tables.md
with open(os.path.join(OUT, "c5x_tables.md"), "w") as f:
    for title, body in TABLES:
        f.write(f"\n### {title}\n\n{body}\n")
    f.write("\n### A. Own-analysis numbers in ch5_first_nations.md: confirmed / corrected\n\n" + md(cl.rename(columns={"theirs": "their value", "ours": "our value"}), 1))
print("done; tables written to", os.path.join(OUT, "c5x_tables.md"))
