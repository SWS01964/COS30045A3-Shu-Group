"""Build c3_state_rates.csv from c3_state_annual.csv and ABS state ERP (Q2).
Uses Python standard library only so it runs without external packages.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STATE_ANNUAL = ROOT / "processing" / "research_checks" / "out" / "c3_state_annual.csv"
ABS_STATE_ERP = ROOT / "data" / "supplementary" / "raw" / "ABS_ERP_Q_states_total_2011Q2-2021Q2.csv"
OUT_CSV = ROOT / "processing" / "research_checks" / "out" / "c3_state_rates.csv"

REGION_MAP = {
    "1": "NSW",
    "2": "Vic",
    "3": "Qld",
    "4": "SA",
    "5": "WA",
    "6": "Tas",
    "7": "NT",
    "8": "ACT",
}
STATES = ["NSW", "Vic", "Qld", "WA", "SA", "Tas", "ACT", "NT"]

EXPECTED = {
    "NSW": (147.1, 123.6, 111.2, -24.4, 12.2),
    "Vic": (168.4, 174.3, 170.0, 0.9, 18.2),
    "Qld": (141.2, 187.0, 200.3, 41.8, 16.5),
    "WA": (146.3, 132.9, 129.8, -11.3, 16.8),
    "SA": (143.9, 139.0, 146.0, 1.5, 9.9),
    "Tas": (96.4, 129.2, 141.9, 47.2, 10.9),
    "ACT": (145.9, 152.6, 163.5, 12.1, 23.0),
    "NT": (197.2, 266.1, 286.1, 45.1, 7.3),
    "Excl NSW+Vic": (142.0, 163.2, 171.3, 20.6, 15.2),
}


def main():
    admissions = {}
    with STATE_ANNUAL.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            yr = int(row["year"])
            for st in STATES + ["Excl NSW+Vic"]:
                admissions[(st, yr)] = int(float(row[st]))

    pop = {}
    with ABS_STATE_ERP.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            tp = row["TIME_PERIOD"]
            if not tp.endswith("-Q2"):
                continue
            yr = int(tp[:4])
            st = REGION_MAP.get(row["REGION"])
            if st and 2011 <= yr <= 2021:
                pop[(st, yr)] = int(float(row["OBS_VALUE"]))

    for yr in range(2011, 2022):
        pop[("Excl NSW+Vic", yr)] = sum(
            pop[(st, yr)] for st in STATES if st not in ("NSW", "Vic")
        )

    out_rows = []
    mismatches = 0
    for st in STATES + ["Excl NSW+Vic"]:
        p11 = pop[(st, 2011)]
        p21 = pop[(st, 2021)]
        r11 = admissions[(st, 2011)] / p11 * 100000.0
        r19 = admissions[(st, 2019)] / pop[(st, 2019)] * 100000.0
        r21 = admissions[(st, 2021)] / p21 * 100000.0
        r_chg = (r21 / r11 - 1.0) * 100.0
        p_chg = (p21 / p11 - 1.0) * 100.0

        exp = EXPECTED[st]
        got = (round(r11, 1), round(r19, 1), round(r21, 1), round(r_chg, 1), round(p_chg, 1))
        if got != exp:
            print(f"MISMATCH {st}: expected {exp}, got {got}")
            mismatches += 1

        for yr in range(2011, 2022):
            adm = admissions[(st, yr)]
            p = pop[(st, yr)]
            rate = adm / p * 100000.0
            out_rows.append({
                "state": st,
                "year": yr,
                "admissions": adm,
                "population": p,
                "rate_per_100k": f"{rate:.6f}",
                "rate_2011": f"{r11:.6f}",
                "rate_2021": f"{r21:.6f}",
                "rate_chg_pct": f"{r_chg:.6f}",
                "pop_chg_pct": f"{p_chg:.6f}",
            })

    fields = [
        "state", "year", "admissions", "population",
        "rate_per_100k", "rate_2011", "rate_2021", "rate_chg_pct", "pop_chg_pct",
    ]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out_rows)

    print(f"Wrote {len(out_rows)} rows to {OUT_CSV.name}; mismatches={mismatches}")
    if mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
