#!/bin/sh
# Re-runs every Daybreak click measurement and writes results/summary.txt. Read-only: index.html is never changed.
# Needs: python3 with numpy, scipy, playwright; /usr/bin/google-chrome. About 3 minutes.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../../.." && pwd); cd "$ROOT"
mkdir -p "$HERE/results"; S="$HERE/results/summary.txt"; : > "$S"
python3 "$HERE/fragment_harness.py" | tee -a "$S"
python3 "$HERE/fragment_harness.py" --fix | tee -a "$S"
python3 "$HERE/app_record.py" --characters 0,0.55 | tee -a "$S"
python3 "$HERE/app_record.py" --characters 0 --feedback 0.95 --seconds 15 | tee -a "$S"
python3 "$HERE/waveshaper_latency.py" | tee -a "$S"
cd "$HERE"
for f in renders/app_*.npy renders/fix_*.npy; do b=${f%.npy}; python3 detect_clicks.py "$f" "$b.json" --json "results/$(basename $b).clicks.json" | tee -a "$S"; done
for f in renders/apprec_*.wav; do b=${f%.wav}; python3 detect_clicks.py "$f" --json "results/$(basename $b).clicks.json" | tee -a "$S"; done
