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
