#!/bin/sh
# Copies the 7 contract CSVs from data/processed/ into website/data/,
# and the 16 research extension CSVs into website/data/research/.
# Run from anywhere: ./sync_data.sh   (the website must stay self-contained)
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/../data/processed"
RSRC="$HERE/../processing/research_checks/out"
T4SRC="$HERE/../processing/research_checks/t4data"
DST="$HERE/data"
RDST="$DST/research"
mkdir -p "$DST" "$RDST"

for f in ch1_trend ch2_age_roaduser ch4_monthly ch4_state_cyclists \
         ch5_first_nations_trend ch5_first_nations_profile severity; do
  cp "$SRC/$f.csv" "$DST/$f.csv"
  echo "copied $f.csv"
done

for f in c2_decomposition c2_shift_road_user c3_state_rates \
         c11_did_cause c11_did_road_user c12_cyclists_counterparty \
         c5x_bound_steps c5x_bound_perperson c5x_asr c5x_bound_remoteness \
         sol_burden_summary sol_scenarios sol_indicators sol_union \
         t2_scenarios_costs_averted; do
  cp "$RSRC/$f.csv" "$RDST/$f.csv"
  echo "copied research/$f.csv"
done

cp "$T4SRC/T4_projection_out.csv" "$RDST/T4_projection_out.csv"
echo "copied research/T4_projection_out.csv"

python3 - "$DST" <<'PY'
import csv, os, sys

dst = sys.argv[1]

# 1. severity.csv: blank unpublished rate/CI and stay values
sev_path = os.path.join(dst, "severity.csv")
with open(sev_path, "r", encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f))
hdr = rows[0]
idx = {k: i for i, k in enumerate(hdr)}
str_cols = {"road_user", "category", "view", "publish_rate", "publish_stay"}
str_idx = {idx[c] for c in str_cols}

def fmt_row(r, is_header=False):
    out = []
    for i, val in enumerate(r):
        if is_header or i in str_idx:
            out.append('"' + val.replace('"', '""') + '"')
        else:
            out.append(val)
    return ",".join(out) + "\n"

out_lines = [fmt_row(hdr, True)]
for r in rows[1:]:
    if r[idx["publish_rate"]] == "FALSE":
        r[idx["died_per_1000"]] = ""
        r[idx["ci_low"]] = ""
        r[idx["ci_high"]] = ""
    if r[idx["publish_stay"]] == "FALSE":
        r[idx["avg_stay"]] = ""
    out_lines.append(fmt_row(r, False))

with open(sev_path, "w", encoding="utf-8", newline="") as f:
    f.writelines(out_lines)
print("filtered severity.csv (blanked unpublished rates/stays)")

# 2. ch4_monthly.csv: keep only All road users + 5 main road users drawn by charts
keep_users = {
    "All road users",
    "Car driver",
    "Car passenger",
    "Motorcyclist",
    "Pedal cyclist",
    "Pedestrian",
}
ch4_path = os.path.join(dst, "ch4_monthly.csv")
with open(ch4_path, "r", encoding="utf-8", newline="") as f:
    raw_lines = f.readlines()
parsed = list(csv.reader(raw_lines))
ru_col = parsed[0].index("road_user")
kept_lines = [raw_lines[0]] + [
    raw_lines[i] for i in range(1, len(raw_lines)) if parsed[i][ru_col] in keep_users
]
with open(ch4_path, "w", encoding="utf-8", newline="") as f:
    f.writelines(kept_lines)
print(f"filtered ch4_monthly.csv ({len(kept_lines) - 1} data rows kept)")
PY
