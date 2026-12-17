# Fix round 2: probe outputs and run counts

- `before_*.txt`: the independent checker's probes (`check/probe_knobs.py K2 K3 K4 K10`, `check/probe_rest_fader.py`) run on a clean checkout of `125c430` (before the fix). `before_knobs.txt` holds K2, K3, K4; `before_k10.txt` holds K10.
- `after_*.txt`: the same probes (plus K9) on the fixed code (`index.html` as in `6e84807`), run from this working tree. `after_knobs_result.json` is the probe's own result file, moved here so the checker's folder is unchanged.
- `loop12.txt`: c9a–c9f, c21, c22 and c23 run 12 times in a row (runs 7–12 with two `yes > /dev/null` processes loading both CPU cores). c21 was then fixed (a settled-layout wait) and run 12 more times alone: see BUILD-REPORT, fix round 2.
